import asyncio
import subprocess
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest  # noqa: E402

from pleh import agent, orchestrator, verdict  # noqa: E402
from pleh.budget import Budget, cost_usd, is_local_url  # noqa: E402
from pleh.live import LiveSession  # noqa: E402
from pleh.tools import clip, replace_once, slice_lines  # noqa: E402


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
  assert cost_usd("openai-compatible/llama3.2:3b", 1_000_000, 500_000, 0) == 0.0
  assert cost_usd("openai-compatible/gemma-4-26b", 1_000_000, 500_000, 0, local=True) == 0.0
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
      return f"report\nVERDICT: {next(seq, 'PASS')}", "done"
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


def test_flow_restores_snapshot_after_late_failure(monkeypatch):
  s, roles = run_flow(["PASS"] + ["FAIL"] * 20, monkeypatch)
  assert any("tar -xzf" in c for c in s.cmds)


def test_flow_never_snapshots_without_pass(monkeypatch):
  s, roles = run_flow(["FAIL"] * 20, monkeypatch)
  assert not any("tar -" in c for c in s.cmds)
  assert roles[-1] == "REPORTER"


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
  from pleh import tools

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
