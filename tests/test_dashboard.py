import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import dashboard  # noqa: E402

import pytest


def _write_json(path: Path, obj):
  path.parent.mkdir(parents=True, exist_ok=True)
  path.write_text(json.dumps(obj))


def _make_trial(runs: Path, run: str, attempt: str, task: str, suffix: str, *,
                model="google-cloud/gemini-3.8-flash", image="plebench-serve:abcd1234ef56",
                exceptions=None, started="2026-12-06T02:00:00Z", finished="2026-12-06T02:30:00Z",
                tokens=None, reward=None, exc_type=None, log_text="", egress_lines=None,
                verifier_files=None, run_id=""):
  td = runs / run / attempt / "jobs" / "dev" / f"{task}__{suffix}"
  td.mkdir(parents=True, exist_ok=True)
  _write_json(td / "config.json", {
      "agent": {
          "model_name": model,
          "kwargs": {"image": image, "exceptions": exceptions or ["host.docker.internal:4000"], "run": run_id},
      }
  })
  res = {"started_at": started, "finished_at": finished}
  if tokens:
    res["agent_result"] = {
        "n_input_tokens": tokens[0], "n_cache_tokens": tokens[1], "n_output_tokens": tokens[2],
    }
  if reward is not None:
    res["verifier_result"] = {"rewards": {"reward": reward}}
  if exc_type:
    res["exception_info"] = {"exception_type": exc_type}
  _write_json(td / "result.json", res)
  if log_text:
    (td / "agent").mkdir(exist_ok=True)
    (td / "agent" / "my-ple-harness.txt").write_text(log_text)
  if egress_lines:
    (td / "agent").mkdir(exist_ok=True)
    (td / "agent" / "egress.log").write_text("\n".join(json.dumps(x) for x in egress_lines))
  for fname, content in (verifier_files or {}).items():
    _write_json(td / "verifier" / fname, content)
  return td


def test_egress_excludes_zero_byte_failed_calls():
  lines = [
      {"t": 100.0, "kind": "start"},
      {"t": 101.0, "kind": "allowed"},
      {"t": 111.0, "kind": "closed", "bytes_down": 1200},
      {"t": 112.0, "kind": "allowed"},
      {"t": 1912.0, "kind": "closed", "bytes_down": 0},  # 30-min hang with 0 bytes
      {"t": 1913.0, "kind": "allowed"},
      {"t": 1933.0, "kind": "closed", "bytes_down": 800},
  ]
  start, calls, ok_secs, fail_calls = dashboard.egress_calls("\n".join(json.dumps(x) for x in lines))
  assert start == 100.0 and calls == 3 and fail_calls == 1
  assert ok_secs == [10.0, 20.0]


def test_regrade_merging_and_promotion(tmp_path):
  # Parent failed grading (429), regrade1 failed again, regrade2 succeeded!
  _make_trial(tmp_path, "pleh-20261206-100000", "attempt1", "lv-cable-sizing", "AAA",
              tokens=(1_000_000, 800_000, 10_000), exc_type="RewardFileNotFoundError",
              verifier_files={"grade.failed.json": {"grader_failed": "429 Quota exceeded", "metrics": {"mean_p": 0.5}}})
  _make_trial(tmp_path, "pleh-20261206-100000", "attempt1-regrade1", "lv-cable-sizing", "BBB",
              model="replay", exc_type="RewardFileNotFoundError",
              verifier_files={"grade.failed.json": {"grader_failed": "429 Quota exceeded"}})
  _make_trial(tmp_path, "pleh-20261206-100000", "attempt1-regrade2", "lv-cable-sizing", "CCC",
              model="replay", reward=0.62,
              verifier_files={
                  "metrics.json": {"parse_ok": True, "mean_p": 0.80, "feasible_all_scenarios": True, "objective_paid": 0.50},
                  "paper_score.json": {"reward": 0.62, "note": "O_raw=0.50 paid=0.50 feasible_all=True mean_h=1.00"},
              })

  rows = dashboard.scan(tmp_path, exp_path=tmp_path / "EXPERIMENTS.md")
  assert len(rows) == 1  # regrades merged, no replay clutter
  r = rows[0]
  assert r["model"] == "gemini-3.8-flash"
  assert r["regrade_count"] == 2
  assert r["graded_from"] == "attempt1-regrade2"
  assert r["measured"] and r["score"] == 0.62 and r["outcome"] == "FEASIBLE"
  assert r["verifier"]["mean_p"] == 0.80 and r["verifier"]["o_raw"] == 0.50


def test_outcomes_parse_err_no_sub_infeasible_and_matrix_speed(tmp_path):
  _write_json(tmp_path / "pleh-20261206-110000" / "run_meta.json", {
      "label": "v3 test", "git_sha": "abc1234", "env": {"COST_CAP_USD": "2", "TIME_LIMIT_SEC": "5400"},
  })
  # 1) NO_SUBMISSION hit $2 cap
  _make_trial(tmp_path, "pleh-20261206-110000", "attempt1", "seismic-diaphragm-shear", "A1",
              tokens=(2_000_000, 1_800_000, 400_000), reward=0.0,
              log_text="harness: model gemini-3.8-flash, effort high, cap 2.0\nexec {\"command\":\"ok\"} -> 'exit_code=0'\n",
              egress_lines=[
                  {"t": 0.0, "kind": "start"},
                  {"t": 1.0, "kind": "allowed"},
                  {"t": 1001.0, "kind": "closed", "bytes_down": 100},
              ],
              verifier_files={"metrics.json": {"exec_status": "ERR_NO_SUBMISSION", "combined_score": 0.0}})
  # 2) Crashed trial with tokens but NO egress.log -> must NOT inflate matrix tok/s!
  _make_trial(tmp_path, "pleh-20261206-110000", "attempt1", "heat-rejection-life-cycle-cost", "A2",
              tokens=(1_000_000, 900_000, 500_000), exc_type="RuntimeError",
              log_text="harness: model gemini-3.8-flash, effort high, cap 2.0\n")
  # 3) Local model PARSE_ERR with verifier reports & missing notes.md
  log_local = (
      "harness: model qwen3:4b, effort high, cap 2.0\n"
      "read_file {\"path\": \"/tmp/harness/notes.md\"} -> 'error: no such file or directory'\n"
      "read_file {\"path\": \"/tmp/harness/notes.md\"} -> '29 bytes\\nlate placeholder'\n"
      "exec {\"command\":\"python3 build.py\"} -> 'exit_code=1'\n"
      "exec {\"command\":\"ls\"} -> 'exit_code=0'\n"
      "harness: round 1: verifier FAIL\n"
      "harness: === round 1 verifier report (1/1) ===\n"
      "1. Missing layers\nVERDICT: FAIL\n"
      "harness: done: spent $0.000 of $2.00; tokens in 100,000 (cached 80,000), out 10,000\n"
  )
  _make_trial(tmp_path, "pleh-20261206-120000", "attempt1", "seismic-diaphragm-shear", "B1",
              model="openai-compatible/qwen2.5:3b-instruct", exceptions=["host.docker.internal:11434"],
              tokens=(100_000, 80_000, 10_000), reward=0.0, log_text=log_local,
              egress_lines=[
                  {"t": 0.0, "kind": "start"},
                  {"t": 1.0, "kind": "allowed"},
                  {"t": 101.0, "kind": "closed", "bytes_down": 500},
              ],
              verifier_files={"metrics.json": {"parse_ok": False, "parse_errors": ["bad xlsx"], "mean_p": 0.0}})

  rows = dashboard.scan(tmp_path, exp_path=tmp_path / "EXPERIMENTS.md")
  by_key = {(r["run"], r["task"]): r for r in rows}

  r_nosub = by_key[("pleh-20261206-110000", "seismic-diaphragm-shear")]
  assert r_nosub["outcome"] == "NO_SUBMISSION" and "cap $2" in r_nosub["outcome_detail"]
  assert r_nosub["run_label"] == "v3 test" and r_nosub["git_sha"] == "abc1234"
  assert r_nosub["cache_pct"] == 90.0

  r_loc = by_key[("pleh-20261206-120000", "seismic-diaphragm-shear")]
  assert r_loc["is_local"] and r_loc["usd"] == 0.0
  assert r_loc["outcome"] == "PARSE_ERR" and "bad xlsx" in r_loc["outcome_detail"]
  assert r_loc["funnel"]["orient_notes"] is False
  assert r_loc["funnel"]["verify_fail"] == 1 and r_loc["funnel"]["tool_fail_pct"] == 50.0
  assert r_loc["tok_per_s"] == 100.0

  summary = dashboard.build_matrix(rows)
  m_v3 = next(m for m in summary["matrix"] if m["run"] == "pleh-20261206-110000")
  # Matrix tok/s must only use the trial with egress secs (400_000 / 1000 = 400.0), not +500_000 from A2!
  assert m_v3["tok_per_s"] == 400.0
  assert m_v3["n_measured"] == 1 and m_v3["n_tasks"] == 2

  # Verifier reports & CSV export
  diag = dashboard.trial_diagnostics(tmp_path, r_loc["rel"])
  assert len(diag["verifier_reports"]) == 1 and diag["verifier_reports"][0]["verdict"] == "FAIL"
  csv_text = dashboard.to_csv(rows)
  assert "mean_p" in csv_text and "qwen2.5:3b-instruct" in csv_text


def test_live_telemetry_pairs_by_serve_run_id(tmp_path, monkeypatch):
  _make_trial(tmp_path, "pleh-20261206-130000", "attempt1", "seismic-diaphragm-shear", "LIVE",
              started="2026-12-06T02:00:00Z", finished=None, run_id="run-live")
  events = [
      {"event": "run_start", "elapsed": 0.0},
      {"event": "exec_start", "elapsed": 1.0, "command": "python3 build.py"},
      {"event": "exec_end", "elapsed": 2.0, "exit_code": 0, "output": "done"},
  ]

  def fake_docker(args, timeout=10):
    if args[:2] == ["ps", "--format"] and any("plebench-egress" in x for x in args):
      return "plebench-egress-live\n"
    if args[:1] == ["ps"]:
      return "seismic-diaphragm-shear__live__env-main-1\n"
    if args[:1] == ["logs"]:
      return "\n".join(json.dumps(x) for x in [
          {"t": 100.0, "kind": "start"},
          {"t": 101.0, "kind": "allowed"},
          {"t": 111.0, "kind": "closed", "bytes_down": 100},
      ])
    if args[:1] == ["inspect"]:
      return "run-live\n"
    if args[:3] == ["exec", "plebench-serve-live", "cat"]:
      return json.dumps({"usd": 0.25, "calls": 3, "input": 100, "cached": 50, "output": 10})
    if args[:3] == ["exec", "plebench-serve-live", "tail"]:
      return "\n".join(json.dumps(x) for x in events)
    return ""

  monkeypatch.setattr(dashboard, "docker_out", fake_docker)
  rows = dashboard.scan(tmp_path, exp_path=tmp_path / "EXPERIMENTS.md")
  assert len(rows) == 1
  row = rows[0]
  assert row["serve_run"] == "run-live" and row["live"]["serve"] == "plebench-serve-live"
  assert row["live"]["telemetry"] == "serve-jsonl"
  assert [x["event"] for x in row["live"]["events"]] == ["run_start", "exec_start", "exec_end"]
  assert row["usd"] == 0.25 and row["calls"] == 1


def test_parallel_trials_sharing_a_run_id_pair_in_start_order(monkeypatch):
  monkeypatch.setattr(dashboard, "docker_out", lambda args, timeout=10: "")
  rows = [{"status": "running", "calls": None, "_started_dt": i, "serve_run": "run-shared",
           "rel": f"t{i}", "is_local": False, "tin": None, "tcache": None, "tout": None}
          for i in (2, 0, 1)]
  live = [{"run_id": "run-shared", "start": 100.0 + 100 * i, "usage": None, "calls": i, "fail_calls": 0,
           "serve": f"serve-{i}", "events": [], "ok_secs": []} for i in (1, 2, 0)]
  dashboard.match_live(rows, live)
  assert {r["_started_dt"]: r["live"]["serve"] for r in rows} == {0: "serve-0", 1: "serve-1", 2: "serve-2"}


def test_metered_remote_model_behind_local_proxy_is_not_local(tmp_path):
  cfg = {"agent": {"kwargs": {"exceptions": ["host.docker.internal:11435"]}}}
  model = "openai-compatible/deepseek-v4.1-flash"
  # a model with a PRICES entry is paid even behind a local proxy, with or without MODEL_METERED
  assert not dashboard._is_local_trial(cfg, {}, model)
  assert not dashboard._is_local_trial(cfg, {"env": {"MODEL_METERED": "1"}}, model)
  # a genuinely local model (no PRICES entry) stays free
  assert dashboard._is_local_trial(cfg, {}, "openai-compatible/qwen3:4b-instruct")


def test_running_metered_trial_behind_local_proxy_shows_live_spend(tmp_path, monkeypatch):
  _make_trial(tmp_path, "pleh-20261207-025002", "attempt1", "mv-conveyance-study", "LIVE",
              model="openai-compatible/deepseek-v4.1-flash", exceptions=["172.17.0.1:11435"],
              started="2026-12-07T02:50:00Z", finished=None, run_id="run-live")
  metered = {"value": "1"}

  def fake_docker(args, timeout=10):
    if args[:2] == ["ps", "--format"] and any("plebench-egress" in x for x in args):
      return "plebench-egress-live\n"
    if args[:1] == ["logs"]:
      return "\n".join(json.dumps(x) for x in [{"t": 100.0, "kind": "start"}, {"t": 101.0, "kind": "allowed"}])
    if args[:1] == ["inspect"]:
      return "run-live\n"
    if args[:3] == ["exec", "plebench-serve-live", "cat"]:
      return json.dumps({"usd": 0.1, "calls": 61, "input": 5858635, "cached": 5666304, "output": 90256})
    if args[:3] == ["exec", "plebench-serve-live", "printenv"]:
      return metered["value"] + "\n"
    return ""

  monkeypatch.setattr(dashboard, "docker_out", fake_docker)
  row = dashboard.scan(tmp_path, exp_path=tmp_path / "EXPERIMENTS.md")[0]
  assert row["usd"] == 0.1 and not row["is_local"]
  # without the env flag, the priced model is still repriced from tokens, never $0
  metered["value"] = ""
  row = dashboard.scan(tmp_path, exp_path=tmp_path / "EXPERIMENTS.md")[0]
  assert row["usd"] == 0.1 and not row["is_local"]


def test_a_killed_run_with_no_live_container_shows_stopped_not_running(tmp_path, monkeypatch):
  _make_trial(tmp_path, "pleh-20261206-123631", "attempt1", "seismic-diaphragm-shear", "DEAD",
              model="openai-compatible/qwen3:4b-instruct", exceptions=["172.17.0.1:11434"],
              started="2026-12-06T05:37:00Z", finished=None, run_id="run-dead")
  monkeypatch.setattr(dashboard, "docker_out", lambda args, timeout=10: "")
  row = dashboard.scan(tmp_path, exp_path=tmp_path / "EXPERIMENTS.md")[0]
  assert row["status"] == "stopped" and row["outcome"] == "STOPPED"


def test_the_trial_page_gets_its_trace_as_one_row_per_phase():
  events = [
      {"event": "run_start", "t": 0, "phase": "start"},
      {"event": "phase_start", "t": 1, "phase": "orient"},
      {"event": "call", "t": 30, "phase": "orient", "seconds": 20.5, "output_tokens": 300, "tools": ["bash"],
       "text": "Reading the\ncriteria manual."},
      {"event": "call_failed", "t": 60, "phase": "orient", "seconds": 600, "error": "timed out"},
      {"event": "step_end", "t": 90, "phase": "orient", "reason": "wrap_up"},
      {"event": "orient_end", "t": 91, "phase": "orient", "reason": "wrap_up", "notes_chars": 5000, "hard_ids": 0},
      {"event": "phase_start", "t": 100, "phase": "verify 1"},
      {"event": "audit_start", "t": 101, "phase": "verify 1", "hard_ids": ["1", "2"], "deliverables": {"/a": "x"}},
      {"event": "symptom", "t": 102, "phase": "verify 1", "code": "empty_audit", "detail": "no R<n> line"},
      {"event": "call", "t": 150, "phase": "verify 1", "seconds": 40, "output_tokens": 900, "tools": [], "text": ""},
      {"event": "audit", "t": 200, "phase": "verify 1", "verdict": "FAIL", "said": "PASS", "broken": ["R1"],
       "gaps": []},
      {"event": "snapshot", "t": 201, "phase": "verify 1", "ok": True},
      {"event": "run_end", "t": 260, "phase": "verify 1", "spent": 0.5, "calls": 2},
  ]
  start, orient, audit = dashboard.trace_phases(events)
  assert (start["phase"], start["seconds"], start["calls"]) == ("start", 1, 0)
  assert (orient["t"], orient["seconds"], orient["calls"], orient["failed_calls"]) == (1, 99, 1, 1)
  assert (orient["call_seconds"], orient["output_tokens"]) == (20.5, 300)
  assert orient["lines"][0] == {"t": 30, "kind": "call", "text": "[bash] Reading the criteria manual."}
  assert orient["notes"] == ["model call failed after 600 s: timed out", "step ended: wrap_up",
                             "orient left 5000 characters of notes and 0 HARD ids"]
  assert audit["seconds"] == 160 and audit["calls"] == 1 and len(audit["lines"]) == 5  # a silent call is no line
  assert audit["notes"][:3] == ["audit covers 2 HARD ids and 1 deliverables", "SYMPTOM empty_audit: no R<n> line",
                                "audit FAIL (the verifier said PASS): 1 broken, 0 gaps"]
  assert [x["kind"] for x in audit["lines"]] == ["note", "bad", "bad", "good", "note"]
  assert dashboard.trace_phases([]) == []


def test_a_running_trial_gets_its_trace_from_the_serve_container(monkeypatch):
  # the evaluator writes agent/my-ple-harness.txt only when the trial ends
  lines = [json.dumps({"event": "log", "text": 'EVENT {"event":"phase_start","seq":1,"t":0,"phase":"orient"}'}),
           json.dumps({"event": "log", "text": 'EVENT {"event":"call","seq":2,"t":9,"phase":"orient","seconds":8,'
                       '"output_tokens":50,"tools":["bash"],"text":""}'}),
           "not json"]
  asked = []

  def docker_out(args, timeout=10):
    asked.append(args)
    return "\n".join(lines)

  monkeypatch.setattr(dashboard, "docker_out", docker_out)
  events = dashboard.live_trace("plebench-serve-1")
  assert asked[0][:2] == ["exec", "plebench-serve-1"] and [e["event"] for e in events] == ["phase_start", "call"]
  (row,) = dashboard.trace_phases(events)
  assert (row["phase"], row["calls"], row["lines"]) == ("orient", 1, [{"t": 9, "kind": "call", "text": "[bash] "}])


def _h2_rollout(h2: Path, run_id: str, *, finished: bool):
  d = dashboard.h2_trials.results_root(h2) / run_id.replace("/", "__")
  d.mkdir(parents=True)
  shell = {"status": "completed", "input": {"command": "python3 calc.py"}, "output": "Traceback",
           "metadata": {"metadata": {"exit": 1}}, "time": {"start": 1_000_002_000, "end": 1_000_003_000}}
  lines = [
      {"type": "step_start", "timestamp": 1_000_000_000, "part": {}},
      {"type": "text", "timestamp": 1_000_001_000, "part": {"type": "text", "text": "Reading the memo."}},
      {"type": "tool_use", "timestamp": 1_000_003_000, "part": {"type": "tool", "tool": "shell", "state": shell}},
      {"type": "step_finish", "timestamp": 1_000_004_000,
       "part": {"tokens": {"input": 900, "output": 80, "reasoning": 20, "cache": {"read": 100, "write": 0}}}},
  ]
  (d / "opencode_session.jsonl").write_text("\n".join(json.dumps(x) for x in lines) + '\n{"type":"step_sta')
  _write_json(d / "rollout.json", {"task": "heat-rejection-life-cycle-cost", "run_id": run_id,
                                   "model": "opencode-go/deepseek-v4.1-flash", "timeout_s": 7200})
  if finished:
    _write_json(d / "metrics.json", {"task": "heat-rejection-life-cycle-cost", "model": "opencode-go/deepseek-v4.1-flash",
                                     "wall_s": 600.0, "timed_out": False, "harness": "base"})
    (d / "verifier").mkdir()
    (d / "verifier" / "reward.txt").write_text("0.3\n")
    out = d / "artifacts" / "filesystem" / "task" / "output" / "memo.md"
    out.parent.mkdir(parents=True)
    out.write_text("# memo")
  return d


def test_a_harness2_rollout_is_a_trial_with_its_score_trace_and_files(tmp_path, monkeypatch):
  monkeypatch.setattr(dashboard, "H2", tmp_path / "harness2")
  _h2_rollout(tmp_path / "harness2", "ple-oc-sequential1/heat/base", finished=True)
  runs = tmp_path / "runs"
  runs.mkdir()
  (row,) = dashboard.scan(runs)
  assert (row["rel"], row["run"], row["attempt"]) == ("h2/ple-oc-sequential1/heat/base", "harness2/ple-oc-sequential1", "base")
  assert (row["task"], row["model"], row["status"], row["score"]) == (
      "heat-rejection-life-cycle-cost", "deepseek-v4.1-flash", "done", 0.3)
  assert (row["calls"], row["tin"], row["tcache"], row["tout"], row["elapsed_min"]) == (1, 1000, 100, 100, 10.0)
  assert row["funnel"]["exec_total"] == 1 and row["funnel"]["exec_fail"] == 1 and "live" not in row
  diag = dashboard.trial_diagnostics(runs, row["rel"])
  (phase,) = diag["trace"]
  assert (phase["phase"], phase["calls"], phase["seconds"]) == ("opencode", 1, 4.0)
  assert phase["lines"] == [{"t": 0.0, "kind": "call", "text": "[shell] Reading the memo."}]
  assert diag["diag_links"][0]["label"] == "opencode_session.jsonl"
  (f,) = dashboard.deliverables(dashboard.trial_path(runs, row["rel"]))
  assert f["f"] == "filesystem/task/output/memo.md"
  assert dashboard.raw_file(runs, row["rel"], f["f"], "")[0] == b"# memo"
  try:
    dashboard.trial_path(runs, "h2/../../../etc")
  except ValueError:
    pass
  else:
    raise AssertionError("a rel outside the Harness² results must be refused")


def test_a_running_flattened_harness2_rollout_uses_the_canonical_run_id(tmp_path, monkeypatch):
  h2 = tmp_path / "harness2"
  monkeypatch.setattr(dashboard, "H2", h2)
  flat = _h2_rollout(h2, "ple-oc-agg1/seismic-diaphragm-shear/inv1", finished=False)
  assert flat.name == "ple-oc-agg1__seismic-diaphragm-shear__inv1"

  def docker_out(args, timeout=10):
    return "abc123\n" if args[-1] == "name=^h2-ple-ple-oc-agg1-seismic-diaphragm-shear-inv1$" else ""

  monkeypatch.setattr(dashboard, "docker_out", docker_out)
  runs = tmp_path / "runs"
  runs.mkdir()
  (row,) = dashboard.scan(runs)
  assert row["rel"] == "h2/ple-oc-agg1/seismic-diaphragm-shear/inv1"
  assert (row["status"], row["outcome"]) == ("running", "RUNNING") and "live" in row
  assert dashboard.trial_path(runs, row["rel"]) == flat


def test_a_running_harness2_rollout_streams_its_tool_calls_and_a_dead_one_is_stopped(tmp_path, monkeypatch):
  h2 = tmp_path / "harness2"
  monkeypatch.setattr(dashboard, "H2", h2)
  _h2_rollout(h2, "probe-1", finished=False)
  _h2_rollout(h2, "probe-2", finished=False)
  asked = []

  def docker_out(args, timeout=10):
    asked.append(args)
    return "abc123\n" if args[-1] == "name=^h2-ple-probe-1$" else ""

  monkeypatch.setattr(dashboard, "docker_out", docker_out)
  runs = tmp_path / "runs"
  runs.mkdir()
  rows = {r["attempt"]: r for r in dashboard.scan(runs)}
  live, dead = rows["probe-1"], rows["probe-2"]
  assert (live["status"], live["outcome"], live["run"]) == ("running", "RUNNING", "harness2/probe")
  assert [e["event"] for e in live["live"]["events"]] == ["log", "exec_start", "exec_end"]
  assert live["live"]["events"][1]["command"] == "python3 calc.py" and live["live"]["events"][2]["exit_code"] == 1
  assert (dead["status"], dead["outcome"]) == ("stopped", "STOPPED") and "live" not in dead


def test_h2_method_state_shows_pipeline_and_active_proposer(tmp_path, monkeypatch):
  h2 = tmp_path / "harness2"
  task = "seismic-diaphragm-shear"
  ctx = h2 / "runs" / "ple" / "adapt" / "ple-oc-agg1" / task / "context" / "inv1"
  ctx.mkdir(parents=True)
  (ctx / "task.md").write_text("task text")
  (h2 / ".env").write_text("HARNESS2_SOLVER_MODEL=ollama/solver\nHARNESS2_IMPROVER_MODEL=ollama/proposer\n")
  rollout = h2 / "runs" / "ple" / "results" / "oc" / f"ple-oc-agg1__{task}__base1"
  rollout.mkdir(parents=True)
  (rollout / "opencode_session.jsonl").write_text("")
  _write_json(rollout / "rollout.json", {"started_at": 100.0, "finished_at": 1900.0, "exit_code": 124,
                                          "artifacts_copied": []})
  (rollout / ".adapt_complete").write_text("")

  workspace = tmp_path / "prop-work"
  (workspace / "context").mkdir(parents=True)
  (workspace / "context" / "task.md").write_text("task text")
  (workspace / "MISSION.md").write_text("# YOUR DIMENSION: INVARIANT -- how the agent works")
  inspect = [{
      "Mounts": [{"Destination": "/work", "Source": str(workspace)}],
      "NetworkSettings": {"Networks": {"h2-ple-internal": {}}},
  }]
  stream = "\n".join(json.dumps(x) for x in [
      {"type": "step_start", "timestamp": 100000, "sessionID": "s", "part": {"type": "step-start"}},
      {"type": "step_finish", "timestamp": 160000, "sessionID": "s",
       "part": {"type": "step-finish", "tokens": {"input": 10, "cache": {"read": 2}, "output": 3}}},
  ])

  def fake_docker(args, timeout=10):
    if args[:2] == ["ps", "--format"]:
      return "h2-prop-active\n"
    if args[:1] == ["inspect"]:
      return json.dumps(inspect)
    if args[:1] == ["logs"]:
      return stream
    return ""

  monkeypatch.setattr(dashboard, "docker_out", fake_docker)
  state = dashboard.h2_method_state(h2)
  item = state["items"][0]
  stages = {(s["label"], s["kind"]): s["status"] for s in item["stages"]}
  assert stages[("base probe", "probe")] == "done"
  assert stages[("INV1 propose", "propose")] == "running"
  assert stages[("INV1 probe", "probe")] == "pending"
  assert stages[("select", "select")] == "pending"
  prop = item["active_proposers"][0]
  assert prop["stage"] == "inv1" and prop["isolated"] and prop["stats"]["blind_ok"]
  assert prop["calls"] == 1 and prop["tin"] == 12 and prop["tout"] == 3


def test_a_harness2_rollout_shows_the_harness_it_ran_with(tmp_path, monkeypatch):
  h2 = tmp_path / "harness2"
  monkeypatch.setattr(dashboard, "H2", h2)
  d = _h2_rollout(h2, "ple-oc-agg1/heat/inv1", finished=True)
  (d / "AGENTS.md").write_text("rules as installed")
  tree = h2 / "runs" / "ple" / "adapt" / "ple-oc-agg1" / "heat" / "harnesses" / "inv1"
  (tree / "skills" / "artifacts").mkdir(parents=True)
  (tree / "systemprompt.md").write_text("You are an engineer.")
  (tree / "skills" / "artifacts" / "SKILL.md").write_text("reserve every deliverable early")
  runs = tmp_path / "runs"
  runs.mkdir()
  rel = "h2/ple-oc-agg1/heat/inv1"
  labels = [x["label"] for x in dashboard.trial_diagnostics(runs, rel)["diag_links"]]
  assert labels[1:] == ["AGENTS.md (installed)", "harness/skills/artifacts/SKILL.md", "harness/systemprompt.md"]
  assert dashboard.diag_file(runs, rel, "harness", "harness/skills/artifacts/SKILL.md")[0] == b"reserve every deliverable early"
  for name in ("harness/../../../../../../etc/passwd", "../AGENTS.md"):
    try:
      dashboard.diag_file(runs, rel, "harness", name)
    except ValueError:
      pass
    else:
      raise AssertionError("only a listed harness file is served")
  # a base rollout (base1) ran the tree named base
  base = _h2_rollout(h2, "ple-oc-agg1/heat/base1", finished=True)
  (tree.parent / "base").mkdir()
  (tree.parent / "base" / "guardrails.md").write_text("g")
  assert list(dashboard.h2_trials.harness_files(base, h2)) == ["harness/guardrails.md"]


def test_a_harness2_call_is_timed_from_the_previous_step_to_its_reply():
  # timing step_start to step_finish gave deepseek 3783 tok/s: behind a buffering proxy step_start comes with the
  # whole reply, and the step then runs its tools
  lines = [{"type": "step_start", "timestamp": 0, "part": {}},
           {"type": "step_finish", "timestamp": 100, "part": {"tokens": {"output": 50}}},
           {"type": "step_start", "timestamp": 600, "part": {}},  # the first token; the reply streams until its tool
           {"type": "tool_use", "timestamp": 6100, "part": {"type": "tool", "tool": "shell",
                                                          "state": {"time": {"start": 2100, "end": 6100}}}},
           {"type": "step_finish", "timestamp": 9100, "part": {"tokens": {"output": 200, "reasoning": 100}}}]
  import tempfile
  with tempfile.TemporaryDirectory() as d:
    p = Path(d) / "s.jsonl"
    p.write_text("\n".join(json.dumps(x) for x in lines))
    s = dashboard.h2_trials.session(p)
  assert s["calls"] == 2 and s["step_secs"] == [2.0]  # the first call's start is not logged


def test_an_agy_run_is_a_trial_live_while_its_process_runs_and_graded_after(tmp_path, monkeypatch):
  d = tmp_path / "neon-solo-1" / "heat"
  (d / "empty" / ".agents").mkdir(parents=True)
  tool = {"step_type": "tool", "tool_name": "call_mcp_tool", "duration_seconds": 2.0}
  box = {"ToolName": "bash", "Arguments": {"command": "ls"}}
  steps = [{"step_type": "agent_response", "state": "ACTIVE", "text_delta": "Look first."},
           {"step_type": "agent_response", "state": "DONE", "duration_seconds": 5.0,
            "usage": {"input_tokens": 100, "output_tokens": 20, "cache_read_tokens": 900}},
           {**tool, "state": "ACTIVE", "tool_info": {"parameters": box}},
           {**tool, "state": "DONE", "tool_info": {"parameters": box, "output": "a\n[exit code 1]"}}]
  lines = [{"event": "init", "init": {"model": "gemini-4-neon-high"}}] + [{"step_update": s} for s in steps]
  (d / "stream.jsonl").write_text("\n".join(json.dumps(x) for x in lines) + '\n{"half')
  monkeypatch.setattr(dashboard, "H2", None)
  monkeypatch.setattr(dashboard.agy_trials, "alive", lambda p: p == d)
  [row] = dashboard.scan(tmp_path)
  assert (row["status"], row["model"], row["tin"], row["tcache"], row["usd"]) == (
      "running", "gemini-4-neon-high", 1000, 900, None)
  assert [e["event"] for e in row["live"]["events"]] == ["log", "exec_start", "exec_end"]
  assert row["funnel"]["exec_fail"] == 1

  (d / "result.json").write_text('{"model": "gemini-4-neon-high", "exit": 0, "minutes": 9.5}')
  (d / "verifier").mkdir()
  (d / "verifier" / "reward.txt").write_text("0.31")
  [row] = dashboard.scan(tmp_path)
  assert (row["status"], row["score"], row["elapsed_min"], "live" in row) == ("done", 0.31, 9.5, False)


@pytest.mark.parametrize("name, text", [("reward.txt", "{}"), ("reward.json", '{{"reward": {}}}')])
def test_a_round_shows_its_tasks_with_the_score_of_each_stage(tmp_path, monkeypatch, name, text):
  d = tmp_path / "round-1" / "heat" / "run"
  (d / "empty" / ".agents").mkdir(parents=True)
  (d / "stream.jsonl").write_text('{"event": "init"}\n')
  (d / "result.json").write_text('{"minutes": 9.5}')
  for stage, score in (("solve", "0.2"), ("review", "0.5")):
    v = d.parent / f"grade_{stage}" / "attempt1" / "jobs" / "dev" / "heat__x" / "verifier"
    v.mkdir(parents=True)
    (v / name).write_text(text.format(score))
  monkeypatch.setattr(dashboard, "H2", None)
  [row] = dashboard.scan(tmp_path)
  assert (row["run"], row["task"], row["score"]) == ("round-1", "heat", 0.5)
  assert "solve 0.200 → review 0.500" in row["outcome_detail"]


def test_a_graded_file_that_fails_a_gate_is_infeasible_not_a_missing_hand_in():
  for status, want in [("ERR_CLASH", "INFEASIBLE"), ("ERR_CONNECTIVITY", "INFEASIBLE"),
                       ("ERR_NO_SUBMISSION", "NO_SUBMISSION")]:
    outcome, detail, measured = dashboard.classify_outcome("done", 0.0, None, {"exec_status": status}, {}, 2.0, 0.5, 0)
    assert (outcome, detail, measured) == (want, status, True)
