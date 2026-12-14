"""The list of binding sentences, on invented documents."""
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import clauses


def folder(tmp_path, **docs):
  root = tmp_path / "job"; root.mkdir()
  for name, text in docs.items():
    (root / f"{name}.md").write_text(text)
  task = tmp_path / "task.txt"; task.write_text("Build a shed.\n\nThe door must open outward.\n")
  marker = tmp_path / "start"; marker.write_text("")
  out = tmp_path / "c.csv"
  return root, clauses.write_list(str(root), str(task), str(marker), str(out)), out


def test_each_binding_sentence_is_one_row_with_its_clause(tmp_path):
  _, _, out = folder(tmp_path, rule="3.1 Shelves\n\n(a) A shelf shall carry 20 kg\nper metre. Shelves are often white.\n(b) No shelf may be higher than 2 m; it must be fixed.\n")
  rows = [r for r in clauses.load(out) if r["file"].endswith("rule.md")]
  assert ("3.1 (a)", "(a) A shelf shall carry 20 kg per metre.") in [(r["clause"], r["text"]) for r in rows]
  assert not any("often white" in r["text"] for r in rows)
  assert any("door must open" in r["text"] and r["file"] == "the task text" for r in clauses.load(out))


def test_a_long_standard_is_one_row_until_its_clauses_are_added(tmp_path):
  text = "".join(f"{i // 50 + 1}.{i % 50 + 1} Item number {i} shall have a label.\n\n" for i in range(clauses.ROOM + 100))
  root, _, out = folder(tmp_path, big=text, small="1.1 The roof shall slope.\n")
  rows = clauses.load(out)
  assert [r["text"][:14] for r in rows if r["file"].endswith("big.md")] == ["WHOLE DOCUMENT"]
  assert any("roof" in r["text"] for r in rows)
  clauses.add(str(out), str(root / "big.md"), r"2\.")
  clauses.add(str(out), str(root / "big.md"), r"2\.")
  added = clauses.load(out)[len(rows):]
  assert len(added) == 50 and len({r["id"] for r in clauses.load(out)}) == len(rows) + 50


def test_check_names_what_is_open_unmet_bare_or_filled_in_bulk(tmp_path):
  out = tmp_path / "c.csv"
  row = lambda i, v, f="", w="": {"id": i, "file": "a.md", "clause": "1", "text": f"text {i}", "verdict": v, "found": f, "where": w}
  clauses.save(out, [row(1, ""), row(2, "NOT MET", "5 m", "plan"), row(3, "MET", "ok"), row(4, "Met", "2 m", "plan"), row(5, "N/A", "no door here"),
                     *[row(i, "N/A", "not relevant") for i in range(10, 25)]])
  found = clauses.check(str(out))
  assert len(found) == 4
  assert "1 of 20 rows are NOT MET: 2 " in found[0] and "1 of 20 rows have no verdict: 1 " in found[1]
  assert ": 3 " in found[2] and "15 of 20" in found[3]
  clauses.save(out, [row(4, "MET", "2 m", "plan")])
  assert clauses.check(str(out)) == []


def test_files_written_after_the_start_are_not_sources(tmp_path):
  import os
  root, _, out = folder(tmp_path, rule="1.1 The roof shall slope.\n")
  late = root / "answer.md"; late.write_text("The wall shall stand.\n")
  os.utime(late, (2e9, 2e9))
  clauses.write_list(str(root), str(tmp_path / "task.txt"), str(tmp_path / "start"), str(out))
  assert not any("wall" in r["text"] for r in clauses.load(out))
