"""What is handed in: the version the harness chose, and the choice itself when audits run out of time."""
import asyncio
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pleh.context import prompts  # noqa: E402
from pleh.phases import orchestrator  # noqa: E402
from test_core import FakeSession, broken  # noqa: E402


def real_run(tmp_path, monkeypatch):
  """A Run whose commands run for real, with the harness folder and one deliverable under tmp_path."""
  home = tmp_path / "h"
  (home / "build").mkdir(parents=True)
  out = tmp_path / "out" / "my model.zip"
  out.parent.mkdir()
  out.write_text("chosen")
  (home / "deliverables.txt").write_text(f"{out}\n")
  monkeypatch.setattr(prompts, "HOME", str(home))
  monkeypatch.setattr(prompts, "DELIVERABLES", str(home / "deliverables.txt"))
  monkeypatch.setattr(orchestrator, "FINAL", str(home / "best" / "final.tgz"))
  r = orchestrator.Run(FakeSession())

  async def sh(command, timeout=120):
    p = subprocess.run(["bash", "-c", command], capture_output=True, text=True)
    return p.returncode, p.stdout

  r.sh = sh
  return r, out, home


def test_a_deliverable_the_reporter_changes_or_deletes_is_put_back(tmp_path, monkeypatch):
  r, out, _ = real_run(tmp_path, monkeypatch)

  async def report(step):
    async with r.deliverables_locked():
      step()

  asyncio.run(report(lambda: None))
  assert "reporter_edited" not in r.ctx.symptom.seen
  asyncio.run(report(lambda: out.write_text("a later build")))
  assert out.read_text() == "chosen" and r.ctx.symptom.seen["reporter_edited"] == 1
  asyncio.run(report(out.unlink))
  assert out.read_text() == "chosen"


def test_the_builder_is_told_of_the_code_already_written(tmp_path, monkeypatch):
  r, _, home = real_run(tmp_path, monkeypatch)
  assert asyncio.run(r.code_so_far()) == ""
  (home / "build" / "geom.py").write_text("a = 1\nb = 2\n")
  (home / "build" / "data.json").write_text("{}")
  text = asyncio.run(r.code_so_far())
  assert "2 ./geom.py" in text and "data.json" not in text


def audit(report, reason, monkeypatch):
  r = orchestrator.Run(FakeSession())

  async def fake_run(ctx, msgs, until, final=False, handover=False, **kw):
    return report, reason

  monkeypatch.setattr(orchestrator.agent, "run", fake_run)
  last, _ = asyncio.run(r.verify(0))
  return last, r.rank


def test_an_audit_out_of_time_ranks_only_with_a_whole_report(monkeypatch):
  whole = broken(2).replace("VERDICT: FAIL", "## Reported values\nVERDICT: PASS")
  last, rank = audit(whole, "wrap_up", monkeypatch)
  assert last == "FAIL" and rank is not None and rank[2]
  assert audit(whole, "broke", monkeypatch) == ("FAIL", None)
  assert audit(broken(2), "wrap_up", monkeypatch) == ("FAIL", None)  # stopped before its last section
  assert audit("", "wrap_up", monkeypatch) == ("FAIL", None)
