"""Phases: orient -> build -> reconcile -> (verify -> fix | snapshot + optimize)* -> report.

Register clerks work from the documents alone, at the same time as orient and build; reconcile files their rows next to
the build's own. The first audit runs beside a formula audit of the build's code."""

import asyncio
import contextlib
import copy
import importlib.util
import os
import shlex
import time

import taskbridge

from ..context import prompts
from ..loop import agent
from ..loop.budget import Budget
from ..loop.live import LiveSession
from ..loop.symptoms import Stop
from ..tools.toolbox import Toolbox, clip
from . import verdict

# shares of the total time: a phase wraps up when this share is left
ORIENT_UNTIL = 0.90
HARD_LIST_LEN = 0.03  # share of the total: the turn that only writes the HARD list after an orient cut short
# the first build ends by ~1.2 h of 6 h, or once it has spent this share of a money cap: then a missing deliverable
# gets a build step of its own (4 of 4 first builds in v2/v3 ended with none on disk, one after spending 80% of $2)
BUILD_UNTIL, BUILD_SPEND = 0.80, 0.35
# Two: with one clerk, 0.70 and 0.83 of the hard requirements were filed, with both 0.90 (probes, 2026-12-14). Whole second
# builds beside them were dropped for simplicity, not proven useless: in pleh-20261214-051337 (0.269) the first zip of
# both tasks came from one of them, not from the main line, and it was reconcile that turned its right formula wrong
REGISTER_CLERKS = 2
HELPER_GRACE_SEC = 300  # a helper that has not wrapped up this long after its time is dropped
STOP_WORK = 0.10  # verify/fix/optimize stop here; the rest finishes and reports
VERIFY_LEN, FIX_LEN, RECONCILE_LEN = 0.10, 0.12, 0.15  # longest single step, as shares of the total
MIN_STEP_SEC = 180
REPORT_UNTIL_SEC = 60  # at least; see report_until
REPORT_SHARE = 0.03
MAX_ROUNDS = 8
MAX_OPT_ROUNDS = 3
SNAP = f"{prompts.HOME}/best/snap.tgz"
FINAL = f"{prompts.HOME}/best/final.tgz"  # what is handed in, kept while the reporter runs
SNAP_MAX_BYTES = 500_000_000
SNAP_BUILD_FILE_MB = 20  # larger files under build/ are caches, not scripts
HELPERS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools", "helpers")
# the task-blind file check of agy-entry (broken files, blanks, template drift, overlapping solids), one copy for both entries
SELFCHECK = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "agy-entry",
                         "selfcheck.py")
# one auditor asked for both did each worse: it caught a factor applied twice in 2 of 2 reports without the second
# focus and in 1 of 2 with it (probes, heat-rejection, 2026-12-14)
FORMULA_FOCUS = {
    "expressions": "Your part is the expressions; another reviewer follows the arguments passed to them.",
    "arguments": ("Your part is the arguments; another reviewer compares the expressions. A formula can be right and its"
                  " argument wrong. List every call of each formula, curve and lookup, follow each argument back to the"
                  " line that sets it, and name the physical quantity it holds there (a fluid's state before or after the"
                  " equipment, a load or a capacity, one item or all). Then find where the source sets the same argument"
                  " and quote both lines. Never answer from the name of a parameter."),
}
# version B of the A/B (PLEH_MODE=solo): agy-entry's flow with this harness's model loop and tools, one conversation
_spec = importlib.util.spec_from_file_location("agy_stages", os.path.join(os.path.dirname(SELFCHECK), "stages.py"))
stages = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(stages)
HELPER_CHARS = 15_000  # of a helper's reply in the next step's message; the rest is in its files
NOTES_CHARS = 200_000  # notes reached 103 KB in a capable-model run (pleh-20261207-033405); ~50k tokens


def on_list(command):
  """`command`, run after the deliverables list loses CRLF line ends: a `\\r` in every path made files count missing."""
  return f"sed -i 's/\\r$//' {prompts.DELIVERABLES} 2>/dev/null; {command}"


def cap_from_env():
  try:
    # from submission.yaml env: only (eval/run.py --env-file does not reach the serve container); dev only
    return float(os.environ.get("COST_CAP_USD") or 0)
  except ValueError:
    return 0.0


class Run:

  def __init__(self, session):
    self.s = session
    deadline = session.deadline
    limit = float(os.environ.get("TIME_LIMIT_SEC") or 0)  # dev only: a shorter run with the same phase shares
    if limit > 0 and deadline is not None:
      deadline = min(deadline, time.monotonic() + limit)
    self.b = Budget(agent.MODEL, deadline, cap_from_env())
    self.tb = Toolbox(session)
    self.ctx = agent.Ctx(session, self.b, self.tb)
    self.start = {}  # {path: sha256}, see mark_start
    # of the last audit, lower is better: (deliverable missing, HARD broken or unchecked, FAIL). shortcut: a noisy
    # count over a HARD list that may grow between rounds; compare on a frozen list if rollbacks look wrong
    self.rank = None
    # a best snapshot exists and the tree may hold later, unaudited work: a crash must restore it before the grade
    # (interrogate-20261212 F2: a TypeError through solve() handed in a half-finished fix over the audited snapshot)
    self.unrestored = False

  async def phase(self, name):
    """Logs the start of a step; symptoms carry its name."""
    self.ctx.symptom.phase = self.ctx.event.phase = name
    await self.s.log(f"phase {name}: {self.b.summary()}")
    await self.ctx.event("phase_start", spent=round(self.b.spent, 4), calls=self.b.calls, **self.b.tokens,
                         left=None if self.b.left() is None else round(self.b.left()))

  async def helper(self, name, system, until, ask=None):
    """One role in a conversation of its own, beside the main line: (text, reason). `ask` is its message when that is
    not the plain task. Only Stop leaves it: a lost helper costs its help, never the task."""
    tb = copy.copy(self.tb)
    tb.shown = []  # images wait here for the conversation that read them
    ctx = agent.Ctx(self.s, self.b, tb)
    ctx.symptom.seen, ctx.event.seq = self.ctx.symptom.seen, self.ctx.event.seq
    ctx.symptom.phase = ctx.event.phase = name
    await ctx.event("helper_start")
    msgs = [{"role": "system", "content": self.system(system)},
            {"role": "user", "content": ask or self.s.instruction}]
    left = self.b.left()
    try:
      text, reason = await asyncio.wait_for(
          agent.run(ctx, msgs, until), None if left is None else max(left - until, 0) + HELPER_GRACE_SEC)
    except Stop:
      raise
    except Exception as exc:
      text, reason = "", f"lost: {type(exc).__name__}"
      await self.s.log(f"{name} {reason} {str(exc)[:300]}")
    await ctx.event("helper_end", reason=reason, chars=len(text))
    await self.dump(f"{name} reply", text)
    return text, reason

  def start_helpers(self):
    """The register clerks, as {name: task}; they end with the first build."""
    until = self.b.at(BUILD_UNTIL)
    jobs = {f"register clerk {n}": prompts.REGISTER.replace("{folder}", f"{prompts.HOME}/register/{n}")
            for n in range(1, REGISTER_CLERKS + 1)}
    return {name: asyncio.create_task(self.helper(name, role, until)) for name, role in jobs.items()}

  async def formula_audit(self, until):
    """What two formula audits of build/ found: one of the expressions, one of the arguments passed to them."""
    async def one(name, focus):
      folder = f"{prompts.HOME}/audit/{name}"
      await self.sh(f"rm -rf {folder} && mkdir -p {folder}")
      # given the bare task, one auditor of three went on to redesign the plant and reported nothing (probe, 2026-12-14)
      text, reason = await self.helper(
          f"formula audit, {name}", prompts.FORMULAS.replace("{folder}", folder).replace("{focus}", focus), until,
          prompts.FORMULAS_ASK.format(task=self.s.instruction, folder=folder))
      return text if reason == "done" else f"{text}\n{await self.read(f'{folder}/formulas.md')}".strip()

    return "\n\n".join(await asyncio.gather(*(one(*f) for f in FORMULA_FOCUS.items())))

  async def reconcile_ask(self, helpers):
    """The follow-up that puts the helpers' results before the builder, or "" when they left none."""
    replies = {name: (await task)[0] for name, task in helpers.items()}
    home = prompts.HOME
    _, files = await self.sh(f"cd {home} 2>/dev/null && find register -type f -size +0 -not -path '*/__pycache__/*'"
                             f" -printf '%s bytes  {home}/%p\\n' 2>/dev/null | sort -k3 | head -80")
    if not files.strip():
      return ""
    text = "\n\n".join(f"### {name}\n{clip(reply, HELPER_CHARS)}" for name, reply in replies.items() if reply.strip())
    return prompts.RECONCILE.format(files=files.strip(), replies=text)

  async def built(self):
    """Whether at least one listed deliverable is on disk and no longer the file the task supplied."""
    _, listed = await self.sh(on_list(f"grep '^/' {prompts.DELIVERABLES} 2>/dev/null"))
    gone = set((await self.missing()).splitlines())
    return any(p not in gone for p in listed.splitlines())

  async def code_so_far(self):
    """The follow-up that names the scripts orient left under build/, or "".

    A builder that did not know of them wrote the same code again and overwrote a module the others import
    (pleh-20261214-023434, seismic)."""
    _, out = await self.sh(f"cd {prompts.HOME}/build 2>/dev/null && find . -type f -name '*.py' -size +0 | sort"
                           " | head -40 | xargs -r -d '\\n' wc -l")
    files = [line for line in out.splitlines() if line.strip().endswith(".py")]
    return prompts.CODE_SO_FAR.format(files="\n".join(files)) if files else ""

  async def mark_start(self):
    """Remembers the listed deliverables already on disk once orient (which writes none) is done: the task's stubs.

    A stub counts as missing until a builder changes it (a supplied one-IfcSite model.ifc read as built: no
    WRITE_NOW, no rescue, and the stub was graded). shortcut: a path first listed later is not checked."""
    home = f"{prompts.HOME}/build/"
    self.start = {p: d for p, d in (await self.sums()).items() if not p.startswith(home)}

  def system(self, template):
    return template.format(workdir=self.s.workdir, mcp=self.tb.mcp_prompt)

  def time_for(self, until):
    left = self.b.left()
    return (left is None or left - until >= MIN_STEP_SEC) and not self.b.money_soft()

  def step_until(self, length):
    """Wrap-up threshold of a step that may take `length` of the total time."""
    left = self.b.left()
    if left is None:
      return 0.0
    return max(self.b.at(STOP_WORK), left - self.b.at(length))

  def verify_room(self, until):
    """Whether a verify ending at `until` gets at least half a full verify step: a cut-short one always fails."""
    left = self.b.left()
    return self.time_for(until) and (left is None or left - until >= self.b.at(VERIFY_LEN) / 2)

  def report_until(self):
    return max(REPORT_UNTIL_SEC, self.b.at(REPORT_SHARE))

  def fix_until(self, length=FIX_LEN):
    """Wrap-up threshold of a fix: it ends with a full verify step and the report still ahead.

    Unaudited work is never handed in, so a fix the final check cannot finish auditing is wasted (pleh-20261208-145929:
    fix 7 began with 1754 s left, the final check got 561 s against verifies of 305-745 s and was cut short)."""
    return max(self.step_until(length), self.report_until() + MIN_STEP_SEC + self.b.at(VERIFY_LEN))

  async def sh(self, command, timeout=120):
    try:
      r = await self.s.exec(command, timeout_sec=timeout)
      return r.get("exit_code"), r.get("output", "")
    except taskbridge.TaskError as exc:
      return -1, str(exc)

  async def read(self, path):
    try:
      return (await self.s.read_file(path)).decode("utf-8", "replace")
    except taskbridge.TaskError:
      return ""

  async def notes(self):
    """The notes, plus the latest handover state when a builder wrote one (a separate file: a handover written into
    the notes once overwrote 21 KB of requirements with 6 KB of status)."""
    notes = await self.read(prompts.NOTES) or "(no notes file yet)"
    hand = await self.read(prompts.HANDOVER_FILE)
    if hand:
      notes += f"\n\n## Handover from the previous builder ({prompts.HANDOVER_FILE})\n{hand}"
    if len(notes) > NOTES_CHARS:  # clip keeps head and tail: the Requirements in the middle may be cut
      await self.ctx.symptom("notes_clipped", f"{len(notes)} characters, over {NOTES_CHARS}")
    return clip(notes, NOTES_CHARS)

  async def dump(self, label, text):
    """Logs `text` whole, in chunks under the 20k-character log limit, so a run can be traced afterwards."""
    text = text or "(empty)"
    parts = [text[i:i + 19_000] for i in range(0, len(text), 19_000)]
    for i, part in enumerate(parts, 1):
      await self.s.log(f"=== {label} ({i}/{len(parts)}) ===\n{part}")

  async def trace(self):
    """Logs the team's shared files: they live in the task container and vanish with it."""
    with contextlib.suppress(Exception):
      await self.dump("notes", await self.read(prompts.NOTES))
      await self.dump("handover", await self.read(prompts.HANDOVER_FILE))
      _, out = await self.sh(on_list(
          f"cat {prompts.DELIVERABLES}; echo; echo '--- sizes (missing = not on disk)';"
          f" while IFS= read -r p || [ -n \"$p\" ]; do [ -z \"$p\" ] && continue; ls -l \"$p\" 2>/dev/null || echo \"missing $p\";"
          f" done < {prompts.DELIVERABLES}; echo '--- scratch'; find {prompts.HOME} -type f -size -50M"
          f" -not -path '*/verify/unpacked/*' | head -200 | xargs -r ls -l"))
      await self.dump("deliverables and scratch files", out)

  async def missing(self):
    code, out = await self.sh(on_list(
        f"test -s {prompts.DELIVERABLES} || {{ echo NO_LIST; exit; }};"
        f" while IFS= read -r p || [ -n \"$p\" ]; do case \"$p\" in '') ;; /*) [ -s \"$p\" ] || echo \"$p\";;"
        f" *) echo \"$p\";; esac; done < {prompts.DELIVERABLES}"))  # a line that is not an absolute path counts too
    gone = out.strip()
    if self.start:
      now = await self.sums()
      lines = gone.splitlines()
      gone = "\n".join(lines + [p for p, d in self.start.items() if now.get(p) == d and p not in lines])
    return gone

  async def snapshot(self):
    """Tars the listed deliverables with the notes, the HARD list and the build scripts that produced them.

    A restore of the deliverables alone left notes and a build script that described later, discarded work: the
    reporter then wrote up a design that was not handed in (roof-deck, pleh-20261208-012349)."""
    d, home, files = prompts.DELIVERABLES, prompts.HOME, f"{SNAP}.list"
    pack = (f"pack() {{ size=$(xargs -r -d '\\n' du -cb -- < \"$1\" | tail -1 | cut -f1); [ -n \"$size\" ] &&"
            f" [ \"$size\" -le {SNAP_MAX_BYTES} ] && tar -czf {SNAP}.tmp -P -T \"$1\" && mv {SNAP}.tmp {SNAP}; }}")
    code, out = await self.sh(on_list(
        f"{pack}; mkdir -p {home}/best && grep '^/' {d} > {files} && {{ cat {files};"
        f" for f in {prompts.NOTES} {prompts.HANDOVER_FILE} {prompts.HARD_FILE}; do [ -f \"$f\" ] && echo \"$f\"; done;"
        f" find {home}/build -type f -size -{SNAP_BUILD_FILE_MB}M -not -path '*/__pycache__/*' 2>/dev/null; true; }}"
        f" > {files}.state && {{ pack {files}.state && echo OK || {{ pack {files} && echo OK, deliverables only; }}; }}"),
        300)
    await self.s.log(f"snapshot: {out.strip()[-200:]}")
    return "OK" in out

  async def restore(self):
    # a handover written after the snapshot describes the discarded work, and Run.notes appends it for the reporter
    code, out = await self.sh(f"[ -f {SNAP} ] && rm -f {prompts.HANDOVER_FILE}; tar -xzf {SNAP} -P && echo OK", 300)
    await self.s.log(f"restored best snapshot: {out.strip()[-200:]}")

  @contextlib.asynccontextmanager
  async def deliverables_locked(self):
    """Puts back every deliverable that the enclosed step changed or removed.

    Told not to, the reporter still replaced the restored best version with a later build it found in a scratch folder
    (both tasks of pleh-20261214-023434; one lost 0.014, the other won 0.035 by luck)."""
    home = f"{prompts.HOME}/"
    before = {p: d for p, d in (await self.sums()).items() if not p.startswith(home)}
    if before:
      paths = " ".join(shlex.quote(p) for p in before)
      _, out = await self.sh(f"mkdir -p {prompts.HOME}/best && tar -czf {FINAL} -P -- {paths} && echo OK", 300)
      if "OK" not in out:
        await self.s.log(f"deliverables not locked: {out.strip()[-200:]}")
        before = {}
    try:
      yield
    finally:
      if before:
        _, out = await self.sh(f"sha256sum -- {paths} 2>/dev/null", 300)
        now = {path: digest for digest, _, path in (line.partition("  ") for line in out.splitlines())}
        if changed := sorted(p for p in before if now.get(p) != before[p]):
          _, out = await self.sh(f"tar -xzf {FINAL} -P && echo OK", 300)
          await self.s.log(f"deliverables put back after the report: {out.strip()[-200:]}")
          await self.ctx.symptom("reporter_edited", " ".join(changed))

  def missing_note(self, gone):
    if gone == "NO_LIST":
      return (f"The list of deliverable paths, {prompts.DELIVERABLES}, is missing: write it, then make sure every"
              " file on it exists.")
    lines = gone.splitlines()
    bad, files = [p for p in lines if not p.startswith("/")], [p for p in lines if p.startswith("/")]
    note = (f"{prompts.DELIVERABLES} must hold only the absolute paths of the final files, one per line, nothing"
            " else. Rewrite it; these lines are not absolute paths:\n" + "\n".join(bad[:10]) + "\n" if bad else "")
    return note + ("These deliverables are still missing, empty or as the task supplied them; write them first:\n"
                   + "\n".join(files) if files else "")

  async def work(self, until, follow="", past_soft_cap=False, spend_until=None, checkpoint=None):
    """A builder step on the task, the notes and `follow`; hands over to fresh conversations while it needs to.

    `checkpoint` (see agent.run) applies to the first conversation only."""
    ask = f"\n\n{follow}" if follow else ""
    limits = dict(final=True, handover=True, past_soft_cap=past_soft_cap, spend_until=spend_until)
    msgs = [{"role": "system", "content": self.system(prompts.BUILD)},
            {"role": "user", "content": f"{self.s.instruction}\n\n## Notes\n{await self.notes()}{ask}"}]
    text, reason = await agent.run(self.ctx, msgs, until, checkpoint=checkpoint, **limits)
    while reason == "handover" and self.time_for(until):
      await self.s.log("handover to a fresh builder conversation")
      msgs = [{"role": "system", "content": self.system(prompts.BUILD)},
              {"role": "user", "content": f"{self.s.instruction}\n\n"
               + prompts.CONTINUE.format(notes=await self.notes()) + ask}]
      text, reason = await agent.run(self.ctx, msgs, until, **limits)
    await self.sh(f"rm -f {prompts.HANDOVER_FILE}")  # its state is stale once this step ends
    return text, reason

  async def hard_check(self, report, notes, hard_list):
    """The verifier's ## HARD checks and ## Reported values lines, with its scripts checked on disk: (gaps, broken)."""
    gaps, broken, scripts = verdict.hard_issues(report, notes, hard_list)
    if scripts:  # its own and fresh (verify/ is wiped before each audit), not the builder's code
      _, out = await self.sh(
          f"for p in {' '.join(shlex.quote(p) for p in scripts)}; do case \"$p\" in {prompts.HOME}/verify/*) ;;"
          f" *) echo \"$p: not under {prompts.HOME}/verify/\"; continue;; esac; [ -s \"$p\" ] || echo \"$p: missing\";"
          f" grep -qs '{prompts.HOME}/build' \"$p\" && echo \"$p: uses the builder's files\"; done")
      gaps += out.strip().splitlines()
    more_gaps, off = verdict.reported_issues(report)
    return gaps + more_gaps, broken + [f"reported value off: {x}" for x in off]

  async def sums(self):
    """{path: sha256} of the listed deliverables and the files under build/, from one exec."""
    _, out = await self.sh(on_list(
        f"{{ grep '^/' {prompts.DELIVERABLES}; find {prompts.HOME}/build -type f -not -path '*/__pycache__/*'; }}"
        f" 2>/dev/null | sort -u"
        f" | xargs -r -d '\\n' sha256sum 2>/dev/null"), 300)
    return {path: digest for digest, _, path in (line.partition("  ") for line in out.splitlines()) if path}

  async def verify(self, until):
    self.rank = None  # an audit cut short ranks nothing
    await self.sh(f"rm -rf {prompts.HOME}/verify && mkdir -p {prompts.HOME}/verify")  # no stale unpacked copies
    paths, notes = await self.sh(on_list(f"cat {prompts.DELIVERABLES}")), await self.notes()
    hard_list = await self.read(prompts.HARD_FILE)
    if not verdict.hard_ids("", hard_list):  # no R<n> line in the file: the notes fallback gives the ids
      ids = verdict.hard_ids(notes)
      hard_list = "\n".join(f"R{n}" for n in sorted(ids, key=int))
      if not ids:
        await self.ctx.symptom("empty_audit", f"no R<n> line in {prompts.HARD_FILE}, and the notes fallback found"
                               " none flagged HARD under ## Requirements")
    # no notes: a verifier that read them shared the builders' misreadings and passed them (pleh-20261207-212409:
    # a peak-day quantity defined wrongly, a superseded layout, an undercount from drawings, all audited PASS)
    _, conform = await self.sh(on_list(f"python3 {prompts.BIN}/conform.py {shlex.quote(self.s.workdir)}"
                                       f" {prompts.DELIVERABLES} 2>&1 | tail -c 20000"), 300)
    _, files = await self.sh(f"python3 {prompts.BIN}/selfcheck.py {shlex.quote(self.s.workdir)} {prompts.BIN}/task.md"
                             f" {prompts.BIN}/start 2>&1 | tail -c 20000", 600)
    problems = [x[:500] for x in files.splitlines() if x.startswith("PROBLEM")]
    msgs = [{"role": "system", "content": self.system(prompts.VERIFY)},
            {"role": "user", "content": (
                f"## Task\n{self.s.instruction}\n\n## Deliverable paths\n{paths[1]}\n\n"
                f"## HARD requirements the audit must cover\n{hard_list.strip() or '(none listed)'}\n\n"
                f"## Template check (conform.py, run by the harness; report every real MISMATCH as an issue)\n"
                f"{conform.strip() or '(no output)'}\n\n"
                f"## File check (selfcheck.py, run by the harness with no knowledge of the task; each PROBLEM is an issue"
                f" unless the task text allows it, each NOTE needs your judgement)\n{files.strip() or '(no output)'}")}]
    before = await self.sums()  # the verifier is read-only: a file it fixed by hand would not survive a rebuild
    home = f"{prompts.HOME}/"
    # what this audit looks at: the HARD ids it must cover, and which version of each deliverable (by checksum)
    await self.ctx.event("audit_start", hard_ids=sorted(verdict.hard_ids("", hard_list), key=int),
                         hard_file=clip(await self.read(prompts.HARD_FILE), 4000),
                         deliverables={p: d[:12] for p, d in before.items() if not p.startswith(home)})
    hidden = f"{prompts.NOTES}.audit"
    await self.sh(f"mv -f {prompts.NOTES} {hidden} 2>/dev/null; true")
    try:
      text, reason = await agent.run(self.ctx, msgs, until)
      gaps, broken = await self.hard_check(text, notes, hard_list)
      # v2's verifier passed a broken limit it never computed: a PASS must first finish its audit
      if gaps and reason == "done" and verdict.parse(text) == "PASS" and self.time_for(until):
        msgs.append({"role": "user", "content": prompts.AUDIT_GAPS.format(gaps="\n".join(gaps))})
        more, reason = await agent.run(self.ctx, msgs, until)
        text = f"{text}\n\n(After the harness asked to complete the audit:)\n{more}"
        gaps, broken = await self.hard_check(text, notes, hard_list)
    finally:
      await self.sh(f"[ -e {hidden} ] && mv -f {hidden} {prompts.NOTES}; true")
    after = await self.sums()
    # logged, not failed: a verifier that re-runs the build rewrites zips with new timestamps, and a forced FAIL would
    # then block every PASS; new scratch files in build/ are not edits
    if changed := sorted(p for p in before.keys() | after.keys() if before.get(p) != after.get(p)
                         and (p in before or not p.startswith(f"{prompts.HOME}/build/"))):
      await self.ctx.symptom("verifier_edited", " ".join(changed))
    cut = reason in ("wrap_up", "broke")  # an audit cut short never passes
    if cut:
      why = "ran out of time" if reason == "wrap_up" else "stopped on a model error"
      text = (text or "(the verifier gave no report)") + (
          f"\n(The verifier {why} before finishing; any PASS above is treated as FAIL: the audit is incomplete.)")
      # one whose wrap-up still wrote the whole report ranks its version, each unchecked requirement counted as a gap:
      # without it the only full audit was the first, and the worst version came back (pleh-20261214-023434, seismic)
      if reason == "broke" or not verdict.full_report(text):
        await self.ctx.event("audit", verdict="FAIL", said=verdict.parse(text), cut_short=reason)
        return "FAIL", text
    gone = await self.missing()  # a weak verifier once passed five missing files
    found = ([self.missing_note(gone)] if gone else []) + [f"HARD: {x}" for x in broken] + [
        f"Audit incomplete: {x}" for x in gaps] + [f"File check: {x}" for x in problems]
    await self.s.log(f"hard checks: {len(broken)} broken or unregistered, {len(gaps)} audit gaps")
    last = verdict.parse(text) if not found and not cut else "FAIL"
    self.rank = (bool(gone), sum(map(verdict.weight, broken + gaps)) + len(problems), last != "PASS")
    await self.ctx.event("audit", verdict=last, said=verdict.parse(text), broken=broken, gaps=gaps,
                         missing=gone.splitlines(), rank=self.rank, edited=changed,
                         **({"cut_short": reason} if cut else {}))
    if not found:
      return last, text
    return "FAIL", text + "\n(The harness found these; any PASS above counts as FAIL.)\n" + "\n".join(found)

  async def solve(self):
    s, b = self.s, self.b
    await self.sh(f"mkdir -p {prompts.HOME}/build {prompts.HOME}/verify {prompts.BIN}")
    for name in sorted(os.listdir(HELPERS)):
      if name.endswith(".py") and not name.startswith("_"):
        with open(os.path.join(HELPERS, name), encoding="utf-8") as f, contextlib.suppress(taskbridge.TaskError):
          await s.write_file(f"{prompts.BIN}/{name}", f.read())
    with open(SELFCHECK, encoding="utf-8") as f, contextlib.suppress(taskbridge.TaskError):
      await s.write_file(f"{prompts.BIN}/selfcheck.py", f.read())
    with contextlib.suppress(taskbridge.TaskError):
      await s.write_file(f"{prompts.BIN}/task.md", s.instruction)
    await self.sh(f"touch {prompts.BIN}/start")  # selfcheck counts files newer than this as written by the run
    await self.tb.connect_mcp()
    await s.log(f"model {agent.MODEL}, effort {agent.EFFORT}, cap {b.cap}")
    await self.ctx.event("run_start", model=agent.MODEL, effort=agent.EFFORT, cap=b.cap, total=b.total)

    if os.environ.get("PLEH_MODE") == "solo":
      return await self.solo()
    helpers = self.start_helpers()
    try:
      return await self.main_line(helpers)
    finally:
      for task in helpers.values():  # none outlives the run, whatever ended it
        task.cancel()
      await asyncio.gather(*helpers.values(), return_exceptions=True)

  async def solo(self):
    """Version B: one model in one conversation, staged as agy-entry stages agy: solve; check with selfcheck's
    findings; audit in a new conversation; fix while a PROBLEM is left. No orient, helpers, verifier, snapshots or rollback."""
    s, b = self.s, self.b
    box = stages.BOX
    await self.sh(f"mkdir -p {box} && cp {prompts.BIN}/selfcheck.py {prompts.BIN}/task.md {box}/"
                  f" && cp -p {prompts.BIN}/start {box}/start")
    left = b.left()
    minutes = "an unknown number of" if left is None else int(left // 60)
    msgs = [{"role": "system", "content": self.system(prompts.COMMON) + "\n\n" + stages.RULES.format(minutes=minutes)},
            {"role": "user", "content": s.instruction}]
    # a stage wraps up while the later ones still have their minimum time once its wrap-up call is back
    w = agent.WRAP_UP_SEC
    reserve = {"solve": stages.CHECK_MIN_SEC + stages.FIX_MIN_SEC + w, "check": stages.FIX_MIN_SEC + w,
               "audit": stages.FIX_MIN_SEC + w, "fix": 0.0}
    stage = "solve"
    while True:
      await self.phase(stage)
      until = max(self.report_until(), reserve[stage])
      text, reason = await agent.run(self.ctx, msgs, until, final=True)
      await self.ctx.event("stage_end", stage=stage, reason=reason)
      nxt = stages.following(stage, b.left())
      if not nxt or b.money_soft():
        break
      code, out = await self.sh(f"cd {shlex.quote(s.workdir)} && {stages.FINDINGS}", 300)
      findings = out.strip()[:12_000] if code == 0 else stages.NO_SCRIPT
      ask = stages.prompt(nxt, findings)
      await self.dump(f"selfcheck before {nxt}", findings)
      if not ask:
        break
      if nxt in stages.FRESH:  # a reviewer that never saw how the work was done
        msgs = msgs[:1]
      elif msgs[-1]["role"] != "assistant":  # agent.run keeps a reply with text only: the next ask must follow one
        msgs.append({"role": "assistant", "content": text or "(no reply)"})
      msgs.append({"role": "user", "content": ask})
      stage = nxt
    await self.trace()
    await s.log(f"done: {b.summary()}")
    await self.ctx.event("run_end", spent=round(b.spent, 4), calls=b.calls, **b.tokens,
                         symptoms=dict(self.ctx.symptom.seen), final_chars=len(s.final_message or ""))
    return s.final_message

  async def main_line(self, helpers):
    s, b = self.s, self.b
    # orient
    await self.phase("orient")
    msgs = [{"role": "system", "content": self.system(prompts.ORIENT)},
            {"role": "user", "content": s.instruction}]
    text, reason = await agent.run(self.ctx, msgs, b.at(ORIENT_UNTIL))
    if not (await self.read(prompts.NOTES)).strip():
      await self.ctx.symptom("no_notes", f"{prompts.NOTES} is missing or empty after orient")
      if text.strip():  # a wrap-up allows no tool call: its reply is all that is left of the reading
        with contextlib.suppress(taskbridge.TaskError):
          await s.write_file(prompts.NOTES, f"# Notes (orient ran out of time; this is its last reply)\n\n{text}")
    # a wrap-up allows no tool call, so an orient cut short before it wrote the HARD list could not write it then
    # (pleh-20261208-072547: three audits ran with an empty list). It has read the documents: the same conversation
    # writes the list in a short turn of its own
    left = b.left()
    until = max(b.at(BUILD_UNTIL), 0.0 if left is None else left - b.at(HARD_LIST_LEN))
    if reason == "wrap_up" and not verdict.hard_ids("", await self.read(prompts.HARD_FILE)) and self.time_for(until):
      await s.log(f"orient ended ({reason}) with no R<n> line in {prompts.HARD_FILE}: a turn to write it")
      msgs.append({"role": "user", "content": prompts.HARD_LIST})
      await agent.run(self.ctx, msgs, until)
    await self.ctx.event("orient_end", reason=reason, notes_chars=len(await self.read(prompts.NOTES)),
                         hard_ids=len(verdict.hard_ids("", await self.read(prompts.HARD_FILE))))
    await self.mark_start()

    # build
    await self.phase("build")
    # its money bound starts from what orient spent (flash orient alone spent $0.65-0.85 of a $0.70 bound)
    until, spend_until = b.at(BUILD_UNTIL), b.spent + b.cap * BUILD_SPEND if b.cap else None
    left = b.left()

    async def nothing_on_disk():
      return None if await self.built() else prompts.WRITE_NOW

    # halfway through the first build in time or money, nothing on disk: write the deliverables now (v2 builders
    # spent 2.3 h, flash ones $1.9, on the hardest computation first and left nothing to grade)
    halfway = (None if left is None else (left + until) / 2,
               None if spend_until is None else (b.spent + spend_until) / 2, nothing_on_disk)
    await self.work(until, await self.code_so_far(), spend_until=spend_until, checkpoint=halfway)
    gone = await self.missing()
    if gone == "NO_LIST" or any(not p.startswith("/") for p in gone.splitlines()):
      await self.ctx.symptom("bad_deliverables_list", gone[:300])
    if gone and self.time_for(b.at(STOP_WORK)):
      await s.log(f"deliverables missing after build: {gone[:500]}")
      await self.phase("build missing")
      await self.work(self.step_until(FIX_LEN), self.missing_note(gone))
    if not await self.built():
      await self.ctx.symptom("nothing_built", (await self.missing())[:300])

    if ask := await self.reconcile_ask(helpers):
      if self.time_for(until := self.fix_until(RECONCILE_LEN)):
        await self.phase("reconcile")
        await self.work(until, ask)

    # the best audited version is kept, a failing one too: a run with no PASS hands in its best round, not its last
    # unaudited fix (heat-rejection, pleh-20261207-212409: 1 limit broken in round 5, then fix 5 went in unchecked)
    best, dirty, opt_rounds, last = None, True, 0, "FAIL"

    async def keep_if_best():
      nonlocal best
      # never a version with a deliverable missing: a supplied stub tars fine and would overwrite a later real file
      if self.rank is not None and not self.rank[0] and (best is None or self.rank <= best):
        kept = await self.snapshot()
        await self.ctx.event("snapshot", ok=kept, rank=self.rank, best_before=best)
        if kept:
          best = self.rank
          self.unrestored = True

    for n in range(MAX_ROUNDS):
      if not self.verify_room(self.step_until(VERIFY_LEN)):
        break
      await self.phase(f"verify {n + 1}")
      until, differs = self.step_until(VERIFY_LEN), False
      if n == 0 and REGISTER_CLERKS:
        (last, report), formulas = await asyncio.gather(self.verify(until), self.formula_audit(until))
        differs = "DIFFERS" in formulas
        report += f"\n\n## Formula audit (another reviewer: the code under build/ against its sources)\n{formulas}"
      else:
        last, report = await self.verify(until)
      dirty = self.rank is None  # a cut-short audit leaves the work unchecked: the final check may still fit
      await s.log(f"round {n + 1}: verifier {last}; {b.summary()}")
      await self.dump(f"round {n + 1} verifier report", report)
      await keep_if_best()
      if last == "PASS" and not differs:
        if opt_rounds >= MAX_OPT_ROUNDS:
          break
        opt_rounds += 1
        follow = prompts.OPTIMIZE.format(report=report)
      else:
        follow = prompts.FIX.format(report=report)
      if not self.time_for(self.fix_until()):
        break
      await self.phase(f"{'optimize' if last == 'PASS' and not differs else 'fix'} {n + 1}")
      await self.work(self.fix_until(), follow)
      dirty = True

    # work after the last verdict is unchecked: check it once more if time allows
    floor = self.report_until() + MIN_STEP_SEC
    left = b.left()
    until = floor if left is None else max(floor, left - b.at(VERIFY_LEN))
    if dirty and best is not None and self.verify_room(until):
      await self.phase("final check")
      last, report = await self.verify(until)
      dirty = self.rank is None
      await s.log(f"final check: verifier {last}")
      await self.dump("final check verifier report", report)
    # unaudited work (no time or money left for the final check) never beats an audited version
    # not `!= best`: a better round whose snapshot failed must not be swapped for the older tarball
    if best is not None and (dirty or self.rank is None or self.rank > best):
      await self.ctx.event("restore", best=best, last=self.rank, unaudited_work=dirty)
      await self.restore()
    self.unrestored = False  # from here the tree holds the version to hand in; a crash must not roll back a rescue

    # a missing deliverable scores zero: spend the time and money kept back to write what exists
    gone, left = await self.missing(), b.left()
    if gone and not b.money_hard() and (left is None or left - self.report_until() >= MIN_STEP_SEC):
      await s.log(f"rescue: deliverables missing at the end: {gone[:500]}")
      await self.phase("rescue")
      await self.work(self.report_until(), prompts.RESCUE.format(what=self.missing_note(gone)), past_soft_cap=True)
    await self.trace()  # before the report: the deliverables are final and the final message must not be late
    # report
    await self.phase("report")
    msgs = [{"role": "system", "content": self.system(prompts.REPORT)},
            {"role": "user", "content": f"## Task\n{s.instruction}\n\n## Notes\n{await self.notes()}"}]
    if not b.money_hard():
      async with self.deliverables_locked():
        await agent.run(self.ctx, msgs, self.report_until() / 3, final=True)
    await s.log(f"symptoms: {self.ctx.symptom.summary()}")
    await s.log(f"done: {b.summary()}")
    await self.ctx.event("run_end", spent=round(b.spent, 4), calls=b.calls, **b.tokens,
                         symptoms=dict(self.ctx.symptom.seen), final_chars=len(s.final_message or ""))
    return s.final_message


async def solve(session):
  live = LiveSession(session)
  await live.emit("run_start", workdir=session.workdir, model=agent.MODEL)
  run = Run(live)
  try:
    return await run.solve()
  except Stop as stop:  # dev only (STOP_ON_SYMPTOMS=1): what is on disk is still graded
    await live.log(f"stopped early on symptom {stop}; symptoms: {run.ctx.symptom.summary()}")
    await run.ctx.event("run_end", stopped_on=str(stop), spent=round(run.b.spent, 4), calls=run.b.calls,
                        **run.b.tokens, symptoms=dict(run.ctx.symptom.seen))
    if run.unrestored:
      await run.restore()
    await run.trace()
    return f"Stopped early by the harness (dev mode) on symptom {stop}."
  except BaseException:
    # what is on disk is graded even after a crash: unaudited work must not replace the best audited snapshot
    if run.unrestored:
      with contextlib.suppress(Exception):
        await run.restore()
    await run.trace()  # solve() traces before its report; this covers a crash before that
    raise
