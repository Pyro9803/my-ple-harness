"""Regressions from the 2026-12-12 adversarial review (notes/interrogate-20261212.md, F1-F6)."""

import asyncio
import json
import os
import sys
import types

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import openai  # noqa: E402
import pytest  # noqa: E402

from pleh.loop import agent  # noqa: E402
from pleh.loop.budget import Budget  # noqa: E402
from pleh.phases import orchestrator  # noqa: E402
from pleh.phases import verdict  # noqa: E402
from pleh.tools.toolbox import Toolbox  # noqa: E402
from test_core import FakeSession  # noqa: E402


# --- fakes for agent.run ------------------------------------------------------

def reply_done(text="done"):
  msg = types.SimpleNamespace(content=text, tool_calls=None,
                              model_dump=lambda exclude_none=True: {"role": "assistant", "content": text})
  u = types.SimpleNamespace(prompt_tokens=10, completion_tokens=5,
                            prompt_tokens_details=types.SimpleNamespace(cached_tokens=0))
  return types.SimpleNamespace(usage=u, choices=[types.SimpleNamespace(message=msg, finish_reason="stop")])


def reply_cut(prompt_tokens=50_000, out=16_000):
  msg = types.SimpleNamespace(content="part ", tool_calls=None,
                              model_dump=lambda exclude_none=True: {"role": "assistant", "content": "part "})
  u = types.SimpleNamespace(prompt_tokens=prompt_tokens, completion_tokens=out,
                            prompt_tokens_details=types.SimpleNamespace(cached_tokens=0))
  return types.SimpleNamespace(usage=u, choices=[types.SimpleNamespace(message=msg, finish_reason="length")])


def reply_tool_call_without_arguments():
  dump = {"role": "assistant", "tool_calls": [{"id": "1", "type": "function",
                                               "function": {"name": "bash"}}]}  # arguments: null, dropped by the dump
  msg = types.SimpleNamespace(content=None, tool_calls=[object()],
                              model_dump=lambda exclude_none=True: dict(dump))
  u = types.SimpleNamespace(prompt_tokens=10, completion_tokens=5,
                            prompt_tokens_details=types.SimpleNamespace(cached_tokens=0))
  return types.SimpleNamespace(usage=u, choices=[types.SimpleNamespace(message=msg, finish_reason="tool_calls")])


class ApiErr(openai.APIError):
  def __init__(self, message, status):
    Exception.__init__(self, message)
    self.message, self.status_code, self.request, self.body = message, status, None, None

  def __str__(self):
    return self.message


class FakeToolbox:
  def __init__(self):
    self.shown, self.images, self.ran = [], True, []

  def functions(self):
    return []

  async def run(self, call):
    self.ran.append(call)
    return "ok"


class AgentSession(FakeSession):
  async def usage(self, *a):
    pass


def ctx_with(monkeypatch, replies):
  """An agent.Ctx whose client pops `replies` (a reply, or an exception to raise) and records requests."""
  s, tb, reqs = AgentSession(), FakeToolbox(), []
  ctx = agent.Ctx(s, Budget("deepseek-v4.1-flash", None, 0), tb)

  async def create(**req):
    reqs.append(req)
    r = replies.pop(0)
    if isinstance(r, Exception):
      raise r
    return r

  monkeypatch.setattr(agent, "_client", types.SimpleNamespace(
      chat=types.SimpleNamespace(completions=types.SimpleNamespace(create=create))))
  monkeypatch.setattr(agent, "RETRY_WAITS", (0, 0, 0))
  return ctx, s, tb, reqs


def msgs():
  return [{"role": "system", "content": "s"}, {"role": "user", "content": "u"}]


# --- F2: malformed model output must not crash the run ------------------------

def test_wrong_typed_tool_arguments_come_back_as_an_error():
  class S:
    async def read_file(self, path):
      return b"abc"

  tb = Toolbox(S())
  out = asyncio.run(tb.run({"name": "edit_file",
                            "arguments": json.dumps({"path": "/f", "old_text": "a", "new_text": 0.6})}))
  assert out.startswith("error: TypeError")


def test_a_reply_with_no_choices_is_retried(monkeypatch):
  empty = types.SimpleNamespace(usage=None, choices=[])
  ctx, s, tb, reqs = ctx_with(monkeypatch, [empty, reply_done()])
  text, reason = asyncio.run(agent.run(ctx, msgs(), until=0.0))
  assert (text, reason) == ("done", "done") and len(reqs) == 2


def test_a_tool_call_with_null_arguments_runs_with_empty_ones(monkeypatch):
  ctx, s, tb, reqs = ctx_with(monkeypatch, [reply_tool_call_without_arguments(), reply_done()])
  text, reason = asyncio.run(agent.run(ctx, msgs(), until=0.0))
  assert (text, reason) == ("done", "done")
  assert tb.ran and tb.ran[0]["arguments"] == "{}"


def test_a_crash_restores_the_best_snapshot(monkeypatch):
  restored = []

  class Boom(orchestrator.Run):
    async def solve(self):
      self.unrestored = True  # as keep_if_best leaves it after a snapshot
      raise RuntimeError("boom")

    async def restore(self):
      restored.append(True)

  monkeypatch.setattr(orchestrator, "Run", Boom)
  with pytest.raises(RuntimeError):
    asyncio.run(orchestrator.solve(FakeSession()))
  assert restored == [True]


# --- F1: a cut at the provider's output cap is a reply_cut, not context_full --

def test_a_repeated_cut_at_the_providers_cap_reads_as_reply_cut(monkeypatch):
  ctx, s, tb, reqs = ctx_with(monkeypatch, [reply_cut(), reply_cut(), reply_done()])
  text, reason = asyncio.run(agent.run(ctx, msgs(), until=0.0))
  assert reason == "done" and text.endswith("done")
  symptoms = [li for li in s.logs if li.startswith("SYMPTOM")]
  assert any("context_full" in li for li in symptoms[:1])  # the first cut is ambiguous: one shorten attempt
  assert any("reply_cut" in li for li in symptoms[1:])  # the repeat at the same size is the provider's cap
  assert "part part done" in text or text == "part part done"  # the partial text is kept, not thrown away


# --- F4: a 400 naming a parameter retries without it ---------------------------

def test_a_400_naming_reasoning_effort_drops_it_and_goes_on(monkeypatch):
  ctx, s, tb, reqs = ctx_with(monkeypatch, [ApiErr("invalid parameter: reasoning_effort", 400), reply_done()])
  text, reason = asyncio.run(agent.run(ctx, msgs(), until=0.0))
  assert (text, reason) == ("done", "done")
  assert "reasoning_effort" in reqs[0] and "reasoning_effort" not in reqs[1]
  assert ctx.effort == "none"


def test_a_400_naming_max_tokens_halves_it_and_goes_on(monkeypatch):
  ctx, s, tb, reqs = ctx_with(monkeypatch, [ApiErr("max_completion_tokens too large", 400), reply_done()])
  text, reason = asyncio.run(agent.run(ctx, msgs(), until=0.0))
  assert (text, reason) == ("done", "done")
  assert reqs[1]["max_completion_tokens"] == reqs[0]["max_completion_tokens"] // 2


# --- F3 + F5: false PASS directions in the verdict parser ---------------------

def test_fewer_members_passing_than_checked_is_broken_whatever_the_verb():
  for value in ("15 of 17 piers hold", "15 of 17 piers pass", "15 of 17 piers OK",
                "15 of 17 piers within limit", "15 of 17 piers satisfy it", "holds for 15 of 17 piers"):
    _, broken, _ = verdict.hard_issues(f"## HARD checks\nR1 | pier capacity | {value} | 1.0 | met | yes | -\n", "", "R1")
    assert broken, value


def test_a_later_final_verdict_fail_wins_and_not_pass_is_fail():
  assert verdict.parse("VERDICT: PASS\n...more audit...\nFinal verdict: FAIL") == "FAIL"
  assert verdict.parse("VERDICT: NOT PASS") == "FAIL"
  assert verdict.parse("Updated verdict: FAIL") == "FAIL"
  assert verdict.parse("Final VERDICT: PASS") == "PASS"


def test_unclear_utilization_cells_do_not_pass():
  def issues(use):
    gaps, broken, _ = verdict.hard_issues(f"## HARD checks\nR1 | drift | 3.96 in | 4.0 in | {use} | yes | -\n", "", "R1")
    return gaps, broken

  assert issues("")[0]  # an empty cell is a gap, not met
  assert not issues("met (0.99)")[1]  # near the limit is met
  assert issues("met (1.30)")[1]
  assert not issues("met (25 of 25)")[1]  # a count is not a utilization
  assert verdict._use("0.98/1.0") == pytest.approx(0.98)  # not 0.0 from regex backtracking
  assert verdict._use("465/474") == "?"  # whole counts stay a member count


def test_registered_cells_outside_yes_and_na_are_broken():
  def broken(cell):
    _, b, _ = verdict.hard_issues(f"## HARD checks\nR1 | drift | 0.5 | 0.55 | 0.9 | {cell} | -\n", "", "R1")
    return any("register" in x for x in b)

  assert broken("missing") and broken("absent") and broken("false") and broken("")
  assert not broken("yes") and not broken("n/a") and not broken("none")
  assert not broken("not required") and not broken("not applicable") and not broken("no register required")


# --- F6: true PASS killed by strict parsing ------------------------------------

def test_header_vocabulary_is_not_a_judged_difference():
  for header in ("Diff %", "Δ %", "% diff", "Delta %", "Diff (%)", "% Difference"):
    gaps, broken = verdict.reported_issues(
        f"## Reported values\nQuantity | Location | Reported | Own | {header} | Tolerance\n"
        "flow | r.csv | 12 | 12 | 0% | 5%\n")
    assert (gaps, broken) == ([], []), header


def test_numbered_and_bold_headings_and_zero_padded_ids_parse():
  row = "R01 | drift | 0.5 in | 0.55 in | 0.91 | yes | -\n"
  for heading in ("## HARD checks", "## 3. HARD checks", "## **HARD checks**", "**HARD checks**"):
    gaps, broken, _ = verdict.hard_issues(f"{heading}\n{row}", "", "R1 | drift | 0.55 in")
    assert not any("no line" in g for g in gaps), heading
    assert broken == []
  gaps, _, _ = verdict.hard_issues("## HARD checks\n" + row, "", "R01 | drift | 0.55 in")
  assert not any("no line" in g for g in gaps)


def test_a_reply_with_no_choices_is_paid_for_and_its_wait_ends_before_the_deadline(monkeypatch):
  empty = reply_done()
  empty.choices = []
  ctx, s, tb, reqs = ctx_with(monkeypatch, [empty, reply_done()])
  monkeypatch.setattr(agent, "RETRY_WAITS", (300,))
  monkeypatch.setattr(ctx.budget, "left", lambda: agent.SAFETY_SEC + 10)
  waits = []

  async def sleep(sec):
    waits.append(sec)

  monkeypatch.setattr(agent.asyncio, "sleep", sleep)
  asyncio.run(agent.run(ctx, msgs(), until=0.0))
  assert waits == [10] and ctx.budget.calls == 2


def test_a_refused_output_limit_is_halved_and_a_full_context_is_not(monkeypatch):
  refused = ApiErr("max_completion_tokens exceeds maximum of 16384 tokens", 400)
  ctx, s, tb, reqs = ctx_with(monkeypatch, [refused, reply_done()])
  assert asyncio.run(agent.run(ctx, msgs(), until=0.0)) == ("done", "done")
  assert reqs[1]["max_completion_tokens"] == reqs[0]["max_completion_tokens"] // 2
  full = ApiErr("input length and max_tokens exceed context limit: 188240 + 21333 > 200000 tokens", 400)
  ctx, s, tb, reqs = ctx_with(monkeypatch, [full])
  assert asyncio.run(agent.run(ctx, msgs(), until=0.0))[1] == "wrap_up" and len(reqs) == 1
