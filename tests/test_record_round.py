import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import dashboard  # noqa: E402
import record_round  # noqa: E402


def test_a_log_belongs_to_the_task_whose_folder_it_names():
  worlds = {"a": ["shared", "world_a"], "b": ["shared", "world_b"]}
  logs = {"s1": "cd /filesystem/world_b; ls shared", "s2": "cd /filesystem/world_a"}
  assert record_round.pair(worlds, logs) == {"a": "s2", "b": "s1"}
  assert record_round.pair(worlds, {"s1": "nothing yet"}) == {}


def test_a_look_warns_once_about_what_is_new():
  events = [{"event": "phase_start", "seq": 1, "t": 0, "phase": "build", "spent": 0.1},
            {"event": "call", "seq": 2, "t": 300, "phase": "build", "seconds": 245.6, "output_tokens": 21497},
            {"event": "step_end", "seq": 3, "t": 360, "phase": "build", "reason": "wrap_up"},
            {"event": "audit", "seq": 4, "t": 600, "phase": "verify 1", "verdict": "FAIL", "broken": ["R1"], "gaps": []}]
  phase, minute, spent, warn = record_round.look(events, 0)
  assert (phase, minute, spent) == ("build", 10, 0.1) and len(warn) == 3
  assert "245" in warn[0] or "246" in warn[0]
  assert record_round.look(events, 4)[3] == []


def test_the_dashboard_pairs_parallel_trials_by_their_folder(monkeypatch):
  def docker_out(args, timeout=10):
    if args[0] == "ps":
      return "heat__x__env-main-1\nseismic__y__env-main-1\n"
    return {"heat__x__env-main-1": "world_heat", "seismic__y__env-main-1": "world_seismic"}.get(args[1], "")

  monkeypatch.setattr(dashboard, "docker_out", docker_out)
  rows = [{"status": "running", "calls": None, "_started_dt": i, "serve_run": "run", "rel": f"r/{n}",
           "is_local": False, "tin": None, "tcache": None, "tout": None}
          for i, n in enumerate(("seismic__y", "heat__x"))]
  live = [{"run_id": "run", "start": 100.0 + i, "usage": None, "calls": 1, "fail_calls": 0, "serve": f"s-{w}",
           "events": [{"event": "log", "text": f"cd /filesystem/world_{w}"}], "ok_secs": []}
          for i, w in enumerate(("heat", "seismic"))]
  dashboard.match_live(rows, live)
  assert [r["live"]["serve"] for r in rows] == ["s-seismic", "s-heat"]
