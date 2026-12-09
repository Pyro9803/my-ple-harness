import asyncio
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))

import pytest  # noqa: E402
import trace_events as trace  # noqa: E402
from pleh.loop import events  # noqa: E402
from pleh.phases import orchestrator  # noqa: E402
from test_core import run_flow  # noqa: E402


def test_a_task_leaves_a_trace_of_its_phases_audits_and_snapshots_in_the_log(monkeypatch):
  s, roles = run_flow(["FAIL", "PASS"], monkeypatch)
  found = trace.events("\n".join(f"harness: {t}" for t in s.logs))  # as the evaluator stores the log
  names = [e["event"] for e in found]
  assert names[0] == "run_start" and names[-1] == "run_end"
  assert [e["seq"] for e in found] == list(range(1, len(found) + 1))
  phases = [e["phase"] for e in found if e["event"] == "phase_start"]
  assert phases[:5] == ["orient", "build", "verify 1", "fix 1", "verify 2"] and phases[-1] == "report"
  audits = [e for e in found if e["event"] == "audit"]
  assert [(a["phase"], a["verdict"]) for a in audits[:2]] == [("verify 1", "FAIL"), ("verify 2", "PASS")]
  assert audits[0]["t"] < audits[1]["t"] and audits[1]["rank"] == [False, 0, False]
  starts = [e for e in found if e["event"] == "audit_start"]
  assert len(starts) == len(audits) and "hard_ids" in starts[0] and "deliverables" in starts[0]
  assert [e["ok"] for e in found if e["event"] == "snapshot"][:2] == [True, True]
  assert any(e["event"] == "orient_end" and e["reason"] == "done" for e in found)


def test_a_symptom_and_a_model_call_are_events(monkeypatch):
  from types import SimpleNamespace
  from pleh.loop import agent
  from pleh.loop.budget import Budget
  from test_core import FakeSession
  from test_symptoms import reply

  replies = iter([reply("thinking it over", call="bash"), reply("I cannot access the documents.")])

  async def create(**req):
    return next(replies)

  async def run_tool(fn):
    return "ok"

  monkeypatch.setattr(agent, "client", lambda: SimpleNamespace(chat=SimpleNamespace(
      completions=SimpleNamespace(create=create))))
  s = FakeSession()
  ctx = agent.Ctx(s, Budget("gemini-3.8-flash", None, 0, local=False),
                  SimpleNamespace(functions=lambda: [], run=run_tool, shown=[]))
  ctx.event.phase = "build"
  asyncio.run(agent.run(ctx, [{"role": "user", "content": "build"}], 0))
  found = trace.events("\n".join(s.logs))
  calls = [e for e in found if e["event"] == "call"]
  assert [(c["tools"], c["text"], c["phase"]) for c in calls] == [
      (["bash"], "thinking it over", "build"), ([], "I cannot access the documents.", "build")]
  assert all(c["seconds"] >= 0 and c["finish"] == "stop" for c in calls)
  assert [e["code"] for e in found if e["event"] == "symptom"] == ["gave_up"]
  assert [e["reason"] for e in found if e["event"] == "step_end"] == ["done"]


def test_an_event_never_raises_and_never_breaks_its_json():
  class Session:
    logs = []

    async def log(self, text):
      self.logs.append(text)

  clock = SimpleClock()
  ev = events.Events(Session(), clock)
  asyncio.run(ev("big", text="x" * 50_000, other=object()))
  line = Session.logs[-1]
  assert len(line) < 20_000 and json.loads(line[len(events.PREFIX):])["cut"].endswith("text, other")

  class Broken:
    async def log(self, text):
      raise RuntimeError("socket closed")

  asyncio.run(events.Events(Broken(), clock)("phase_start"))  # nothing raised


class SimpleClock:
  start = 0.0

  def clock(self):
    return 12.34


def test_extract_writes_events_jsonl_per_trial_and_require_fails_on_a_trial_without_events(tmp_path):
  def trial(name, log):
    agent_dir = tmp_path / "pleh-1" / "attempt1" / "jobs" / "dev" / f"{name}__abc" / "agent"
    agent_dir.mkdir(parents=True)
    (agent_dir / "my-ple-harness.txt").write_text(log)
    return agent_dir

  good = trial("task-a", 'harness: phase orient\nharness: EVENT {"event":"phase_start","seq":1,"t":0,"phase":"orient"}\n'
               'harness: EVENT {"event":"cut short by the evalu\nexec {"command": "echo EVENT {}"}\n')
  assert trace.extract(str(tmp_path)) == [(str(good.parent), 1)]
  assert json.loads((good / "events.jsonl").read_text()) == {
      "run": "pleh-1", "task": "task-a", "event": "phase_start", "seq": 1, "t": 0, "phase": "orient"}
  trace.main(["--require", str(tmp_path / "pleh-1")])  # one run works as well as the runs folder
  trial("task-b", "harness: phase orient\n")
  with pytest.raises(SystemExit, match="task-b"):
    trace.main(["--require", str(tmp_path)])



def test_the_live_file_keeps_a_trace_event_whole(tmp_path):
  from pleh.loop.live import LiveSession
  from test_core import FakeSession

  live = LiveSession(FakeSession(), str(tmp_path / "live.jsonl"))
  event = events.PREFIX + json.dumps({"event": "audit_start", "hard_file": "R1 | drift | 0.55 in\n" * 300})
  asyncio.run(live.log(event))
  asyncio.run(live.log("x" * 5000))
  kept, cut = [json.loads(ln)["text"] for ln in (tmp_path / "live.jsonl").read_text().splitlines()]
  assert kept == event and trace.events(kept)[0]["event"] == "audit_start"  # at 2000 characters its JSON broke
  assert len(cut) < 2100


def test_a_refused_call_keeps_the_headers_that_say_why():
  from pleh.loop import agent

  class Refused(Exception):
    response = type("R", (), {"headers": {"Retry-After": "30", "X-RateLimit-Remaining-Requests": "0",
                                          "x-request-id": "req_1", "Content-Type": "application/json"}})

  assert agent.limit_headers(Refused()) == {
      "retry-after": "30", "x-ratelimit-remaining-requests": "0", "x-request-id": "req_1"}
  assert agent.limit_headers(RuntimeError("connection dropped")) == {}
