import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import agy_solo  # noqa: E402


def _stream(run: Path, *talks: str):
  run.mkdir(parents=True)
  lines = []
  for talk in talks:
    lines += [{"event": "init", "conversation_id": talk}, {"event": "message", "conversation_id": talk}]
  (run / "stream.jsonl").write_text("".join(json.dumps(e) + "\n" for e in lines))
  return run


def test_a_run_that_stopped_after_solve_can_be_checked(tmp_path):
  run = _stream(tmp_path / "round-a" / "task" / "run", "c1")
  assert agy_solo.reused(run) is None


def test_a_check_in_the_same_conversation_refuses(tmp_path):
  run = _stream(tmp_path / "round-a" / "task" / "run", "c1", "c1")
  assert "2 turns" in agy_solo.reused(run)


def test_a_later_stage_in_its_own_conversation_is_fine(tmp_path):
  run = _stream(tmp_path / "round-a" / "task" / "run", "c1", "c2", "c2")
  assert agy_solo.reused(run) is None


def test_a_conversation_already_resumed_by_another_run_refuses(tmp_path):
  run = _stream(tmp_path / "round-a" / "task" / "run", "c1")
  _stream(tmp_path / "round-b" / "task" / "run", "c1")
  assert "already resumed" in agy_solo.reused(run)
