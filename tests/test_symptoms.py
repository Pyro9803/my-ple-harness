import asyncio
import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pleh.loop import agent  # noqa: E402
from pleh.phases import orchestrator  # noqa: E402
from pleh.loop import symptoms  # noqa: E402
from pleh.loop.budget import Budget  # noqa: E402
from test_core import FakeSession  # noqa: E402


def reply(content=None, call=None):
  turn = {"role": "assistant", "content": content}
  if call:
    turn["tool_calls"] = [{"id": "1", "type": "function", "function": {"name": call, "arguments": "{}"}}]
  msg = SimpleNamespace(content=content, tool_calls=turn.get("tool_calls"),
                        model_dump=lambda exclude_none=True: dict(turn))
  return SimpleNamespace(usage=None, choices=[SimpleNamespace(message=msg, finish_reason="stop")])


def test_a_stuck_step_logs_its_symptoms(monkeypatch):
  replies = iter([reply(call="bash")] * 3 + [reply(call="read_file"),
                 reply("I cannot access the actual content of the documents.")])

  async def create(**req):
    return next(replies)

  async def run_tool(fn):
    return "��PK\x03" if fn["name"] == "read_file" else "exit code 1\nNo module named 'pandas'"

  monkeypatch.setattr(agent, "client", lambda: SimpleNamespace(chat=SimpleNamespace(
      completions=SimpleNamespace(create=create))))
  s = FakeSession()
  ctx = agent.Ctx(s, Budget("gemini-3.8-flash", None, 0, local=False),
                  SimpleNamespace(functions=lambda: [], run=run_tool, shown=[]))
  asyncio.run(agent.run(ctx, [{"role": "user", "content": "build"}], 0))
  codes = [t.split()[1] for t in s.logs if t.startswith("SYMPTOM")]
  assert codes == ["tool_error_loop", "unreadable_file", "gave_up"]
  assert ctx.symptom.summary() == "tool_error_loop, unreadable_file, gave_up"


def test_dev_mode_stops_when_nothing_gets_built(monkeypatch):
  s = FakeSession()  # its shell finds no deliverable on disk
  r = orchestrator.Run(s)
  r.b.clock = lambda: s.now
  r.b.start, r.b.total = 0.0, s.deadline
  roles = []

  async def fake_run(ctx, msgs, until, **kw):
    roles.append(msgs[0]["content"].split("Your role: ")[1].split(".")[0])
    s.now += 600
    return "ok", "done"

  monkeypatch.setattr(orchestrator, "Run", lambda session: r)
  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  monkeypatch.setattr(symptoms, "STOP", True)
  final = asyncio.run(orchestrator.solve(s))
  assert final.startswith("Stopped early") and roles == ["ORIENT", "BUILDER"]
  assert any(t.startswith("SYMPTOM nothing_built [build]") for t in s.logs)


def test_a_full_context_cuts_old_tool_results_instead_of_asking_to_continue(monkeypatch, tmp_path):
  cut = reply("The notes are")
  cut.choices[0].finish_reason, cut.usage = "length", SimpleNamespace(
      prompt_tokens=32_700, completion_tokens=40, prompt_tokens_details=None)
  replies = iter([cut, reply("notes written")])
  sent = []

  async def create(**req):
    sent.append(len(req["messages"]))
    return next(replies)

  monkeypatch.setattr(agent, "client", lambda: SimpleNamespace(chat=SimpleNamespace(
      completions=SimpleNamespace(create=create))))
  monkeypatch.setattr(agent, "USAGE_FILE", str(tmp_path / "usage.json"))
  s = FakeSession()

  async def usage(*a):
    pass

  s.usage = usage
  ctx = agent.Ctx(s, Budget("gemini-3.8-flash", None, 0, local=True), SimpleNamespace(functions=lambda: []))
  msgs = [{"role": "user", "content": "orient"}, {"role": "tool", "tool_call_id": "1", "content": "x" * 50_000}]
  assert asyncio.run(agent.run(ctx, msgs, 0)) == ("notes written", "done")
  assert len(msgs[1]["content"]) < 2_000 and sent == [2, 2]  # no "continue" message in between
  assert "context full: cut old tool results" in s.logs and s.logs[0].startswith("SYMPTOM context_full")


def test_orient_out_of_time_leaves_its_last_reply_as_the_notes(monkeypatch):
  class NoNotes(FakeSession):
    files = {}

    async def read_file(self, path):
      if path not in self.files:
        raise orchestrator.taskbridge.TaskError("no such file")
      return self.files[path].encode()

    async def write_file(self, path, content):
      self.files[path] = content

  s = NoNotes()
  r = orchestrator.Run(s)
  r.b.clock = lambda: s.now
  r.b.start, r.b.total = 0.0, s.deadline
  seen = []

  async def fake_run(ctx, msgs, until, **kw):
    seen.append(msgs[-1]["content"])
    s.now += 600
    # later turns reply in one line: 4 of 9 ablation patches let the HARD-list turn's reply replace orient's reading
    return ("## Requirements\nR1 drift <= 0.55 in, SDC-02 4.4, HARD" if len(seen) == 1 else "Wrote hard.txt."), "wrap_up"

  monkeypatch.setattr(orchestrator, "Run", lambda session: r)
  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  monkeypatch.setattr(symptoms, "STOP", True)
  asyncio.run(orchestrator.solve(s))
  assert "R1 drift <= 0.55 in" in s.files[orchestrator.prompts.NOTES]
  assert "Wrote hard.txt." not in s.files[orchestrator.prompts.NOTES]  # the notes keep orient's reading
  assert seen[1] == orchestrator.prompts.HARD_LIST  # no HARD file either: a turn to write it
  assert "R1 drift <= 0.55 in" in seen[2]  # the builder got it


def orient_then(monkeypatch, reason, hard_file):
  """Runs a task whose orient ends with `reason` and leaves `hard_file`: the (first message, last message, until)
  of every model conversation, the session and the run."""
  notes = "## Grading\n- E-01 HARD: every quantity exact\n## Requirements matrix\nHard constraints are in hard.txt."

  class Files(FakeSession):
    async def read_file(self, path):
      return {orchestrator.prompts.NOTES: notes, orchestrator.prompts.HARD_FILE: hard_file}.get(path, "").encode()

  s = Files()
  r = orchestrator.Run(s)
  r.b.clock = lambda: s.now
  r.b.start, r.b.total = 0.0, s.deadline
  seen = []

  async def fake_run(ctx, msgs, until, **kw):
    seen.append((msgs[0]["content"].split("Your role: ")[1].split(".")[0], msgs[-1]["content"], until))
    s.now += 600 if len(seen) == 1 else 60
    return "summary", reason if len(seen) == 1 else "done"

  monkeypatch.setattr(orchestrator, "Run", lambda session: r)
  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  monkeypatch.setattr(symptoms, "STOP", True)  # nothing gets built: the task stops after the first build
  asyncio.run(orchestrator.solve(s))
  return seen, s, r


def test_orient_cut_short_with_no_hard_list_gets_a_turn_to_write_it(monkeypatch):
  # pleh-20261208-072547: orient wrapped up at 1107 s with the HARD flags under ## Grading and no hard.txt; three
  # audits then ran with an empty HARD list
  seen, s, r = orient_then(monkeypatch, "wrap_up", "")
  assert [role for role, _, _ in seen] == ["ORIENT", "ORIENT", "BUILDER"]
  _, ask, until = seen[1]
  assert ask == orchestrator.prompts.HARD_LIST and orchestrator.prompts.HARD_FILE in ask
  # a short turn of its own, which may use tools: it ends well before the first build's bound
  left = s.deadline - 600
  assert until == left - r.b.at(orchestrator.HARD_LIST_LEN) > r.b.at(orchestrator.BUILD_UNTIL)
  assert any("no R<n> line" in t for t in s.logs)


def test_orient_with_a_hard_list_or_ended_on_its_own_gets_no_such_turn(monkeypatch):
  for reason, hard_file in (("wrap_up", "R1 | drift | 0.55 in\n"), ("done", "")):
    seen, _, _ = orient_then(monkeypatch, reason, hard_file)
    assert [role for role, _, _ in seen] == ["ORIENT", "BUILDER"]


def test_a_full_context_with_nothing_to_cut_hands_over_or_wraps_up(monkeypatch):
  err = agent.openai.APIStatusError.__new__(agent.openai.APIStatusError)  # skips the HTTP response it wants
  Exception.__init__(err, "Error code: 413 - prompt is too long: 1048577 tokens > 1048576 maximum")
  err.status_code = 413

  async def create(**req):
    raise err

  monkeypatch.setattr(agent, "client", lambda: SimpleNamespace(chat=SimpleNamespace(
      completions=SimpleNamespace(create=create))))
  monkeypatch.setattr(symptoms, "STOP", True)  # model_broken would raise Stop
  msgs = [{"role": "user", "content": "build"}, {"role": "tool", "tool_call_id": "1", "content": "short"}]
  for handover, want in ((True, "handover"), (False, "wrap_up")):
    s = FakeSession()
    ctx = agent.Ctx(s, Budget("gemini-3.8-flash", None, 0, local=True), SimpleNamespace(functions=lambda: []))
    assert asyncio.run(agent.run(ctx, list(msgs), 0, handover=handover)) == ("", want)
    assert ctx.symptom.summary() == "context_full"
  # a fresh conversation that is already full would hand over forever
  assert asyncio.run(agent.run(ctx, msgs[:1], 0, handover=True)) == ("", "wrap_up")


def test_notes_past_the_limit_log_notes_clipped():
  class LongNotes(FakeSession):
    async def read_file(self, path):
      return b"x" * (orchestrator.NOTES_CHARS // 2 + 1)  # notes and handover each

  s = LongNotes()
  r = orchestrator.Run(s)
  assert len(asyncio.run(r.notes())) < orchestrator.NOTES_CHARS + 200
  assert r.ctx.symptom.summary() == "notes_clipped"
  r = orchestrator.Run(FakeSession())
  asyncio.run(r.notes())
  assert r.ctx.symptom.summary() == "none"


def test_a_reply_cut_with_nothing_in_it_lowers_the_effort_and_says_it_was_lost(monkeypatch, tmp_path):
  lost = reply()
  lost.choices[0].finish_reason, lost.usage = "length", SimpleNamespace(
      prompt_tokens=9_000, completion_tokens=agent.MAX_OUTPUT_TOKENS, prompt_tokens_details=None)
  replies = iter([lost, reply("done")])
  sent = []

  async def create(**req):
    sent.append((req.get("reasoning_effort"), req["messages"][-1]["content"]))
    return next(replies)

  monkeypatch.setattr(agent, "client", lambda: SimpleNamespace(chat=SimpleNamespace(
      completions=SimpleNamespace(create=create))))
  monkeypatch.setattr(agent, "USAGE_FILE", str(tmp_path / "usage.json"))
  monkeypatch.setattr(agent, "EFFORT", "max")
  s = FakeSession()

  async def usage(*a):
    pass

  s.usage = usage
  ctx = agent.Ctx(s, Budget("gemini-3.8-flash", None, 0, local=True), SimpleNamespace(functions=lambda: []))
  assert asyncio.run(agent.run(ctx, [{"role": "user", "content": "build"}], 0)) == ("done", "done")
  assert [e for e, _ in sent] == ["max", "high"] and "lost" in sent[1][1]
  assert ctx.effort == "high" and ctx.symptom.summary() == "reply_cut"
