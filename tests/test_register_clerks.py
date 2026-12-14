"""The register clerks and the formula audit: beside the main line, and never able to sink it."""
import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pleh.context import prompts  # noqa: E402
from pleh.phases import orchestrator  # noqa: E402
from test_core import FakeSession  # noqa: E402


def flow(monkeypatch, files="9 bytes  /tmp/harness/register/1/rows.jsonl", formulas="a | b | SAME", helper=None,
         main=None):
  """Runs the whole flow on a fake model; returns (roles in start order, user message of each, run)."""
  s = FakeSession()
  execute = s.exec

  async def exec_(command, timeout_sec=120):
    if "find register" in command:
      return {"exit_code": 0, "output": files}
    return await execute(command, timeout_sec)

  s.exec = exec_
  r = orchestrator.Run(s)
  r.b.clock = lambda: s.now
  r.b.start, r.b.total = 0.0, s.deadline
  calls, done = [], []

  async def fake_run(ctx, msgs, until, final=False, **kw):
    role = msgs[0]["content"].split("Your role: ")[1].split(".")[0]
    calls.append((role, msgs[0]["content"], msgs[1]["content"]))
    if role == "REGISTER CLERK":
      await asyncio.sleep(0)
      done.append(role)
      return await helper() if helper else (f"{role} found 17.16", "done")
    if role == "FORMULA AUDITOR":
      return formulas, "done"
    if main:
      main(role)
    await asyncio.sleep(0.01)  # helpers run meanwhile
    s.now += 600
    if role == "INDEPENDENT VERIFIER":
      return "report\n## Reported values\nVERDICT: PASS", "done"
    if final:
      s.final_message = role
    return role, "done"

  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  return calls, done, r, asyncio.run(r.solve())


def test_the_first_build_is_reconciled_with_the_clerks_before_any_audit(monkeypatch):
  calls, done, r, _ = flow(monkeypatch)
  roles = [c[0] for c in calls]
  assert roles.count("REGISTER CLERK") == 2
  first_audit = roles.index("INDEPENDENT VERIFIER")
  builds = [c[2] for c in calls[:first_audit] if c[0] == "BUILDER"]
  assert "REGISTER CLERK found 17.16" in builds[-1] and "register/1/rows.jsonl" in builds[-1]
  assert "REGISTER CLERK found" not in builds[0]


def test_each_clerk_has_its_own_folder(monkeypatch):
  calls, *_ = flow(monkeypatch)
  for n, text in enumerate([c[1] for c in calls if c[0] == "REGISTER CLERK"], 1):
    assert f"{prompts.HOME}/register/{n}/" in text and "{folder}" not in text


def test_a_lost_helper_does_not_end_the_task(monkeypatch):
  async def crash():
    raise RuntimeError("provider gone")
  calls, _, r, final = flow(monkeypatch, files="", helper=crash)
  assert final == "REPORTER"
  assert not any("clerks listed the requirements" in c[2] for c in calls)


def test_a_differing_formula_is_fixed_even_when_the_audit_passes(monkeypatch):
  def after_first_audit(calls):
    roles = [c[0] for c in calls]
    return next(c[2] for c in calls[roles.index("INDEPENDENT VERIFIER"):] if c[0] == "BUILDER")

  calls, *_ = flow(monkeypatch, formulas="core.py:9 | power | DIFFERS | source line | a factor twice")
  text = after_first_audit(calls)
  assert "a factor twice" in text and "Fix every issue" in text
  calls, *_ = flow(monkeypatch)
  assert "Improve the result now" in after_first_audit(calls)


def test_helpers_are_stopped_when_the_main_line_crashes(monkeypatch):
  stopped = []

  async def endless():
    try:
      await asyncio.sleep(3600)
    except asyncio.CancelledError:
      stopped.append(1)
      raise

  def crash(role):
    if role == "BUILDER":
      raise RuntimeError("bug")

  try:
    flow(monkeypatch, helper=endless, main=crash)
  except RuntimeError as exc:
    assert str(exc) == "bug"
  assert len(stopped) == 2


def test_expressions_and_arguments_are_audited_apart(monkeypatch):
  calls, *_ = flow(monkeypatch)
  audits = [c for c in calls if c[0] == "FORMULA AUDITOR"]
  assert len(audits) == 2 and len({c[1] for c in audits}) == 2
  for _, system, ask in audits:
    assert "{focus}" not in system and "{folder}" not in system + ask and "background only" in ask
