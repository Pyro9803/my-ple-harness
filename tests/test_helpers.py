import io
import json
import os
import sys
import zipfile

import ezdxf
import openpyxl

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pleh.tools.helpers import conform, normative  # noqa: E402


def xlsx(path, sheets):
  wb = openpyxl.Workbook()
  wb.remove(wb.active)
  for name, header in sheets.items():
    wb.create_sheet(name).append(header)
  wb.save(path)


def dxf(path, names):
  doc = ezdxf.new()
  for n in names:
    doc.layers.add(n)
  doc.saveas(path)


def test_conform_reports_what_the_deliverables_miss_from_the_templates(tmp_path, capsys):
  tpl = tmp_path / "task" / "templates"
  tpl.mkdir(parents=True)
  xlsx(tpl / "constraint_register_TEMPLATE.xlsx", {"CONSTRAINT REGISTER": ["REQUIREMENT", "DOCUMENT", "CLAUSE"]})
  (tpl / "design_record.json").write_text(json.dumps({"sfrs": "", "basis": {"sds": 0, "ie": 0},
                                                     "cases": {"<case id>": {"max": 0}}}))
  dxf(tpl / "plan_template.dxf", ["GRID", "CHORD"])
  (tpl / "design_basis.md").write_text("# Basis\n## 1. Seismic basis\n## 3. As-built geometry\n## 2 Cost\n")
  out = tmp_path / "out"
  out.mkdir()
  xlsx(out / "constraint_register.xlsx", {"REGISTER": ["REQUIREMENT", "DOCUMENT", "CLAUSE"]})
  (out / "design_record.json").write_text(json.dumps({"sfrs": "x", "basis": {"sds": 1}}))
  dxf(out / "plan.dxf", ["GRID"])
  buf = io.BytesIO()
  with zipfile.ZipFile(buf, "w") as z:
    z.writestr("sub/design_basis.md", "# Basis\n## 1. Seismic basis\n## 3. As-built geometry and conflicts\n")
  (out / "submission.zip").write_bytes(buf.getvalue())
  listing = tmp_path / "deliverables.txt"
  listing.write_text("\n".join(str(out / n) for n in
                               ("constraint_register.xlsx", "design_record.json", "plan.dxf", "submission.zip")))
  conform.main(["conform.py", str(tmp_path / "task"), str(listing)])
  text = capsys.readouterr().out
  assert "sheet 'CONSTRAINT REGISTER' is missing" in text
  assert "key basis.ie is missing" in text and "key sfrs is missing" not in text
  assert "layer 'CHORD' is missing" in text and "layer 'GRID' is missing" not in text
  assert "heading '2 cost' is missing" in text and "as-built" not in text  # same section number counts
  assert "case id" not in text  # a placeholder key matches any key
  assert "every member sits in one folder sub/" in text


def register_report(tmp_path, capsys, header, rows):
  (tmp_path / "task").mkdir()
  wb = openpyxl.Workbook()
  for row in [header, *rows]:
    wb.active.append(row)
  wb.save(tmp_path / "register.xlsx")
  listing = tmp_path / "deliverables.txt"
  listing.write_text(str(tmp_path / "register.xlsx"))
  conform.main(["conform.py", str(tmp_path / "task"), str(listing)])
  return capsys.readouterr().out


HEADER = ["Requirement", "Document", "Clause", "Value"]


def test_conform_lists_register_rows_whose_formula_has_no_number(tmp_path, capsys):
  open_values = ["q = k*A/(L/2)", "Vmax <= F1/(T(R/I))", "q = k*A; applied: ?", "F = max(0.4*S*k, 0.2*k)*W; k <= 2.0"]
  text = register_report(tmp_path, capsys, HEADER, [["r", "SPEC", f"9.{i}", v] for i, v in enumerate(open_values)]
                         + [["r", "SPEC", "8", "12 kW"]])
  assert "4 of 5 register rows" in text
  assert all(f"9.{i}: " in text for i in range(4)) and "8: 12 kW" not in text


def test_conform_accepts_register_rows_that_carry_their_number(tmp_path, capsys):
  fine = ["q = k*A/(L/2); applied: 0.42 kW", "q = k*A = 0.42", "k = 1 + L/100: 2.8 for the north wall", "max 18.0 kip/in",
          "pier P-4/P-5 = 14 ft 6 in", "no openings in zone A/B", "N+1", 0.2, "<= 45 °C"]
  text = register_report(tmp_path, capsys, HEADER, [["r", "SPEC", str(i), v] for i, v in enumerate(fine)])
  assert "MISMATCH" not in text
  assert "register.xlsx: 1 of 9 register rows give words" in text and "no openings in zone A/B" in text


def test_conform_leaves_other_tables_alone(tmp_path, capsys):
  text = register_report(tmp_path, capsys, ["Item", "Formula", "Value"], [["a", "x", "q = k*A/(L/2)"]])
  assert "register rows" not in text


def test_normative_lists_requirements_with_page_and_clause(tmp_path, capsys):
  doc = tmp_path / "spec.txt"
  doc.write_text("--- page 1 ---\nIntroduction and scope of the project.\n\n"
                 "--- page 2 ---\n4.2.1 Drift\nStory drift shall not exceed 0.020 hsx. The roof is flat.\n\n"
                 "4.3 Anchors\nAnchor spacing: maximum 4 ft on center.\n")
  normative.main(["normative.py", str(tmp_path)])
  text = capsys.readouterr().out
  lines = text.splitlines()
  assert any(ln.startswith(f"{doc} | p2 | 4.2.1 | ") and ln.endswith("Story drift shall not exceed 0.020 hsx.")
             for ln in lines)
  assert any(ln.startswith(f"{doc} | p2 | 4.3 | ") and ln.endswith("Anchor spacing: maximum 4 ft on center.")
             for ln in lines)
  assert "Introduction" not in text and "The roof is flat" not in text
  assert "# 2 normative statements" in text
