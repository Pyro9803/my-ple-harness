import asyncio
import os
import subprocess
import sys
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pleh.loop import agent  # noqa: E402
from pleh.phases import orchestrator  # noqa: E402
from pleh.phases import verdict  # noqa: E402
from pleh.loop.budget import Budget  # noqa: E402
from test_core import FakeSession  # noqa: E402

NOTES = """## Requirements
| R1 | relative diaphragm deflection <= 0.55 in | OBD 4.4 | HARD |
| R2 | deck types <= 4 | Criteria 6.1 | soft |
| R3 | chord stress <= 0.6 Fy | AISC | HARD |
## Excluded
| R9 | snow drift | not in scope | HARD |
"""


def test_hard_lines_are_read_only_under_their_heading():
  report = """## Issues
R5 | a register row the verifier quoted | x | y | 9.0 | no | -
## HARD checks
| R1 | relative deflection | 0.594 in | 0.55 in | 1.08 | yes | /tmp/harness/verify/drift.py |
R3 | chord stress | 20 ksi | 21.6 ksi | 93% | no | -
VERDICT: PASS"""
  gaps, broken, scripts = verdict.hard_issues(report, NOTES)
  assert verdict.hard_ids(NOTES) == {"1", "3"}  # not R2 (soft), not R9 (excluded)
  assert broken == ["R1 relative deflection: 0.594 in against the limit 0.55 in (utilization 1.08)",
                    "R3 chord stress: missing from the register"]
  assert gaps == ["R3: no script of your own for a computed value"]
  assert scripts == ["/tmp/harness/verify/drift.py"]


def test_only_no_or_not_means_missing_from_the_register():
  def missing(cell):
    _, broken, _ = verdict.hard_issues(f"## HARD checks\nR1 | d | 0.5 | 0.55 | 0.91 | {cell} | /tmp/harness/verify/a.py\n", "")
    return broken == ["R1 d: missing from the register"]

  assert missing("no") and missing("not registered") and missing("no (row absent)") and missing("No")
  assert not missing("none") and not missing("n/a") and not missing("yes")


def test_requirements_heading_at_any_level_and_numbered():
  assert verdict.hard_ids(NOTES.replace("## Requirements", "### Requirements")
                          .replace("## Excluded", "### Excluded")) == {"1", "3"}
  numbered = ("## 3. Requirements\n### 3.1 Loads\n| R1 | drift | HARD |\n### 3.2 Strength\n| R4 | stress | HARD |\n"
              "## 4. Method\n| R7 | not a requirement | HARD |\n")
  assert verdict.hard_ids(numbered) == {"1", "4"}
  assert verdict.hard_ids("## Requirements notes\n# Top\n| R2 | x | HARD |\n") == set()


def test_a_hard_requirement_without_a_line_is_a_gap():
  gaps, broken, _ = verdict.hard_issues("## HARD checks\nR1 | d | 0.5 | 0.55 | 0.91 | n/a | met by /x\n", NOTES)
  assert gaps == ["R3: no line in ## HARD checks", "R1: no script of your own for a computed value"]
  assert broken == []


def test_the_hard_file_wins_over_the_notes():
  assert verdict.hard_ids(NOTES, "R2 | deck types | <= 4\nR7 | uplift | <= 30 psf\n") == {"2", "7"}
  assert verdict.hard_ids(NOTES, "(empty)\n") == {"1", "3"}  # no R<n> line: the notes decide


def test_a_hard_label_flags_the_r_items_under_it():
  notes = ("## Requirements\nPreferences:\n- R1 one deck type\n**Hard/feasibility-critical ones:**\n"
           "- R2 drift <= h/400\n- R3 stress <= 0.9 Fy\n### Other\n- R4 finish\n"
           "### Hard limits\n#### Strength\n- R5 shear\n### Loads\n- R6 snow\n## Method\n- R8 x\n")
  assert verdict.hard_ids(notes) == {"2", "3", "5"}


def test_hard_on_a_continuation_line_flags_the_r_item_above():
  notes = ("## Requirements\n1. R1 flush velocity >= 1.5 m/s\n   - source: spec 4.2\n   - Hard (feasibility)\n"
           "2. R2 flush duration\n   - preference\n3. R3 pipe pressure\n   - HARD\n")
  assert verdict.hard_ids(notes) == {"1", "3"}


def test_hard_only_in_status_or_negated_gives_no_id():
  assert verdict.hard_ids("## Requirements\n- R1 drift\n## Status\nHARD R31 added; R1 HARD check passed\n") == set()
  assert verdict.hard_ids("## Requirements\n- R1 colour (non-hard)\n- R2 noise, not hard\n- R3 cost: soft\n"
                          "- R4 hardness of the coating\n") == set()


def test_a_file_listed_id_without_a_line_is_a_gap():
  gaps, _, _ = verdict.hard_issues("## HARD checks\nR1 | d | 0.5 | 0.55 | 0.91 | n/a | /tmp/harness/verify/a.py\n",
                                   NOTES, "R1 | drift | 0.55 in\nR12 | uplift | 30 psf\n")
  assert gaps == ["R12: no line in ## HARD checks"]


def test_the_verifier_is_told_the_hard_list(tmp_path, monkeypatch):
  own = f"{tmp_path}/verify/own.py"
  passing = f"## HARD checks\nR1 | d | 0.5 | 0.55 | 0.91 | yes | {own}\n## Reported values\nVERDICT: PASS"
  r, asks = run_with_bash(tmp_path, monkeypatch, [passing] * 2, hard="R1 | drift | 0.55 in\nR12 | uplift | 30 psf\n")
  last, report = asyncio.run(r.verify(0))
  assert "## HARD requirements the audit must cover\nR1 | drift | 0.55 in\nR12 | uplift | 30 psf" in asks[0]
  assert last == "FAIL" and "R12: no line in ## HARD checks" in asks[1] and "R3" not in asks[1]

  r, asks = run_with_bash(tmp_path, monkeypatch, [passing] * 2)  # no file: the notes fallback ids
  asyncio.run(r.verify(0))
  assert "## HARD requirements the audit must cover\nR1\nR3\n\n## Template check" in asks[0]


def run_with_bash(tmp_path, monkeypatch, replies, hard=""):
  monkeypatch.setattr(orchestrator.prompts, "HOME", str(tmp_path))
  monkeypatch.setattr(orchestrator.prompts, "DELIVERABLES", str(tmp_path / "deliverables.txt"))
  (tmp_path / "deliverables.txt").write_text(f"{tmp_path}/out.csv\n")
  (tmp_path / "out.csv").write_text("x")
  s = FakeSession()
  r = orchestrator.Run(s)
  r.b.clock = lambda: s.now
  r.b.start, r.b.total, r.b.deadline = 0.0, 21600, 21600
  asks = []

  async def sh(command, timeout=120):
    p = subprocess.run(["bash", "-c", command], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr

  async def notes():
    return NOTES

  async def fake_run(ctx, msgs, until, **kw):
    asks.append(msgs[-1]["content"])
    (tmp_path / "verify").mkdir(exist_ok=True)
    (tmp_path / "verify" / "own.py").write_text("print(0.594)")
    return replies[len(asks) - 1], "done"

  async def read(path):
    return hard if path == orchestrator.prompts.HARD_FILE else ""

  monkeypatch.setattr(r, "sh", sh)
  monkeypatch.setattr(r, "notes", notes)
  monkeypatch.setattr(r, "read", read)
  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  return r, asks


def test_a_pass_with_a_broken_limit_fails_after_the_audit_is_completed(tmp_path, monkeypatch):
  own = f"{tmp_path}/verify/own.py"
  replies = [f"## HARD checks\nR1 | deflection | 0.549 in | 0.55 in | 0.998 | yes | {own}\nVERDICT: PASS",
             f"## HARD checks\nR1 | deflection | 0.594 in | 0.55 in | 1.08 | yes | {own}\n"
             f"R3 | chord stress | 20 ksi | 21.6 ksi | 0.93 | yes | {own}\nVERDICT: PASS"]
  r, asks = run_with_bash(tmp_path, monkeypatch, replies)
  last, report = asyncio.run(r.verify(0))
  assert len(asks) == 2 and "R3: no line in ## HARD checks" in asks[1]  # the verifier was asked to finish
  assert last == "FAIL" and "HARD: R1 deflection: 0.594 in against the limit 0.55 in" in report


def test_a_complete_audit_keeps_its_verdict(tmp_path, monkeypatch):
  own = f"{tmp_path}/verify/own.py"
  replies = [f"## HARD checks\nR1 | deflection | 0.50 in | 0.55 in | 0.91 | yes | {own}\n"
             f"R3 | chord stress | 20 ksi | 21.6 ksi | 0.93 | yes | {own}\n## Reported values\nVERDICT: PASS"]
  r, asks = run_with_bash(tmp_path, monkeypatch, replies)
  assert asyncio.run(r.verify(0)) == ("PASS", replies[0]) and len(asks) == 1


def test_a_verifier_that_edits_a_deliverable_or_build_file_is_logged(tmp_path, monkeypatch):
  own = f"{tmp_path}/verify/own.py"
  passing = (f"## HARD checks\nR1 | d | 0.5 | 0.55 | 0.91 | yes | {own}\nR3 | s | 20 | 21.6 | 0.93 | yes | {own}\n"
             "## Reported values\nVERDICT: PASS")
  r, asks = run_with_bash(tmp_path, monkeypatch, [passing])
  (tmp_path / "build").mkdir()
  (tmp_path / "build" / "make.py").write_text("print(1)")

  async def reading_run(ctx, msgs, until, **kw):  # only reads, and leaves a cache file the import made
    (tmp_path / "verify").mkdir(exist_ok=True)
    (tmp_path / "verify" / "own.py").write_text("print(0.5)")
    (tmp_path / "build" / "__pycache__").mkdir(exist_ok=True)
    (tmp_path / "build" / "__pycache__" / "make.pyc").write_text("x")
    return passing, "done"

  monkeypatch.setattr(orchestrator.agent, "run", reading_run)
  assert asyncio.run(r.verify(0)) == ("PASS", passing)
  assert not any("verifier_edited" in t for t in r.s.logs)

  async def editing_run(ctx, msgs, until, **kw):
    (tmp_path / "verify").mkdir(exist_ok=True)  # verify() wipes it before each audit
    (tmp_path / "verify" / "own.py").write_text("print(0.5)")
    (tmp_path / "out.csv").write_text("hand-fixed")
    (tmp_path / "build" / "make.py").write_text("print(2)")
    return passing, "done"

  monkeypatch.setattr(orchestrator.agent, "run", editing_run)
  assert asyncio.run(r.verify(0)) == ("PASS", passing)  # logged, not failed
  edited = [t for t in r.s.logs if t.startswith("SYMPTOM verifier_edited")]
  assert len(edited) == 1 and f"{tmp_path}/build/make.py" in edited[0] and f"{tmp_path}/out.csv" in edited[0]


def test_a_script_from_the_builder_is_not_the_verifiers_own(tmp_path, monkeypatch):
  own = f"{tmp_path}/verify/own.py"
  replies = [f"## HARD checks\nR1 | d | 0.5 | 0.55 | 0.91 | yes | {own}\nR3 | s | 20 | 21.6 | 0.93 | yes | {own}\n"
             "## Reported values\nVERDICT: PASS"] * 2
  r, asks = run_with_bash(tmp_path, monkeypatch, replies)
  (tmp_path / "verify").mkdir()

  async def fake_run(ctx, msgs, until, **kw):
    asks.append(msgs[-1]["content"])
    (tmp_path / "verify" / "own.py").write_text(f"import sys; sys.path.insert(0, '{tmp_path}/build')")
    return replies[0], "done"

  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  last, report = asyncio.run(r.verify(0))
  assert last == "FAIL" and "uses the builder's files" in report


def test_a_step_wraps_up_once_it_has_spent_its_share(monkeypatch):
  reqs = []

  async def create(**req):
    reqs.append(req)
    msg = SimpleNamespace(content="summary", tool_calls=None,
                          model_dump=lambda exclude_none=True: {"role": "assistant", "content": "summary"})
    return SimpleNamespace(usage=None, choices=[SimpleNamespace(message=msg, finish_reason="stop")])

  monkeypatch.setattr(agent, "client", lambda: SimpleNamespace(chat=SimpleNamespace(
      completions=SimpleNamespace(create=create))))
  b = Budget("gemini-3.8-flash", None, 2.0, local=False)
  b.spent = 0.8  # under the soft cap ($1.70), over this step's $0.70
  ctx = agent.Ctx(FakeSession(), b, SimpleNamespace(functions=lambda: []))
  msgs = [{"role": "user", "content": "build"}]
  assert asyncio.run(agent.run(ctx, msgs, 0, spend_until=0.7)) == ("summary", "wrap_up")
  assert reqs[0]["tool_choice"] == "none" and msgs[1] == agent.WRAP_UP


def test_every_id_on_a_line_under_a_hard_label_counts():
  notes = ("## Requirements\nHard/feasibility-critical ones:\n- R1, R2, R3: chord and collector forces\n"
           "### Hard limits\n- R4 and R5 drift; see R6 for loads\nSoft ones:\n- R7, R8 detailing\n")
  assert verdict.hard_ids(notes) == {"1", "2", "3", "4", "5", "6"}


def test_the_verifier_never_sees_the_notes(tmp_path, monkeypatch):
  notes = tmp_path / "notes.md"
  notes.write_text("## Method\npeak day = annual / 365")
  monkeypatch.setattr(orchestrator.prompts, "NOTES", str(notes))
  own = f"{tmp_path}/verify/own.py"
  seen = []
  r, asks = run_with_bash(tmp_path, monkeypatch, [f"## HARD checks\nR1 | d | 0.5 | 0.55 | 0.91 | yes | {own}\n## Reported values\nVERDICT: PASS"],
                          hard="R1 | drift | 0.55 in\n")
  real = orchestrator.agent.run

  async def run(ctx, msgs, until, **kw):
    seen.append(notes.exists())
    return await real(ctx, msgs, until, **kw)

  monkeypatch.setattr(orchestrator.agent, "run", run)
  assert asyncio.run(r.verify(0))[0] == "PASS"
  assert seen == [False] and "peak day" not in asks[0] and "## Notes" not in asks[0]
  assert notes.read_text() == "## Method\npeak day = annual / 365"  # back for the builders


def test_a_reported_value_off_its_recomputed_one_is_broken():
  report = """## Issues
collector | Diaphragm!F2 | 99 kip | 1 kip | 9800 | 5
## Reported values
| quantity | where | reported | own | difference | tolerance |
|---|---|---|---|---|---|
collector force S05 | deck_design.xlsx Diaphragm!F2 | 11.3 kip | 15.9 kip | 28.9 % | 7.5 %
max shear S05 | deck_design.xlsx Diaphragm!C2 | 303 plf | 307.6 plf | 1.5 | 7.5
uplift Z2 | deck_design.xlsx Zones!H3 | 74.2 psf | 68.46 psf | 8.4% | none stated
class | DesignBasis!B17 | rigid | semi-rigid | differs | n/a
gage | Zones!C2 | 18 | 18 | match | n/a
VERDICT: PASS"""
  gaps, broken = verdict.reported_issues(report)
  assert gaps == []
  assert broken == [
      "collector force S05 in deck_design.xlsx Diaphragm!F2: reported 11.3 kip, recomputed 15.9 kip"
      " (difference 28.9 %, tolerance 7.5 %)",
      "uplift Z2 in deck_design.xlsx Zones!H3: reported 74.2 psf, recomputed 68.46 psf"
      " (difference 8.4%, tolerance none stated)",
      "class in DesignBasis!B17: reported rigid, recomputed semi-rigid (difference differs, tolerance n/a)"]


def test_a_report_without_the_reported_values_section_is_a_gap():
  assert verdict.reported_issues("## HARD checks\nVERDICT: PASS") == (["no ## Reported values section"], [])
  assert verdict.reported_issues("## Reported values\n(the deliverables report no number)\nVERDICT: PASS") == ([], [])


def test_a_pass_with_a_reported_value_off_fails(tmp_path, monkeypatch):
  own = f"{tmp_path}/verify/own.py"
  hard = (f"## HARD checks\nR1 | d | 0.5 | 0.55 | 0.91 | yes | {own}\nR3 | s | 20 | 21.6 | 0.93 | yes | {own}\n")
  reply = hard + "## Reported values\ncollector | Diaphragm!F2 | 11.3 kip | 15.9 kip | 28.9 | 7.5\nVERDICT: PASS"
  r, asks = run_with_bash(tmp_path, monkeypatch, [reply])
  last, report = asyncio.run(r.verify(0))
  assert last == "FAIL" and len(asks) == 1  # a real difference is no audit gap: no follow-up
  assert "HARD: reported value off: collector in Diaphragm!F2: reported 11.3 kip, recomputed 15.9 kip" in report
  assert r.rank == (False, 1, True)


def test_reported_differences_in_other_spellings_are_read():
  def off(diff, tolerance="5"):
    line = f"q | f.csv | 2 | 1 | {diff} | {tolerance}".rstrip()
    return bool(verdict.reported_issues(f"## Reported values\n{line}\n")[1])

  assert off("1e2%") and off("1,200 %") and off("undefined") and off("inf") and off("8", "")
  assert not off("1e-2%") and not off("4", "") and not off("match")


def test_reported_values_under_a_subheading_and_repeated_lines_are_all_judged():
  off = "collector | Diaphragm!F | 11.3 | 15.9 | 28.9 | 7.5\n"
  fine = "collector | Diaphragm!F | 22.8 | 23.0 | 0.9 | 7.5\n"
  assert len(verdict.reported_issues(f"## Reported values\n### Scenario S05\n{off}### Scenario S06\n{fine}")[1]) == 1
  assert len(verdict.reported_issues(f"## Reported values\n{off}{fine}")[1]) == 1
  assert verdict.reported_issues(f"## Reported values\n{fine}## Issues\n{off}") == ([], [])
  assert len(verdict.reported_issues(f"## Reported values\n### Reported values S05\n{off}### Reported values S06\n{fine}")[1]) == 1
  nested = f"## Reported values\n### S05\n#### Forces\n{off}### S06\n#### Forces\n{off.replace('28.9', '0.9')}"
  assert len(verdict.reported_issues(nested)[1]) == 1
  # a follow-up reply that restates the same reported value replaces the line; a partial one keeps the earlier lines
  again = off.replace("28.9", "2.9").replace("15.9", "11.6")
  assert verdict.reported_issues(f"## Reported values\n{off}\n(After)\n## Reported values\n{again}") == ([], [])
  assert len(verdict.reported_issues(f"## Reported values\n{off}\n(After)\n## Reported values\n{fine}")[1]) == 1


def test_a_reported_value_the_verifier_did_not_compute_is_a_gap():
  gaps, broken = verdict.reported_issues("## Reported values\nuplift | Zones!H3 | 74.2 psf | - | not computed | 5\n")
  assert broken == [] and gaps == ["uplift in Zones!H3: the difference from your own value must start with a number"
                                   " in %, or with match or differs, not 'not computed'"]
  for cell in ("could not be computed", "unable to verify", "no value available", "wasn't recomputed", "-", "n/a",
               "couldn't extract enough data to compute", "?", "unable to compare within tolerance",
               "not computed (5 expected)"):
    gaps, broken = verdict.reported_issues(f"## Reported values\nq | f | 1 | - | {cell} | 5\n")
    assert gaps and not broken, cell


def test_reported_differences_are_judged_by_number_then_by_word():
  def judged(diff, quantity="q"):
    gaps, broken = verdict.reported_issues(f"## Reported values\n| {quantity} | f | 1 | 2 | {diff} | 5 |\n")
    return "gap" if gaps else "off" if broken else "fine"

  for cell in ("**match**", "exact match", "match (0.0 %)", "identical", "0% (no difference compared with recomputation)",
               "-1.5 %", "< 0.1"):
    assert judged(cell) == "fine", cell
  for cell in ("28.9% - not within the stated tolerance when independently recomputed", "does not match",
               "not within tolerance", "not equal", "differs", "**mismatch**", "differs (own value is 0)",
               "outside tolerance", "exceeds tolerance", "~28.9 %", "+8.4%"):
    assert judged(cell) == "off", cell
  assert judged("28.9", "Quantity") == "off"  # a real line whose quantity is named Quantity
  assert verdict.reported_issues("## Reported values\n| **Quantity** | **Where** | **Reported** | **Own** |"
                                 " **Difference %** | **Tolerance %** |\n|---|---|---|---|---|---|\n") == ([], [])


def test_a_utilization_near_the_limit_is_met_and_one_over_it_is_broken():
  def row(use):
    return f"## HARD checks\nR1 | zone shear | 842 plf | 852 plf | {use} | n/a | /tmp/harness/verify/a.py\n"

  for use in ("0.988", "0.9993", "1.00", "97%"):  # pleh-20261212-094719: the grader passed all of these
    assert verdict.hard_issues(row(use), "")[1] == [], use
  _, broken, _ = verdict.hard_issues(row("1.004"), "")
  assert broken == ["R1 zone shear: 842 plf against the limit 852 plf (utilization 1.004)"]
  assert verdict.hard_issues(row("0.93"), "")[1] == []
  assert verdict.hard_issues(row("met"), "")[1] == []
  assert len(verdict.hard_issues(row("103%"), "")[1]) == 1


def test_a_requirement_on_each_member_needs_a_member_count():
  def gaps(value):
    report = f"## HARD checks\nR1 | drag strut across each opening | {value} | spans opening | met | n/a | /tmp/harness/verify/a.py\n"
    return verdict.hard_issues(report, "")[0]

  assert gaps("10 struts, 169.5 ft") == [
      "R1: drag strut across each opening applies to each member: check every one and give 'k of N' in the value"]
  assert gaps("6 of 7 openings spanned; EY-1 none") == [] and gaps("7/7 spanned") == []
  assert gaps("17 checked, 16 hold") == [] and gaps("95 attribution/purchase lines checked; 0 mismatches") == []
  assert gaps("17 checked") != [] and gaps("sheets E-231/232 ok") != []  # no N, or an id range


def test_only_a_leading_number_is_a_utilization():
  # pleh-20261208-190743: digits in prose ('met (25 of 25)', 'R26', 'F1') read as utilizations and broke met lines
  def broken(use):
    return verdict.hard_issues(f"## HARD checks\nR1 | pads | 25 of 25 boxes | 1 per box | {use} | yes | /tmp/v/a.py\n", "")[1]

  for use in ("met (25 of 25)", "met for F1/R7", "met (1 of 17 checked)", "**met** (R26)", "met (0 broken)",
              "met, limit not exceeded", "0.82 (does not exceed the limit)", "25 of 25 met", "0 of 25 broken"):
    assert broken(use) == [], use
  for use in ("1.6", "not met (0.65)", "2 of 25 broken", "103%", "≥ 1.05", "D/C = 1.08", "utilization 1.20",
              "fail (27 vs 25)", "1.02"):
    assert len(broken(use)) == 1, use
  # a cell that starts with neither a number nor met / not met is unclear, not met
  assert verdict.hard_issues("## HARD checks\nR1 | pads | 25 of 25 | 1 | yes | yes | /tmp/v/a.py\n", "")[0] == [
      "R1: utilization 'yes' starts with neither a number nor met / not met"]


def test_fewer_members_holding_than_checked_is_broken_whatever_the_utilization():
  # pleh-20261208-190743 verify 3: '12 of 17 marks hold' with 0.63, the share that held, read as inside the limit
  def broken(value, use):
    return verdict.hard_issues(f"## HARD checks\nR1 | marks | {value} | exact | {use} | yes | /tmp/v/a.py\n", "")[1]

  assert len(broken("12 of 17 marks hold; worst R5", "0.63")) == 1
  assert len(broken("28 pairs checked, 21 hold", "met")) == 1
  assert broken("17 of 17 marks hold", "met") == [] and broken("0 of 27 deficient", "met") == []


def test_a_bar_inside_the_value_does_not_shift_the_other_fields():
  report = "## HARD checks\nR1 | extended price | max |ext - q*up| 0.00 USD | 1.00 USD | 0.0 | yes | /tmp/v/a.py\n"
  gaps, broken, scripts = verdict.hard_issues(report, "")
  assert (gaps, broken, scripts) == ([], [], ["/tmp/v/a.py"])


def test_a_met_line_with_unchecked_members_is_a_gap():
  # pleh-20261208-190743: '4 could not be resolved' passed as met and that round was restored as best
  def gaps(value, use="met"):
    return verdict.hard_issues(f"## HARD checks\nR1 | marks | {value} | exact | {use} | yes | /tmp/v/a.py\n", "")[0]

  assert gaps("13 of 17 confirmed, 4 could not be resolved") == [
      "R1: marks: 4 unchecked members: check them"]
  assert gaps("10 of 17 confirmed", "met (unverified)") != []
  assert gaps("17 of 17 confirmed") == [] and gaps("17 of 17 confirmed, 0 unresolved") == []
  # the count belongs to the unchecked words, not to the first ratio in the cell
  left = {"10 of 17 unchecked": 10, "16 of 17 not verified": 16, "4 of 17 could not be resolved": 4,
          "2 of 3 spot checks pass; 10 of 17 confirmed, 7 not verified": 7, "7 confirmed, 10 could not be resolved": 10,
          "120/208 V panels: 10 of 12 checked, 2 unresolved": 2, "re‑derived 3; 2 not re‑derived": 2,
          "not counted by me; spot check only": 1}
  for value, n in left.items():
    assert gaps(value) == [f"R1: marks: {n} unchecked member{'s' * (n > 1)}: check them"], value
  assert gaps("2 D1 not counted (E-231)", "not met") == []  # the deliverable's miss, a broken line


def test_each_unchecked_member_weighs_in_the_rank_like_a_broken_line():
  # pleh-20261208-190743: a round with 10 of 17 counts unchecked ranked best on 3 lines and was restored
  def rank(*rows):
    gaps, broken, _ = verdict.hard_issues("## HARD checks\n" + "".join(
        f"R{i} | {q} | {v} | exact | {u} | yes | /tmp/v/a.py\n" for i, (q, v, u) in enumerate(rows, 1)), "")
    return sum(map(verdict.weight, gaps + broken))

  shallow = rank(("marks", "7 of 17 matched; 10 not resolved", "met"))
  assert rank(("marks", "7 of 17 matched; 10 not resolved", "not met")) == 11  # as the prompt asks it to be written
  deep = rank(("marks", "17 checked, 15 hold", "not met"), ("pads", "25 of 25 boxes", "met (25 of 25)"),
              ("prices", "95 lines checked", "1.02"))
  assert (shallow, deep) == (10, 2)
  assert rank(("match line", "not independently resolved", "met")) == 1


def test_the_councils_constructed_cells_parse_as_written():
  # cells the council of PR #33 built to break the parser, round 4
  use = {"ok for F1/R7": "?", "met (0 of 25 not met)": None, "1 of 25 pairs questioned": True, "0 of 25 met": True,
         "25 of 25 pass (0 broken)": None, "25 of 25 do not exceed": None, "all 25 met": "?", "exact 49 EA": "?"}
  for cell, want in use.items():
    assert verdict._use(cell) == want, cell
  left = {"10 of 17 confirmed; J1 42 vs 38 unresolved": 7, "24 of 24 boxes carry 1 pad; 300 mm separation not demonstrated": 1,
          "total 18,692.73 USD not verified": 1, "4 of the 17 marks unchecked": 4,
          "0 unresolved on E-201; 10 marks not verified": 10, "3 spot-check items pass; 10 not resolved": 10,
          "13 of 17 re-derived; 4 could not be re-derived": 4, "met on spot checks": 1,
          "17 of 17 confirmed; none unresolved": 0,
          "22 of 22 keyed devices verified; 10 of 17 marks matched, the rest unresolved": 7, "7 of 17 matched": 10}
  for text, want in left.items():
    assert verdict._unchecked(text) == want, text

  def broken(value):
    return verdict.hard_issues(f"## HARD checks\nR1 | marks | {value} | exact | 0.63 | yes | /tmp/v/a.py\n", "")[1]

  for value in ("25 pairs, 23 hold", "28 pairs checked; 27 hold", "12 of 17 quantities exact",
                "17 of 17 marks hold; 2 of 4 keyed notes hold"):
    assert len(broken(value)) == 1, value
  assert broken("0 of 8 hold-downs over capacity") == [] and broken("28 pairs checked, 28 hold") == []


def test_the_councils_round_5_cells():
  use = {"25 of 25": "?", "17 of 17 verified": "?", "25 of 25 within limit": None, "2 of 25 do not pass": True,
         "3 of 17 do not hold": True, "25 of 25 do not meet the limit": True, "12 of 25 do not exceed": True,
         "met (0/25 not met)": None}
  for cell, want in use.items():
    assert verdict._use(cell) == want, cell
  left = {"2/17 marks not verified": 2, "2 of 27 detectors not counted": 0, "842 plf demand not demonstrated": 1,
          "0 of 17 unresolved; 10 marks not verified": 10}
  for text, want in left.items():
    assert verdict._unchecked(text) == want, text
  assert verdict._unchecked("12 of 17 matched; 5 differ", broken=True) == 0  # the 5 are broken, not unchecked

  def broken(value, limit="exact", use="0.63"):
    return verdict.hard_issues(f"## HARD checks\nR1 | marks | {value} | {limit} | {use} | yes | /tmp/v/a.py\n", "")[1]

  assert len(broken("12 of the 17 marks hold")) == 1 and len(broken("12 out of 17 marks hold")) == 1
  assert broken("18 column bays, 5 exit doors exact") == [] and broken("0 of 17 not exact") == []
  assert broken("17 of 17 hold", "exact integer", "1.00") == []  # an exact count at 1.00 is met, no margin
  assert broken("842 plf", "852 plf", "0.99") == [] and len(broken("860 plf", "852 plf", "1.01")) == 1


def test_the_councils_round_6_cells():
  def broken(value, use="0.71", limit="exact"):
    return verdict.hard_issues(f"## HARD checks\nR1 | marks | {value} | {limit} | {use} | yes | /tmp/v/a.py\n", "")[1]

  for value in ("5 of 17 do not hold", "2 of 25 not exact", "25 pairs, 23 pairs hold", "28 pairs checked, 27 pairs hold"):
    assert len(broken(value)) == 1, value
  assert broken("0 of 17 do not hold") == []
  assert broken("25 of 25 pairs match", "1.00") == []
  use = {"8 of 8 hold-downs exceed": True, "8 of 8 hold-downs do not hold": True, "8 of 8 metrics fail": True,
         "0 of 8 hold-downs exceed": None}
  for cell, want in use.items():
    assert verdict._use(cell) == want, cell
  assert verdict._unchecked("5/8 in gypsum not verified") == 1


def test_one_difference_cell_for_several_items_is_judged_by_the_largest():
  def judge(cell):
    return verdict.reported_issues(f"## Reported values\nfan energy | Energy!B3 | a / b / c | d / e / f | {cell} | 5\n")

  assert judge("−0.01 / −0.01 / −0.76") == ([], [])
  assert judge("−4.99 / −4.80 / −0.01") == ([], [])
  gaps, broken = judge("−0.01 / −7.2 / −0.76")
  assert gaps == [] and len(broken) == 1
  assert len(judge("0.1 / not computed")[0] + judge("0.1 / not computed")[1]) <= 1


def test_a_share_that_matches_and_a_count_that_is_not_met_are_told_apart():
  def broken(value, use="0.96"):
    return verdict.hard_issues(f"## HARD checks\nR1 | marks | {value} | exact | {use} | yes | /tmp/v/a.py\n", "")[1]

  assert len(broken("24 of 25 pairs match")) == 1 and broken("25 of 25 pairs match", "1.00") == []
  assert broken("25 of 25 checked, 0 not met") == [] and len(broken("25 of 25 checked, 2 not met")) == 1


def test_an_operator_in_front_of_a_utilization_is_read():
  want = {">1.000": True, "> 1": True, ">1.2": 1.2, "1": 1.0, "≤1": 1.0, "<1.0": 1.0, "≥1": "?", ">0.9": "?", ">= 1.0": "?", "D/C > 1.0": True}
  assert {cell: verdict._use(cell) for cell in want} == want


def test_every_part_of_a_difference_cell_is_judged():
  def judge(cell):
    gaps, broken = verdict.reported_issues(f"## Reported values\nfan energy | B3 | a / b | c / d | {cell} | 5\n")
    return len(gaps), len(broken)

  assert judge("0.1 / differs") == (0, 1) and judge("0.1 / match") == (0, 0)
  assert judge("0.1 / −7.2 / not computed") == (1, 1) and judge("0.1 / not computed") == (1, 0)


def test_a_tick_says_the_quantity_is_registered():
  assert verdict.hard_issues("## HARD checks\nR1 | a | 1 ft | 2 ft | 0.5 | ✓ | /tmp/v/a.py\n", "")[1] == []
