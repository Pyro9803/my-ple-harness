import asyncio
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pleh.phases import orchestrator  # noqa: E402
from test_core import FakeSession  # noqa: E402


def bash_run(tmp_path, monkeypatch, listing):
  lst = tmp_path / "deliverables.txt"
  lst.write_text(listing)
  monkeypatch.setattr(orchestrator.prompts, "DELIVERABLES", str(lst))
  monkeypatch.setattr(orchestrator, "SNAP", str(tmp_path / "snap.tgz"))
  monkeypatch.setattr(orchestrator.prompts, "HOME", str(tmp_path))
  r = orchestrator.Run(FakeSession())

  async def sh(command, timeout=120):
    p = subprocess.run(["bash", "-c", command], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr

  monkeypatch.setattr(r, "sh", sh)
  return r


def test_prose_in_the_list_is_flagged_and_skipped_by_the_snapshot(tmp_path, monkeypatch):
  ok = tmp_path / "ok.csv"
  ok.write_text("x")
  # granite4:micro copied the notes' Deliverables section into the list
  r = bash_run(tmp_path, monkeypatch, f"## Deliverables\n- **takeoff.csv** - e JSON with design parameters\n{ok}\n")
  gone = asyncio.run(r.missing())
  assert gone.splitlines() == ["## Deliverables", "- **takeoff.csv** - e JSON with design parameters"]
  note = r.missing_note(gone)
  assert "not absolute paths" in note and "still missing" not in note
  assert asyncio.run(r.snapshot())
  # prose-only list (no absolute paths) must not snapshot the working directory
  r_empty = bash_run(tmp_path, monkeypatch, "## Deliverables\n- only prose\n")
  assert not asyncio.run(r_empty.snapshot())


def test_a_restore_brings_back_the_notes_and_the_build_with_the_deliverables(tmp_path, monkeypatch):
  out, notes, hard = tmp_path / "out.csv", tmp_path / "notes.md", tmp_path / "hard.txt"
  (tmp_path / "build").mkdir()
  script = tmp_path / "build" / "main.py"
  r = bash_run(tmp_path, monkeypatch, f"{out}\n")
  monkeypatch.setattr(orchestrator.prompts, "NOTES", str(notes))
  monkeypatch.setattr(orchestrator.prompts, "HARD_FILE", str(hard))
  files = (out, notes, hard, script)
  for f in files:
    f.write_text("round 3")
  assert asyncio.run(r.snapshot())
  for f in files:
    f.write_text("round 6, discarded")
  asyncio.run(r.restore())
  assert [f.read_text() for f in files] == ["round 3"] * 4


def test_a_snapshot_needs_no_notes_or_hard_list(tmp_path, monkeypatch):
  out = tmp_path / "out.csv"
  out.write_text("x")
  r = bash_run(tmp_path, monkeypatch, f"{out}\n")
  monkeypatch.setattr(orchestrator.prompts, "NOTES", str(tmp_path / "notes.md"))
  monkeypatch.setattr(orchestrator.prompts, "HARD_FILE", str(tmp_path / "hard.txt"))
  assert asyncio.run(r.snapshot())


def test_a_restore_drops_a_handover_written_after_the_snapshot(tmp_path, monkeypatch):
  out, hand = tmp_path / "out.csv", tmp_path / "handover.md"
  out.write_text("x")
  r = bash_run(tmp_path, monkeypatch, f"{out}\n")
  monkeypatch.setattr(orchestrator.prompts, "HANDOVER_FILE", str(hand))
  assert asyncio.run(r.snapshot())
  hand.write_text("state of a discarded round")
  asyncio.run(r.restore())
  assert not hand.exists()


def test_build_files_over_the_size_cap_do_not_cost_the_snapshot(tmp_path, monkeypatch):
  out, notes = tmp_path / "out.csv", tmp_path / "notes.md"
  (tmp_path / "build").mkdir()
  (tmp_path / "build" / "cache.bin").write_text("c" * 5000)
  r = bash_run(tmp_path, monkeypatch, f"{out}\n")
  monkeypatch.setattr(orchestrator.prompts, "NOTES", str(notes))
  monkeypatch.setattr(orchestrator, "SNAP_MAX_BYTES", 1000)
  out.write_text("round 3")
  notes.write_text("round 3")
  assert asyncio.run(r.snapshot()) and "deliverables only" in r.s.logs[-1]
  out.write_text("round 6")
  asyncio.run(r.restore())
  assert out.read_text() == "round 3"


def test_a_crlf_list_finds_the_files_on_disk(tmp_path, monkeypatch):
  ok = tmp_path / "ok.csv"
  ok.write_text("x")
  r = bash_run(tmp_path, monkeypatch, f"{ok}\r\n{tmp_path}/gone.zip\r\n")
  assert asyncio.run(r.missing()) == f"{tmp_path}/gone.zip"
  assert asyncio.run(r.built())
  (tmp_path / "gone.zip").write_text("z")
  assert asyncio.run(r.missing()) == "" and asyncio.run(r.snapshot())
  assert "\r" not in (tmp_path / "deliverables.txt").read_text()


def test_a_pass_with_missing_deliverables_is_a_fail(tmp_path, monkeypatch):
  r = bash_run(tmp_path, monkeypatch, f"{tmp_path}/design_record.json\n")

  async def fake_run(ctx, msgs, until, final=False, handover=False, **kw):
    return "1. design_record.json is missing\nVERDICT: PASS", "done"

  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  last, report = asyncio.run(r.verify(0))
  assert last == "FAIL" and f"{tmp_path}/design_record.json" in report and "still missing" in report


def test_a_file_the_task_supplied_counts_missing_until_the_build_changes_it(tmp_path, monkeypatch):
  stub = tmp_path / "model.ifc"
  stub.write_text("ISO-10303-21; one IfcSite, no building")
  r = bash_run(tmp_path, monkeypatch, f"{stub}\n{tmp_path}/report.md\n")
  asyncio.run(r.mark_start())
  gone = asyncio.run(r.missing())
  assert sorted(gone.splitlines()) == [f"{tmp_path}/model.ifc", f"{tmp_path}/report.md"] and not asyncio.run(r.built())
  assert "as the task supplied" in r.missing_note(gone)
  stub.write_text("ISO-10303-21; the site with its buildings")
  assert asyncio.run(r.missing()) == f"{tmp_path}/report.md" and asyncio.run(r.built())
