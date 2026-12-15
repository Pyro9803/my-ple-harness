"""solve() against a stand-in for agy that records its prompts: no model call."""
import asyncio, json, os, pathlib, stat, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
os.environ.setdefault("MODEL_NAME", "gemini-4-neon")
import serve

STUB = '''#!/usr/bin/env python3
import json, os, sys
a = sys.argv
with open(os.environ["CALLS"], "a") as f:
  f.write(json.dumps({"prompt": a[a.index("-p") + 1], "resumed": "--conversation" in a, "model": a[a.index("--model") + 1]}) + "\\n")
n = len(open(os.environ["CALLS"]).readlines())
bad = n == 1 and os.environ.get("FAIL_FIRST")
print(json.dumps({"event": "init", "conversation_id": "c1"}))
if bad:
  print(json.dumps({"event": "result", "result": {"status": "ERROR", "error": "unexpected EOF"}}))
else:
  print(json.dumps({"step_update": {"step_type": "agent_response", "state": "DONE", "step_index": n, "text_delta": f"answer {n}"}}))
  print(json.dumps({"event": "result", "result": {"status": "SUCCESS", "response": f"answer {n}"}}))
'''


class Session:
  mcp_servers, workdir, instruction, final_message, found = [], "/w", "the task", "", "FOUND"
  def __init__(self, left): self.left = left
  def time_left(self): return self.left
  async def log(self, *a): pass
  async def usage(self, *a): pass
  async def write_file(self, *a): pass
  async def exec(self, command, timeout_sec=120): return {"exit_code": 0, "output": self.found}


def run(tmp_path, monkeypatch, left, fail_first=False, found="FOUND"):
  stub, calls = tmp_path / "agy", tmp_path / "calls"
  stub.write_text(STUB); stub.chmod(stub.stat().st_mode | stat.S_IEXEC)
  monkeypatch.setattr(serve, "AGY", str(stub))
  monkeypatch.setenv("CALLS", str(calls)); monkeypatch.setenv("HOME", str(tmp_path))
  if fail_first: monkeypatch.setenv("FAIL_FIRST", "1")

  class Relay:
    url = "http://x"
    def __init__(self, s): pass
    async def __aenter__(self): return self
    async def __aexit__(self, *a): pass
    def env(self, e): return e
  async def run_process(argv, session, env, cwd, **kw):
    subprocess.run(argv, env=env, cwd=cwd, check=True)
  monkeypatch.setattr(serve.taskbridge, "Relay", Relay)
  monkeypatch.setattr(serve.taskbridge, "run_process", run_process)
  session = Session(left)
  session.found = found
  answer = asyncio.run(serve.solve(session))
  return answer, [json.loads(l) for l in calls.read_text().splitlines()]


CHECK = serve.stages.CHECK.format(findings="FOUND")
AUDIT = serve.stages.AUDIT.format(findings="FOUND")


def test_the_check_continues_the_solve_and_the_audit_starts_a_new_conversation(tmp_path, monkeypatch):
  answer, calls = run(tmp_path, monkeypatch, 7200)
  assert [c["prompt"] for c in calls] == ["the task", CHECK, AUDIT]
  assert [c["resumed"] for c in calls] == [False, True, False]
  assert answer == "answer 3"
  assert calls[0]["model"] == "gemini-4-neon-byom"


def test_no_further_stage_when_time_is_short(tmp_path, monkeypatch):
  answer, calls = run(tmp_path, monkeypatch, 600)
  assert len(calls) == 1 and answer == "answer 1"


def test_an_interrupted_run_is_resumed_before_the_next_stage(tmp_path, monkeypatch):
  _, calls = run(tmp_path, monkeypatch, 7200, fail_first=True)
  assert [c["prompt"] for c in calls] == ["the task", serve.RESUME, CHECK, AUDIT]


def test_without_time_for_an_audit_the_check_is_the_last_stage(tmp_path, monkeypatch):
  answer, calls = run(tmp_path, monkeypatch, 2000)
  assert [c["prompt"] for c in calls] == ["the task", CHECK] and answer == "answer 2"


def test_a_problem_left_after_the_audit_gets_one_fix_stage_in_the_audit_conversation(tmp_path, monkeypatch):
  answer, calls = run(tmp_path, monkeypatch, 7200, found="PROBLEM x")
  assert [c["prompt"] for c in calls] == ["the task", serve.stages.CHECK.format(findings="PROBLEM x"),
                                          serve.stages.AUDIT.format(findings="PROBLEM x"),
                                          serve.stages.FIX.format(findings="PROBLEM x")]
  assert [c["resumed"] for c in calls] == [False, True, False, True]
  assert answer == "answer 4"
