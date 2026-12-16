"""selfcheck.py as the container runs it: on files, from the command line."""
import os, pathlib, subprocess, sys, zipfile

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "selfcheck.py"
sys.path.insert(0, str(SCRIPT.parent))
import selfcheck  # noqa: E402


def check(tmp_path, files, task="write `result.json`", members=None):
  root = tmp_path / "task"; (root / "out").mkdir(parents=True)
  marker, text = tmp_path / "start", tmp_path / "task.md"
  marker.touch(); os.utime(marker, (1, 1)); text.write_text(task)
  for name, data in files.items(): (root / "out" / name).write_text(data)
  if members:
    with zipfile.ZipFile(root / "out" / "submission.zip", "w") as z:
      for name, data in members.items(): z.writestr(name, data)
  r = subprocess.run([sys.executable, str(SCRIPT), str(root), str(text), str(marker)], capture_output=True, text=True, check=True)
  return r.stdout


def test_a_clean_file_has_no_finding(tmp_path):
  out = check(tmp_path, {"result.json": '{"a": 1, "pass": true}'})
  assert "result.json" not in out


def test_broken_stale_and_missing_files_are_found(tmp_path):
  out = check(tmp_path, {"result.json": '{"a": 1}', "bad.json": "{"}, "write `result.json` and `plan.dxf`", {"result.json": '{"a": 2}'})
  assert "differs from" in out and "bad.json: could not be read" in out and "plan.dxf" in out


def test_blank_values_placeholders_and_self_reported_failures_are_found(tmp_path):
  out = check(tmp_path, {"result.json": '{"a": null, "b": "TBD", "pass": false, "c": NaN}'})
  assert "1 blank values: a" in out and "TBD" in out and "failed check itself: pass" in out and "NaN" in out


def test_a_register_with_only_numbers_is_told_about_clauses_that_print_none(tmp_path):
  def told(name, values):
    (tmp_path / name).mkdir()
    table = "document,clause,value\n" + "".join(f"A,{i},{v}\n" for i, v in enumerate(values))
    return "print none" in check(tmp_path / name, {"register.csv": table})

  assert told("numbers", ["5 ft"] * 12)
  assert not told("both", ["5 ft"] * 8 + ["verify in field"] * 4)


def test_a_formula_with_the_number_applied_in_any_wording_is_no_problem():
  for value in ("y = a / b; applied b = 7 jars (y = 111 to 222 ml)", "y = a*b; applied total = 77.7 mm", "y = 1,234.5 ml; target = N/A",
                "y = a / b, applied: 7.7 mm"):
    assert not selfcheck.unapplied(value), value
  for value in ("y = a / b", "y = a / b; applied b", "applied: "):
    assert selfcheck.unapplied(value), value


CODE = """# 29 CFR 1900.10
(a) General. (1) Each kiln shall be braced as stated in paragraphs (a)(2) and (b) of this section.
(2) Each shelf shall rest on a tile.
(b) Firing. (1) Each kiln shall cool for 77 hours, as follows:
(i) The tile shall be 7.7 mm thick.
(ii) The tile shall be clean.
"""
CRITERIA = """1 Scope
1.1 This document governs the glazing of the bowl in every respect.
2 Glaze
2.1 Glaze depth is y = 0.77 x - 8.8, factor -9.9, see Guide 3-11.2, and must not be reduced.
18 White bowls are in stock and must be used.
2.2 The glaze must be applied to every side of the bowl.
"""


def told(tmp_path, rows, sources):
  out = tmp_path / "task" / "rules"; out.mkdir(parents=True)
  for name, text in sources.items(): (out / name).write_text(text)
  return "\n".join(selfcheck.unrecorded(str(tmp_path / "task"), rows, set()))


def test_binding_clauses_without_a_register_row_are_listed(tmp_path):
  out = told(tmp_path, [("29 CFR 1900", "1900.10(a)(1)", "braced"), ("29 CFR 1900", "1900.10(b)(1)", "77 hours")], {"29_CFR_1900.md": CODE})
  assert all(f"1900.10{k} " in out for k in ("(a)(2)", "(b)(1)(i)", "(b)(1)(ii)"))
  assert "1900.10(a)(1) " not in out and "1900.10(b)(1) E" not in out


def test_a_numbered_document_lists_open_clauses_and_numbers_no_row_gives(tmp_path):
  rows = [("POT-01 Rev 2", "Clause 1.1", "governs"), ("POT-01 Rev 2", "cl.2.1", "y = 5.5 mm")]
  out = told(tmp_path, rows, {"POT-01_Criteria_Rev2.txt": CRITERIA, "POT-01_Criteria_Rev1_SUPERSEDED.txt": CRITERIA})
  assert "2.2 The glaze must" in out and "2.1: 0.77, 8.8, 9.9" in out and "11.2" not in out and "18 White" not in out and "SUPERSEDED" not in out


def test_a_document_the_register_does_not_rely_on_is_left_alone(tmp_path):
  assert told(tmp_path, [("Other 7", "1.1", "x"), ("Other 7", "1.2", "y")], {"POT-01_Criteria.txt": CRITERIA}) == ""


def test_a_cell_with_several_values_is_told_apart_from_one_value():
  assert selfcheck.bundled("<= 7 colours, <= 9 sizes") and selfcheck.bundled("red clay: 7 days; white clay: 9 days")
  assert not any(map(selfcheck.bundled, ("7,700 ml", "77.77 mm", "y = 1,234.5 ml", "inner and outer sides", "y = 7 a / b, 9 max; applied 7.7 mm")))


def test_a_run_without_a_limit_ledger_is_told_to_write_one(tmp_path):
  assert "PROBLEM no limit ledger" in check(tmp_path, {"result.json": '{"a": 1}'})


def test_a_registered_limit_with_no_ledger_line_or_a_failed_line_is_a_problem(tmp_path):
  (tmp_path / "limits.csv").write_text("clause,limit,worst_value,verdict\nA 4.1,<= 9.5 in,17 in,FAIL\nA 4.2,>= 18 in,18 in,PASS\n")
  register = "document,clause,value\nA,A 4.1,9.5 in\nA,A 4.2,18 in\nA,A 4.3,4 x load\nA,A 4.4,planked\n"
  out = check(tmp_path, {"register.csv": register})
  assert "1 of 2 limits are not met or not checked" in out and "A 4.1: FAIL" in out
  assert "1 of 3 register limits have no ledger line" in out and "A 4.3" in out and "A 4.4" not in out.split("ledger line")[-1]


def test_a_ledger_where_every_limit_passes_is_no_problem(tmp_path):
  (tmp_path / "limits.csv").write_text("clause,verdict\nA 4.1,PASS\nA 4.2,n/a: no crane\n")
  out = check(tmp_path, {"register.csv": "document,clause,value\nA,A 4.1,9.5 in\nA,A 4.2,18 in\n"})
  assert "limits.csv" not in out
