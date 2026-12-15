import asyncio
import subprocess
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest  # noqa: E402

from pleh.loop import agent  # noqa: E402
from pleh.phases import orchestrator  # noqa: E402
from pleh.phases import verdict  # noqa: E402
from pleh.loop.budget import Budget, cost_usd, is_local_url  # noqa: E402
from pleh.loop.live import LiveSession  # noqa: E402
from pleh.tools.toolbox import clip, replace_once, slice_lines  # noqa: E402


def test_cost_flash_matches_first_run():
  # first run: 18,862,209 in (17,749,922 cached), 264,921 out -> ~$3.16 at Vertex intro rates
  c = cost_usd("gemini-3.8-flash", 18_862_209, 264_921, 17_749_922)
  assert 3.0 < c < 3.3
  assert cost_usd("gemma-4-26b", 1_000_000, 1_000_000, 0) == pytest.approx(0.75)
  assert cost_usd("openai-compatible/gemini-2.5-flash-lite", 1_000_000, 1_000_000, 900_000) == pytest.approx(0.419)
  assert cost_usd("gemini/gemini-2.5-flash-lite", 1_000_000, 0, 0) == pytest.approx(0.10)
  assert cost_usd("openai-compatible/deepseek-v4.1-flash", 1_000_000, 1_000_000, 900_000) == pytest.approx(0.6177)


def test_unknown_model_priced_conservatively():
  assert cost_usd("mystery", 1_000_000, 0, 0) == 1.25


def test_local_models_are_free(monkeypatch):
  assert is_local_url("http://localhost:11434/v1")
  assert is_local_url("host.docker.internal:11434")
  assert is_local_url("http://172.17.0.1:8080/v1")
  assert not is_local_url("host.docker.internal:4000")  # paid Vertex proxy
  assert not is_local_url("https://llm.example.org/v1")
  assert cost_usd("openai-compatible/llama3.2:3b", 1_000_000, 500_000, 0, local=True) == 0.0
  assert cost_usd("openai-compatible/gemma-4-26b", 1_000_000, 500_000, 0, local=True) == 0.0
  with monkeypatch.context() as m:  # a metered name:tag model is priced, so its money cap fires
    m.setenv("OPENAI_BASE_URL", "http://172.17.0.1:11435/v1")
    m.setenv("MODEL_METERED", "1")
    metered = Budget("openai-compatible/qwen3:32b", deadline=1000.0, cap_usd=1.0)
    metered.add(1_000_000, 0, 0)
    assert metered.spent == 1.25 and metered.money_hard()
  monkeypatch.setenv("OPENAI_BASE_URL", "http://host.docker.internal:11434/v1")
  b = Budget("openai-compatible/custom-gguf", deadline=1000.0, cap_usd=1.0)
  b.add(2_000_000, 500_000, 0)
  assert b.local and b.spent == 0.0 and not b.money_soft()


def test_metered_model_behind_local_proxy(monkeypatch):
  monkeypatch.setenv("OPENAI_BASE_URL", "http://host.docker.internal:11435/v1")
  monkeypatch.setenv("MODEL_METERED", "1")
  b = Budget("openai-compatible/deepseek-v4.1-flash", deadline=1000.0, cap_usd=1.0)
  b.add(1_000_000, 1_000_000, 0)
  assert not b.local and b.spent == pytest.approx(0.75)


def test_budget_caps_and_time():
  now = [0.0]
  b = Budget("gemini-3.8-flash", deadline=1000.0, cap_usd=1.0, clock=lambda: now[0])
  assert b.at(0.15) == 150 and b.share_left() == 1.0
  b.add(1_200_000, 0, 0)  # $0.90
  assert b.money_soft() and not b.money_hard()
  b.add(200_000, 0, 0)  # $1.05
  assert b.money_hard()
  now[0] = 900
  assert b.left() == 100


def test_no_cap_means_unlimited():
  b = Budget("gemini-3.8-flash", None, cap_usd=0)
  b.add(10**9, 10**9, 0)
  assert not b.money_soft() and b.left() is None and b.at(0.5) == 0


@pytest.mark.parametrize("text,want", [
    ("## Issues\nnone\nVERDICT: PASS", "PASS"),
    ("**VERDICT: PASS**", "PASS"),
    ("verdict - fail", "FAIL"),
    ("VERDICT: PASS\nlater\nVERDICT: FAIL", "FAIL"),
    ("PASS", "FAIL"),  # a bare PASS is not an explicit verdict
    ("", "FAIL"),
    (None, "FAIL"),
])
def test_verdict(text, want):
  assert verdict.parse(text) == want


def test_slice_and_clip_and_replace():
  text = "\n".join(f"l{i}" for i in range(1, 11))
  assert slice_lines(text) == text
  assert slice_lines(text, 3, 2) == "[lines 3-4 of 10]\nl3\nl4"
  assert "characters cut" in clip("x" * 50, limit=10)
  assert replace_once("a b c", "b", "B") == "a B c"
  with pytest.raises(ValueError):
    replace_once("a a", "a", "b")


def test_shorten_cuts_older_half():
  msgs = [{"role": "tool", "content": "x" * 5000} for _ in range(4)]
  assert agent.shorten(msgs)
  assert len(msgs[0]["content"]) < 1200 and len(msgs[3]["content"]) == 5000


class FakeSession:
  def __init__(self, total=21600):
    self.now = 0.0
    self.deadline = total
    self.instruction, self.workdir, self.mcp_servers = "Do the task.", "/w", []
    self.final_message, self.logs, self.cmds = "", [], []

  async def log(self, t):
    self.logs.append(t)

  async def exec(self, command, timeout_sec=120):
    self.cmds.append(command)
    return {"exit_code": 0, "output": "OK" if "tar" in command else ""}

  async def read_file(self, path):
    return b"notes"

  async def write_file(self, path, data, append=False):
    self.written = getattr(self, "written", []) + [path]
    return len(data)


def run_flow(verdicts, monkeypatch, step_sec=600, after_optimize=None):
  s = FakeSession()
  monkeypatch.setattr(orchestrator.agent, "MODEL", "gemini-3.8-flash")
  r = orchestrator.Run(s)
  r.b.clock = lambda: s.now
  r.b.start, r.b.total = 0.0, s.deadline
  seq, roles = iter(verdicts), []

  async def fake_run(ctx, msgs, until, final=False, handover=False, **kw):
    role = msgs[0]["content"].split("Your role: ")[1].split(".")[0]
    roles.append(role)
    s.now = max(s.now + step_sec, 0)
    if after_optimize and "verifier found no issue" in msgs[1]["content"]:
      s.now = after_optimize(s)
    if role == "INDEPENDENT VERIFIER":
      v = next(seq, "PASS")
      return v if "\n" in v else f"report\n## Reported values\nVERDICT: {v}", "done"
    if final:
      s.final_message = role
    return role, "done"

  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  asyncio.run(r.solve())
  return s, roles


def test_flow_fix_then_optimize_then_report(monkeypatch):
  s, roles = run_flow(["FAIL", "PASS", "PASS", "PASS", "PASS"], monkeypatch)
  assert roles[:2] == ["ORIENT", "BUILDER"]
  assert roles[-1] == "REPORTER" and s.final_message == "REPORTER"
  assert roles.count("INDEPENDENT VERIFIER") >= 2
  assert any("tar -czf" in c for c in s.cmds)
  assert s.now <= s.deadline


def test_the_helper_scripts_reach_the_task_container(monkeypatch):
  s, roles = run_flow(["PASS"], monkeypatch)
  assert {"/tmp/harness/bin/conform.py", "/tmp/harness/bin/normative.py", "/tmp/harness/bin/selfcheck.py",
          "/tmp/harness/bin/task.md"} <= set(s.written)


def test_a_file_check_problem_fails_a_passing_audit_and_goes_to_the_fixer(monkeypatch):
  real, sent = FakeSession.exec, []

  async def exec_(self, command, timeout_sec=120):
    if "selfcheck.py" in command:
      self.cmds.append(command)
      return {"exit_code": 0, "output": "PROBLEM model.ifc: 3 pairs of elements overlap\nNOTE x: judge"}
    return await real(self, command, timeout_sec)

  monkeypatch.setattr(FakeSession, "exec", exec_)
  monkeypatch.setattr(orchestrator.prompts, "FIX", "FIXER {report}")
  monkeypatch.setattr(orchestrator.prompts, "OPTIMIZE", "OPTIMIZER {report}")
  real_work = orchestrator.Run.work

  async def work(self, until, follow, **kw):
    sent.append(follow)
    return await real_work(self, until, follow, **kw)

  monkeypatch.setattr(orchestrator.Run, "work", work)
  run_flow(["PASS"] * 5, monkeypatch)
  fixes = [x for x in sent if x.startswith(("FIXER", "OPTIMIZER"))]
  assert fixes and all(x.startswith("FIXER") for x in fixes)
  assert "File check: PROBLEM model.ifc: 3 pairs of elements overlap" in fixes[0]


def test_flow_restores_snapshot_after_late_failure(monkeypatch):
  s, roles = run_flow(["PASS"] + ["FAIL"] * 20, monkeypatch)
  assert any("tar -xzf" in c for c in s.cmds)


def broken(n):
  """A failing report with `n` HARD limits broken."""
  rows = "".join(f"R{i} | q | 1.2 | 1.0 | 1.2 | n/a | /tmp/harness/verify/a.py\n" for i in range(1, n + 1))
  return f"## HARD checks\n{rows}VERDICT: FAIL"


def test_flow_with_no_pass_hands_in_its_best_failing_round(monkeypatch):
  s, roles = run_flow([broken(3), broken(1)] + [broken(2)] * 20, monkeypatch)
  assert sum("tar -czf" in c for c in s.cmds) == 2  # rounds 1 and 2, never a worse one
  assert any("tar -xzf" in c for c in s.cmds)
  assert roles[-1] == "REPORTER"


def test_flow_keeps_a_better_last_round_whose_snapshot_failed(monkeypatch):
  tars = []
  real = orchestrator.Run.snapshot

  async def snapshot_once(self):  # only the first snapshot works, as when later files outgrow SNAP_MAX_BYTES
    tars.append(1)
    return len(tars) == 1 and await real(self)

  monkeypatch.setattr(orchestrator.Run, "snapshot", snapshot_once)
  s, roles = run_flow([broken(3)] + [broken(1)] * 20, monkeypatch)
  assert len(tars) > 1 and not any("tar -xzf" in c for c in s.cmds)


def test_flow_never_snapshots_a_version_with_a_deliverable_missing(monkeypatch):
  async def gone(self):
    return "/out/model.ifc"

  monkeypatch.setattr(orchestrator.Run, "missing", gone)
  s, roles = run_flow([broken(0)] * 20, monkeypatch)
  assert not any("tar -" in c for c in s.cmds)


def test_flow_keeps_a_last_fix_the_final_check_finds_best(monkeypatch):
  s, roles = run_flow([broken(2)] * 8 + [broken(0)], monkeypatch, step_sec=300)
  assert roles.count("INDEPENDENT VERIFIER") == 9  # the 9th is the final check
  assert not any("tar -xzf" in c for c in s.cmds)


def test_flow_restores_when_optimize_is_left_unverified(monkeypatch):
  # the optimize step eats the time the final check needed
  s, roles = run_flow(["PASS"], monkeypatch, after_optimize=lambda s: s.deadline - 300)
  assert roles.count("INDEPENDENT VERIFIER") == 1
  assert any("tar -xzf" in c for c in s.cmds)


def test_flow_keeps_optimized_work_that_passes_the_final_check(monkeypatch):
  s, roles = run_flow(["PASS"] * 20, monkeypatch, step_sec=1500)
  assert not any("tar -xzf" in c for c in s.cmds)


def test_dump_chunks_under_log_limit():
  s = FakeSession()
  run = orchestrator.Run(s)
  asyncio.run(run.dump("notes", "x" * 40_000))
  assert len(s.logs) == 3 and all(len(t) <= 20_000 for t in s.logs)
  assert s.logs[0].startswith("=== notes (1/3) ===")


def test_cut_short_verifier_never_passes(monkeypatch):
  s = FakeSession()
  r = orchestrator.Run(s)

  async def fake_run(ctx, msgs, until, final=False, handover=False, **kw):
    return "looked at half of it\nVERDICT: PASS", "wrap_up"

  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  last, report = asyncio.run(r.verify(0))
  assert last == "FAIL" and "ran out of time" in report
  assert any("rm -rf /tmp/harness/verify" in c for c in s.cmds)


def test_handover_keeps_the_step_instructions(monkeypatch):
  s = FakeSession()
  r = orchestrator.Run(s)
  r.b.clock = lambda: s.now
  r.b.start, r.b.total, r.b.deadline = 0.0, 21600, 21600
  seen = []

  async def fake_run(ctx, msgs, until, final=False, handover=False, **kw):
    seen.append(msgs[1]["content"])
    return "saved", "handover" if len(seen) == 1 else "done"

  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  asyncio.run(r.work(0, "FIX THESE: issue 1"))
  assert len(seen) == 2 and all("FIX THESE: issue 1" in m for m in seen)
  assert "earlier conversation handed over" in seen[1]


def test_no_verify_without_room_to_finish():
  s = FakeSession()
  r = orchestrator.Run(s)
  r.b.clock = lambda: s.now
  r.b.start, r.b.total, r.b.deadline = 0.0, 21600, 21600
  s.now = 21600 - 3000  # 3000 s left: a verify ending at 2160 s left gets 840 s < half of 2160
  assert not r.verify_room(r.step_until(orchestrator.VERIFY_LEN))
  s.now = 21600 - 8000
  assert r.verify_room(r.step_until(orchestrator.VERIFY_LEN))


def test_live_session_writes_structured_events(tmp_path):
  class Raw:
    def __init__(self):
      self.final_message = ""

    async def log(self, text):
      pass

    async def usage(self, *args):
      pass

    async def exec(self, command, timeout_sec=120):
      return {"exit_code": 0, "output": "done", "timed_out": False}

    async def read_file(self, path):
      return b"abc"

    async def write_file(self, path, content, append=False):
      return len(content)

  async def go():
    raw = Raw()
    live = LiveSession(raw, str(tmp_path / "live.jsonl"))
    live.final_message = "final"
    await live.log("phase build")
    await live.usage("m", 1, 2, 3)
    await live.exec("echo hi")
    await live.read_file("/x")
    await live.write_file("/y", "abc")
    return raw

  raw = asyncio.run(go())
  import json
  events = [json.loads(line) for line in (tmp_path / "live.jsonl").read_text().splitlines()]
  kinds = [e["event"] for e in events]
  assert raw.final_message == "final"
  assert kinds == ["log", "usage", "exec_start", "exec_end", "read_start", "read_end", "write_start", "write_end"]
  assert events[3]["output"] == "done" and events[5]["bytes"] == 3


def test_live_write_of_non_text_content_returns_an_error(tmp_path):
  from pleh.tools import toolbox as tools

  class Raw:
    async def write_file(self, path, data, append=False):
      if not isinstance(data, (bytes, bytearray, str)):
        raise tools.taskbridge.TaskError("write_file: the data is bytes or text")
      return len(data)

  box = tools.Toolbox(LiveSession(Raw(), str(tmp_path / "live.jsonl")))
  call = {"name": "write_file", "arguments": '{"path": "/y", "content": null}'}
  assert asyncio.run(box.run(call)).startswith("error:")


def test_rescue_writes_missing_deliverables_past_the_soft_cap(monkeypatch):
  s = FakeSession()
  monkeypatch.setattr(orchestrator.agent, "MODEL", "gemini-3.8-flash")
  r = orchestrator.Run(s)
  r.b.clock = lambda: s.now
  r.b.start, r.b.total, r.b.deadline, r.b.cap = 0.0, 21600, 21600, 2.0
  calls = []

  async def fake_run(ctx, msgs, until, final=False, handover=False, **kw):
    calls.append((msgs[1]["content"], kw.get("past_soft_cap", False)))
    s.now += 300
    r.b.spent = 1.8  # the soft cap ($1.70) is hit during the first step
    return "ok", "done"

  async def missing():
    return "/out/submission.zip"

  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  monkeypatch.setattr(r, "missing", missing)
  asyncio.run(r.solve())
  rescue = [c for c in calls if "almost out" in c[0]]
  assert len(rescue) == 1 and rescue[0][1] and "/out/submission.zip" in rescue[0][0]
  assert any("rescue: deliverables missing" in t for t in s.logs)


def test_missing_reads_a_last_line_without_newline(tmp_path, monkeypatch):
  ok = tmp_path / "ok.txt"
  ok.write_text("x")
  lst = tmp_path / "deliverables.txt"
  lst.write_text(f"{ok}\n{tmp_path}/gone.zip")  # models often omit the final newline
  monkeypatch.setattr(orchestrator.prompts, "DELIVERABLES", str(lst))
  r = orchestrator.Run(FakeSession())

  async def sh(command, timeout=120):
    p = subprocess.run(["bash", "-c", command], capture_output=True, text=True)
    return p.returncode, p.stdout

  monkeypatch.setattr(r, "sh", sh)
  assert asyncio.run(r.missing()) == f"{tmp_path}/gone.zip"


class FakeClient:
  """chat.completions.create: a tool call per reply until `calls` replies, then a plain answer."""

  def __init__(self, on_call, calls=3):
    self.on_call, self.calls, self.seen = on_call, calls, []
    self.chat = self
    self.completions = self

  async def create(self, **req):
    from openai.types.chat import ChatCompletion
    self.seen.append([dict(m) for m in req["messages"]])
    self.on_call()
    tool = len(self.seen) < self.calls and req["tool_choice"] == "auto"
    msg = {"role": "assistant", "content": None if tool else "done"}
    if tool:
      msg["tool_calls"] = [{"id": f"c{len(self.seen)}", "type": "function",
                            "function": {"name": "bash", "arguments": '{"command": "ls"}'}}]
    return ChatCompletion.model_validate({
        "id": "x", "object": "chat.completion", "created": 0, "model": "m",
        "choices": [{"index": 0, "finish_reason": "tool_calls" if tool else "stop", "message": msg}],
        "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}})


class FakeToolbox:
  shown = []

  def functions(self):
    return []

  async def run(self, fn):
    return "ok"


def checkpoint_run(monkeypatch, checkpoint, step_sec=100):
  s = FakeSession()
  b = Budget("gemini-3.8-flash", 1000, 0, clock=lambda: s.now)
  b.start, b.total = 0.0, 1000
  fake = FakeClient(lambda: setattr(s, "now", s.now + step_sec))
  monkeypatch.setattr(agent, "client", lambda: fake)
  monkeypatch.setattr(agent, "USAGE_FILE", os.devnull)
  s.usage = lambda *a: asyncio.sleep(0)
  ctx = agent.Ctx(s, b, FakeToolbox())
  msgs = [{"role": "system", "content": "sys"}, {"role": "user", "content": "task"}]
  text, reason = asyncio.run(agent.run(ctx, msgs, 0, checkpoint=checkpoint))
  return s, fake, msgs


def test_checkpoint_fires_once_in_the_same_conversation(monkeypatch):
  checks = []

  async def check():
    checks.append(1)
    return "WRITE THEM NOW"

  # 1000 s total, 100 s per call: under 850 s left after the second call
  s, fake, msgs = checkpoint_run(monkeypatch, (850, None, check), step_sec=100)
  asked = [m for m in msgs if m.get("content") == "WRITE THEM NOW"]
  assert checks == [1] and len(asked) == 1 and msgs[0]["content"] == "sys"
  assert not any(m.get("content") == "WRITE THEM NOW" for m in fake.seen[1])
  assert any(m.get("content") == "WRITE THEM NOW" for m in fake.seen[2])
  assert any(t.startswith("checkpoint: WRITE THEM NOW") for t in s.logs)


def test_a_hung_call_is_logged_and_retried(monkeypatch):
  class HangsOnce(FakeClient):
    async def create(self, **req):
      if not self.seen:
        self.seen.append(None)
        await asyncio.Event().wait()  # no byte, ever
      return await super().create(**req)

  s = FakeSession()
  b = Budget("gemini-3.8-flash", 1000, 0, clock=lambda: s.now)
  fake = HangsOnce(lambda: None, calls=1)
  monkeypatch.setattr(agent, "client", lambda: fake)
  monkeypatch.setattr(agent, "USAGE_FILE", os.devnull)
  wait_for = asyncio.wait_for
  monkeypatch.setattr(agent.asyncio, "wait_for", lambda coro, timeout: wait_for(coro, 0.05))
  s.usage = lambda *a: asyncio.sleep(0)
  ctx = agent.Ctx(s, b, FakeToolbox())
  msgs = [{"role": "user", "content": "task"}]
  assert asyncio.run(agent.run(ctx, msgs, 0)) == ("done", "done")
  assert "model call timed out after 1000 s; again" in s.logs


def test_checkpoint_adds_nothing_when_check_finds_work_on_disk(monkeypatch):
  async def check():
    return None

  s, fake, msgs = checkpoint_run(monkeypatch, (None, 0.0, check))
  assert [m["role"] for m in msgs[:2]] == ["system", "user"] and sum(m["role"] == "user" for m in msgs) == 1
  assert not any(t.startswith("checkpoint") for t in s.logs)


def test_first_build_gets_a_halfway_write_now_checkpoint(monkeypatch):
  s = FakeSession()
  monkeypatch.setattr(orchestrator.agent, "MODEL", "gemini-3.8-flash")
  r = orchestrator.Run(s)
  r.b.clock = lambda: s.now
  r.b.start, r.b.total, r.b.deadline, r.b.cap = 0.0, 21600, 21600, 2.0
  seen = []

  async def fake_run(ctx, msgs, until, final=False, handover=False, **kw):
    role = msgs[0]["content"].split("Your role: ")[1].split(".")[0]
    seen.append((role, until, kw.get("checkpoint"), kw.get("spend_until")))
    s.now += 600
    if role == "ORIENT":
      r.b.spent = 0.6
    return "x", "handover" if role == "BUILDER" and len(seen) == 2 else "done"

  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  asyncio.run(r.solve())
  builds = [x for x in seen if x[0] == "BUILDER"]
  first_until, cp = builds[0][1], builds[0][2]
  left_at, spent_at, check = cp
  assert left_at == pytest.approx((21600 - 600 + first_until) / 2)
  # the build's money bound counts from orient's spend, not from zero
  assert builds[0][3] == pytest.approx(0.6 + orchestrator.BUILD_SPEND * 2.0)
  assert spent_at == pytest.approx((0.6 + builds[0][3]) / 2)
  assert asyncio.run(check()) == orchestrator.prompts.WRITE_NOW  # FakeSession lists nothing on disk
  monkeypatch.setattr(r, "built", lambda: asyncio.sleep(0, True))
  assert asyncio.run(check()) is None
  assert all(x[2] is None for x in builds[1:])  # not after a handover, nor in later steps


def test_orient_writes_the_deliverables_list_first():
  steps = orchestrator.prompts.ORIENT.split("\n1. ", 1)[1]
  first = steps.split("\n2. ", 1)[0]
  assert orchestrator.prompts.DELIVERABLES in first and "archive itself" in first
  assert "\n3. " in steps and "\n4. " not in steps  # renumbered, nothing dropped


def test_a_register_row_is_one_requirement_from_one_source_and_inputs_from_data_count():
  # pleh-20261207-212409: 'DAP-2 | 2, 3, 4, 5, 6 | protocol applied' stood for three requirements and matched none;
  # the spectral values of a JSON file and an RFI's as-built width were never rows of their own
  for prompt in (orchestrator.prompts.ORIENT, orchestrator.prompts.BUILD):
    assert "data file" in prompt and "as-built record" in prompt
  assert "One requirement per line" in orchestrator.prompts.ORIENT
  for prompt in (orchestrator.prompts.BUILD, orchestrator.prompts.VERIFY):
    assert "Unless the task defines the rows differently" in prompt and "bundles several" in prompt


def test_every_prompt_file_is_read_with_its_state_paths_filled_in():
  import pathlib
  import re
  from pleh.context import paths, prompts

  here = pathlib.Path(prompts.__file__).parent
  files = sorted(p.relative_to(here).as_posix() for p in here.glob("*/*.md"))
  src = pathlib.Path(prompts.__file__).read_text()
  assert files and all(f'"{f}"' in src for f in files)  # no prompt file is left unread
  fields = {"COMMON": {"workdir", "mcp"}, "ORIENT": {"workdir", "mcp"}, "BUILD": {"workdir", "mcp"},
            "VERIFY": {"workdir", "mcp"}, "REPORT": {"workdir", "mcp"}, "AUDIT_GAPS": {"gaps"}, "FIX": {"report"},
            "OPTIMIZE": {"report"}, "RESCUE": {"what"}, "CONTINUE": {"notes"}, "HARD_LIST": set(), "WRITE_NOW": set()}
  for name, want in fields.items():
    text = getattr(prompts, name)
    assert not re.search(r"\{[A-Z_]+\}", text) and set(re.findall(r"\{(\w+)\}", text)) == want, name
    text.format(**{f: "x" for f in want})  # no stray brace breaks str.format
  assert paths.HARD_FILE in prompts.HARD_LIST and prompts.ORIENT.startswith(prompts.COMMON + "\n\nYour role: ORIENT")


def test_no_fix_starts_that_the_final_check_could_not_audit():
  s = FakeSession()
  r = orchestrator.Run(s)
  r.b.clock = lambda: s.now
  r.b.start, r.b.total, r.b.deadline = 0.0, 10800, 10800
  s.now = 10800 - 1754  # pleh-20261208-145929: fix 7 began here and its final check was cut short
  assert not r.time_for(r.fix_until())
  s.now = 10800 - 3000
  assert r.time_for(r.fix_until()) and r.fix_until() >= r.report_until() + r.b.at(orchestrator.VERIFY_LEN)


def run_solo(monkeypatch, findings, total=7200, step_sec=600):
  """Version B (PLEH_MODE=solo) on a fake session: selfcheck prints `findings` in turn; (session, conversations)."""
  s = FakeSession(total)
  monkeypatch.setenv("PLEH_MODE", "solo")
  real, out = FakeSession.exec, iter(findings)

  async def exec_(self, command, timeout_sec=120):
    if "selfcheck.py ." in command:
      self.cmds.append(command)
      return {"exit_code": 0, "output": next(out, "nothing found")}
    return await real(self, command, timeout_sec)

  monkeypatch.setattr(FakeSession, "exec", exec_)
  r = orchestrator.Run(s)
  r.b.clock = lambda: s.now
  r.b.start, r.b.total = 0.0, s.deadline
  seen = []

  async def fake_run(ctx, msgs, until, final=False, **kw):
    seen.append(msgs)
    s.now += step_sec
    text = f"summary {len(seen)}"
    msgs.append({"role": "assistant", "content": text})
    if final:
      s.final_message = text
    return text, "done"

  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  asyncio.run(r.solve())
  return s, seen


def test_solo_checks_audits_in_a_new_conversation_then_fixes_while_a_problem_is_left(monkeypatch):
  s, seen = run_solo(monkeypatch, ["PROBLEM a.xlsx: error cells", "PROBLEM b.csv: empty", "PROBLEM model.ifc: 3 pairs of elements overlap"])
  assert len(seen) == 4 and seen[1] is seen[0] and seen[2] is not seen[0] and seen[3] is seen[2]
  first, audit = seen[0], seen[2]
  assert "How to work:" in first[0]["content"] and first[1]["content"] == "Do the task."
  assert first[2:4] == [{"role": "assistant", "content": "summary 1"}, first[3]] and first[3]["content"].startswith("Before this is handed in")
  assert "PROBLEM a.xlsx: error cells" in first[3]["content"]
  assert audit[0] == first[0] and "Do the task." not in [m["content"] for m in audit]  # the audit never saw the work
  asks = [m["content"] for m in audit if m["role"] == "user"]
  assert asks[0].startswith("Someone else did the task") and "PROBLEM b.csv: empty" in asks[0]
  assert "PROBLEM model.ifc: 3 pairs of elements overlap" in asks[1] and "still finds" in asks[1]
  assert s.final_message == "summary 4"
  assert all("cd /w && python3 /tmp/.selfcheck/selfcheck.py . " in c for c in s.cmds if "selfcheck.py ." in c)


def test_solo_skips_the_fix_when_selfcheck_finds_nothing_after_the_audit(monkeypatch):
  s, seen = run_solo(monkeypatch, ["NOTE a: judge", "NOTE a: judge", "nothing found"])
  assert len(seen) == 3 and s.final_message == "summary 3"


def test_solo_without_time_for_an_audit_goes_from_check_to_fix(monkeypatch):
  s, seen = run_solo(monkeypatch, ["NOTE a: judge", "PROBLEM a: empty file"], total=3000)
  assert len(seen) == 3 and all(m is seen[0] for m in seen) and s.final_message == "summary 3"


def test_solo_with_no_time_for_a_check_hands_in_the_solve(monkeypatch):
  s, seen = run_solo(monkeypatch, ["PROBLEM a: empty file"], total=1200, step_sec=600)
  assert len(seen) == 1 and s.final_message == "summary 1"
