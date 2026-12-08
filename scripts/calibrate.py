"""Compares each trial's audits with what its grader found: how far can a verifier PASS be trusted?

Dev analysis only, over runs already on disk (no model call): the harness itself never reads a grader.

  python3 scripts/calibrate.py [../ple/runs] > calibration.md

The grader scores only the version handed in, so only the audit of that version (the last snapshot when one was
restored, else the last audit) is compared with it. Ids differ (the verifier's R<n>, the grader's families): the
detail sections list both sides for a reader to match.
"""

import glob
import json
import os
import re
import sys

CHECKS = re.compile(r"harness: hard checks: (\d+) broken or unregistered, (\d+) audit gaps")
AUDIT = re.compile(r"harness: (round \d+|final check): verifier (PASS|FAIL)")
FOUND = re.compile(r"(HARD|Audit incomplete): (.*)")


def audits(log):
  """The audits of a harness log, in order, and the one whose version was handed in.

  Each is {label, verdict, broken, gaps, snapshot, found}; broken and gaps are None for an audit cut short."""
  out, counts, restored, open_ = [], (None, None), False, False
  for line in log.splitlines():
    if m := CHECKS.match(line):
      counts = int(m.group(1)), int(m.group(2))
    elif m := AUDIT.match(line):
      out.append(dict(label=m.group(1), verdict=m.group(2), broken=counts[0], gaps=counts[1], snapshot=False,
                      found=[]))
      counts, open_ = (None, None), True
    elif line.startswith("harness: snapshot: OK") and out:
      out[-1]["snapshot"] = True
    elif line.startswith("harness: restored best snapshot"):
      restored = True
    elif line.startswith("harness: phase "):
      open_ = False  # the report of the last audit is logged before the next step starts
    elif open_ and (m := FOUND.match(line)):
      out[-1]["found"].append(m.group(0))
  kept = [a for a in out if a["snapshot"]]
  return out, (kept[-1] if restored and kept else out[-1] if out else None)


def _load(path):
  try:
    with open(path, encoding="utf-8") as f:
      return json.load(f)
  except (OSError, ValueError):
    return {}


def grade(trial):
  """What the grader said: {reward, feasible, hard, failed}. failed maps a family to (kind, reason), kind
  'engineering' (the work is wrong), 'register' (met, but not registered) or 'failed' (the grader does not say)."""
  m, paper = _load(f"{trial}/verifier/metrics.json"), _load(f"{trial}/verifier/paper_score.json")
  note, failed = str(paper.get("note", "")), {}
  rate = next((m[k] for k in ("hard_pass_rate", "hard_rate") if k in m), None)
  feasible = next((m[k] for k in ("hard_feasible_all_scenarios", "feasible_all_scenarios") if k in m), None)
  if feasible is None and rate is not None:
    feasible = rate >= 1
  if feasible is None and (g := re.search(r"\bG=(\d)", note)):
    feasible = g.group(1) == "1"
  gates = [v.get("passed") if isinstance(v, dict) else v for v in (m.get("gates") or {}).values()]
  gates += [v.get("pass") for v in ((m.get("report") or {}).get("layers") or {}).values() if isinstance(v, dict)]
  gates = [x for x in gates if x is not None]  # a layer that only scores (the objective) passes nothing
  if feasible is None and gates:  # tasks graded by gates or layers instead of hard families
    feasible = all(gates)
  hard = next((x.group(1) for x in (re.search(p, note) for p in (r"\bh=(\d+/\d+)", r"mean_h=([\d.]+)")) if x), None)
  for families in (m.get("unengineered") or {}).values():  # {scenario: {family: {ok, engineered, why}}}
    for name, f in families.items():
      if name in m.get("hard_families", [name]) and failed.get(name, ("register",))[0] == "register":
        failed[name] = ("register" if f.get("ok") else "engineering", "; ".join(f.get("why", []))[:200])
  for name, met in (m.get("families_satisfied") or {}).items():  # {family: 0|1}, hard ones named H<nn>
    why = list(m.get("_fail_detail", {}).get(name, []))
    why += [w for s in m.get("_scen_detail", {}).values() for w in s.get(name, [])]
    if name.startswith("H") and not met:
      failed[name] = ("engineering", "; ".join(why)[:200])
    elif name.startswith("H") and not m.get("families_registered", {}).get(name, 1):
      failed[name] = ("register", "not registered")
  scenarios = m.get("scenarios")
  for s in scenarios.values() if isinstance(scenarios, dict) else ():  # {scenario: {failed, unregistered}}
    for name in s.get("unregistered", []) if isinstance(s, dict) else ():
      failed.setdefault(name, ("register", "not registered (hard or soft: the grader does not say)"))
    for name in s.get("failed", []) if isinstance(s, dict) else ():
      failed[name] = ("failed", "failed (hard or soft: the grader does not say)")
  return dict(reward=paper.get("reward", m.get("combined_score")), feasible=feasible, hard=hard, failed=failed)


def trials(runs):
  for trial in sorted(glob.glob(os.path.join(runs, "pleh-*", "attempt*", "jobs", "*", "*__*"))):
    if "-regrade" in trial:
      continue
    try:
      with open(f"{trial}/agent/my-ple-harness.txt", encoding="utf-8", errors="replace") as f:
        every, handed_in = audits(f.read())
    except OSError:
      continue
    if handed_in:
      yield trial, every, handed_in, grade(trial)


def outcome(audit, g):
  """The handed-in audit against the grader's hard gate."""
  if g["feasible"] is None:
    return "no hard gate reported"
  if audit["verdict"] == "PASS":
    return "agree: PASS" if g["feasible"] else "false PASS"
  return "false FAIL" if g["feasible"] else "agree: FAIL"


def main(runs):
  rows, details, tally = [], [], {}
  for trial, every, handed_in, g in trials(runs):
    run, task = trial.split(os.sep)[-5], os.path.basename(trial).split("__")[0]
    kinds = [k for k, _ in g["failed"].values()]
    result = outcome(handed_in, g)
    tally[result] = tally.get(result, 0) + 1
    series = " ".join(f"{a['verdict'][0]}{'?' if a['broken'] is None else a['broken'] + a['gaps']}"
                      f"{'*' if a is handed_in else ''}" for a in every)
    rows.append(f"| {run} | {task} | {series} | {handed_in['label']} {handed_in['verdict']} | {g['hard'] or '-'}"
                f" | {'-' if g['feasible'] is None else int(g['feasible'])}"
                f" | {kinds.count('engineering')} / {kinds.count('register')} / {kinds.count('failed')}"
                f" | {g['reward'] if g['reward'] is None else round(g['reward'], 3)} | {result} |")
    if g["failed"]:
      details += [f"\n### {run} / {task}\n", f"Handed in: {handed_in['label']}, verifier {handed_in['verdict']}.",
                  "\nThe grader failed:\n"]
      details += [f"- {name} ({kind}): {why}" for name, (kind, why) in sorted(g["failed"].items())]
      details += ["\nThat audit's own findings:\n"] + [f"- {x}" for x in handed_in["found"] or ["none"]]
  print("# Verifier calibration\n\nOne row per trial with at least one audit. Audits: verdict and its count of"
        " broken HARD lines plus audit gaps, in order (`?` cut short); `*` marks the version handed in."
        " Failed: engineering / register only / unclassified.\n")
  print("| run | task | audits | handed in | grader hard | G | failed | reward | result |\n" + "|" + "---|" * 9)
  print("\n".join(rows))
  print("\n## Tally\n\n" + "\n".join(f"- {k}: {n}" for k, n in sorted(tally.items())))
  print("\n## Detail\n" + "\n".join(details))


if __name__ == "__main__":
  main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "..", "ple", "runs"))
