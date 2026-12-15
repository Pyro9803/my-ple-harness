import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))

import evidence  # noqa: E402

SECRET = "sk-very-secret-value-123"
LOG = f"""harness: model gemini-3.8-flash, effort high, cap 2.0
harness: phase orient: spent $0.000 of $2.00; tokens in 0 (cached 0), out 0; 0 s elapsed
harness: bash {{"command": "echo {SECRET}"}}
exec {{"command": "ls"}} -> 'exit_code=0' (0.1s)
harness: SYMPTOM reply_cut [build]: 6000 output tokens
harness: round 1: verifier FAIL; spent $1.0 of $2.00; tokens in 10 (cached 0), out 5; 60 s elapsed
harness: === round 1 verifier report (1/1) ===
R1 | drift | 0.59 | 0.55 | 1.07 | yes | verify/drift.py
VERDICT: FAIL
harness: === notes (1/2) ===
## Deliv
harness: === notes (2/2) ===
erables
- output/a.json
read_file {{"path": "/tmp/harness/handover.md"}} -> 'error' (0.1s)
harness: done: spent $1.9 of $2.00; tokens in 10 (cached 0), out 5; 120 s elapsed
"""


def make_run(tmp):
  ple = tmp / "ple"
  run = ple / "runs" / "pleh-20990101-000000"
  trial = run / "attempt1" / "jobs" / "dev" / "t1__abc"
  for d in ("agent", "verifier", "deliverables"):
    (trial / d).mkdir(parents=True)
  (ple / "local.env").write_text(f"MODEL_PROXY_KEY={SECRET}\nSHORT=local\n")
  (trial / "agent" / "my-ple-harness.txt").write_text(LOG)
  (trial / "verifier" / "metrics.json").write_text('{"combined_score": 0.0, "exec_status": "ERR_NO_SUBMISSION"}')
  (trial / "verifier" / "test-stdout.txt").write_text("grading...\nno submission\n")
  (trial / "deliverables" / "final_message.md").write_text("Done with local tools.\n")
  (trial / "deliverables" / "capture.json").write_text('{"files": {}}')
  (trial / "result.json").write_text(json.dumps(
    {"config": {"agent": {"kwargs": {"deliverables": {"t1": ["/filesystem/out/submission.zip"]}}}}}))
  (run / "results.json").write_text(json.dumps({
    "model": "google-cloud/gemini-3.8-flash", "date": "2099-01-01T00:00:00Z", "model_base_url": None,
    "tasks": [{"id": "t1", "score": 0.0, "reward": 0.0, "status": "ok", "kind": "ok", "seconds": 120,
               "trial": "attempt1/jobs/dev/t1__abc", "tokens": {"input": 1000, "cache": 0, "output": 10}},
              {"id": "t2", "score": 0.0, "status": "not run", "kind": "not run", "trial": ""}]}))
  (run / "run_meta.json").write_text(json.dumps(
    {"label": "flash cap", "git_sha": "abc1234", "git_dirty": False, "env": {"COST_CAP_USD": "2", "HF_TOKEN": "x", "HANDOVER_TOKENS": "33000"}}))
  return ple, run


def snapshot(out):
  return {str(p.relative_to(out)): p.read_bytes() for p in sorted(out.rglob("*")) if p.is_file()}


def test_digest_has_outcome_timeline_and_no_secrets(tmp_path):
  ple, run = make_run(tmp_path)
  out = tmp_path / "evidence"
  vals = evidence.secrets(str(ple))
  evidence.write_run(str(run), str(out), vals)
  evidence.write_index(str(out), vals)

  md = (out / "runs" / run.name / "t1.md").read_text()
  assert "grader exec_status: ERR_NO_SUBMISSION" in md
  assert "symptoms: reply_cut" in md
  timeline = md.split("## Timeline")[1].split("## Last verifier report")[0]
  assert "cap 2.0" in timeline and "round 1: verifier FAIL" in timeline and "done: spent $1.9" in timeline
  assert "harness: bash" not in timeline
  assert "VERDICT: FAIL" in md.split("## Last verifier report")[1]
  assert "## Deliverables\n- output/a.json" in md.split("## Notes at the end")[1]
  assert "filesystem/out/submission.zip |  | MISSING" in md
  assert "never ran" in (out / "runs" / run.name / "t2.md").read_text()

  doc = json.loads((out / "runs" / run.name / "run.json").read_text())
  assert doc["label"] == "flash cap" and doc["env"]["HF_TOKEN"] == "<redacted>"
  assert doc["env"]["HANDOVER_TOKENS"] == "33000"
  assert doc["trials"][0]["symptoms"] == ["reply_cut"] and doc["trials"][0]["exec_status"] == "ERR_NO_SUBMISSION"
  index = (out / "INDEX.md").read_text()
  assert f"runs/{run.name}/t1.md" in index and "reply_cut" in index

  everything = b"".join(snapshot(out).values())
  assert SECRET.encode() not in everything
  assert b"local" in everything  # a short placeholder value is not redacted


def test_rerun_is_byte_identical(tmp_path):
  ple, run = make_run(tmp_path)
  out = tmp_path / "evidence"
  vals = evidence.secrets(str(ple))
  evidence.write_run(str(run), str(out), vals)
  evidence.write_index(str(out), vals)
  first = snapshot(out)
  evidence.write_run(str(run), str(out), vals)
  evidence.write_index(str(out), vals)
  assert snapshot(out) == first


def test_notes_and_grader_metrics_are_kept_whole_and_other_tools_folders_survive_a_rerun(tmp_path):
  ple, run = make_run(tmp_path)
  trial = run / "attempt1" / "jobs" / "dev" / "t1__abc"
  long_notes = "## Requirements\n" + "".join(f"| R{n} | limit {n} | HARD |\n" for n in range(1, 2000))
  log = (trial / "agent" / "my-ple-harness.txt").read_text()
  (trial / "agent" / "my-ple-harness.txt").write_text(
      log.replace("harness: === notes (1/2) ===\n## Deliv\n", f"harness: === notes (1/2) ===\n{long_notes}## Deliv\n"))
  failures = {f"H{n:02d}": "16.6 kA vs 16.5 kA" for n in range(300)}  # ~10 KB: which checks failed
  (trial / "verifier" / "metrics.json").write_text(json.dumps({"exec_status": "ok", "failures": failures}))
  out = tmp_path / "evidence"
  vals = evidence.secrets(str(ple))
  evidence.write_run(str(run), str(out), vals)
  dest = out / "runs" / run.name
  (dest / "live").mkdir()
  (dest / "live" / "t1.live.md").write_text("captured during the run")

  evidence.write_run(str(run), str(out), vals)
  notes = (dest / "t1.notes.md").read_text()
  assert "| R1999 | limit 1999 | HARD |" in notes and "| R1000 | limit 1000 | HARD |" in notes
  assert "## Deliverables\n- output/a.json" in notes
  assert '"H299": "16.6 kA vs 16.5 kA"' in (dest / "t1.md").read_text()
  assert (dest / "live" / "t1.live.md").read_text() == "captured during the run"
  assert json.loads((dest / "run.json").read_text())["trials"][0]["notes"] == "t1.notes.md"
  assert not (dest / "t2.notes.md").exists()


def test_timeline_thins_cost_lines_before_losing_a_round():
  control = []
  for r in range(1, 9):
    control += [f"harness: cost: spent ${r}.{k:03d} of $5.00; " + "x" * 200 for k in range(40)]
    control.append(f"harness: round {r}: verifier FAIL")
  out = evidence.timeline(control)
  assert sum(len(ln) + 1 for ln in out) <= evidence.BUDGET["timeline"] + 100
  assert all(f"harness: round {r}: verifier FAIL" in out for r in range(1, 9))
  assert "cost: lines dropped" in out[-1]


def test_two_machines_push_without_losing_a_run(tmp_path, monkeypatch):
  for k, v in {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
               "GIT_COMMITTER_EMAIL": "t@t"}.items():
    monkeypatch.setenv(k, v)
  remote = tmp_path / "remote.git"
  evidence.git("init", "-q", "--bare", str(remote), cwd=str(tmp_path))
  names = []
  for m in ("a", "b"):  # each machine has its own runs and its own orphan root
    ple, run = make_run(tmp_path / m)
    run = run.rename(run.with_name(f"pleh-2099010{len(names) + 1}-000000"))
    out = tmp_path / m / "evidence"
    out.mkdir()
    evidence.git("init", "-q", "-b", "evidence", cwd=str(out))
    evidence.git("remote", "add", "origin", str(remote), cwd=str(out))
    vals = evidence.secrets(str(ple))
    evidence.write_run(str(run), str(out), vals)
    evidence.write_index(str(out), vals)
    evidence.commit(str(out), f"evidence: {run.name}")
    evidence.push(str(out), vals)
    names.append(run.name)
  index = evidence.git("show", "evidence:INDEX.md", cwd=str(remote)).stdout
  files = evidence.git("ls-tree", "-r", "--name-only", "evidence", cwd=str(remote)).stdout
  assert all(f"runs/{n}/t1.md" in index and f"runs/{n}/run.json" in files for n in names)


def test_metered_model_behind_a_local_proxy_is_priced(tmp_path):
  ple, run = make_run(tmp_path)
  r = json.loads((run / "results.json").read_text())
  r.update(model="openai-compatible/deepseek-v4.1-flash", model_base_url="http://localhost:11435/v1")
  (run / "results.json").write_text(json.dumps(r))
  out = tmp_path / "evidence"
  evidence.write_run(str(run), str(out), [])
  # a PRICES-listed model behind a local proxy is priced even without MODEL_METERED
  assert json.loads((out / "runs" / run.name / "run.json").read_text())["cost_usd"] > 0
  meta = json.loads((run / "run_meta.json").read_text())
  meta["env"]["MODEL_METERED"] = "1"
  (run / "run_meta.json").write_text(json.dumps(meta))
  evidence.write_run(str(run), str(out), [])
  assert json.loads((out / "runs" / run.name / "run.json").read_text())["cost_usd"] > 0


def test_digest_outcome_shows_the_trial_exception(tmp_path):
  ple, run = make_run(tmp_path)
  res = run / "attempt1" / "jobs" / "dev" / "t1__abc" / "result.json"
  doc = json.loads(res.read_text())
  doc.update(started_at="2099-01-01T00:00:00Z", finished_at="2099-01-01T06:00:05Z", exception_info={
      "exception_type": "AgentTimeoutError", "exception_message": "agent ran past\nthe limit " + "x" * 400,
      "occurred_at": "2099-01-01T06:00:00Z"})
  res.write_text(json.dumps(doc))
  out = tmp_path / "evidence"
  evidence.write_run(str(run), str(out), evidence.secrets(str(ple)))
  outcome = (out / "runs" / run.name / "t1.md").read_text().split("## Outcome")[1].split("## Grader")[0]
  line = next(ln for ln in outcome.splitlines() if ln.startswith("- exception:"))
  assert line.startswith("- exception: AgentTimeoutError at 2099-01-01T06:00:00Z: agent ran past the limit x")
  assert len(line) < 400 and "x" * 300 not in line
  assert "started_at: 2099-01-01T00:00:00Z  finished_at: 2099-01-01T06:00:05Z" in outcome


def test_an_evidence_branch_already_checked_out_elsewhere_is_reused(tmp_path, monkeypatch):
  import subprocess
  repo = tmp_path / "repo"
  run = lambda *a, cwd=repo: subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True)
  repo.mkdir()
  run("init", "-q", "-b", "main")
  run("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "x")
  run("branch", "evidence")
  elsewhere = tmp_path / "elsewhere"
  run("worktree", "add", "-q", str(elsewhere), "evidence")
  monkeypatch.setattr(evidence.git, "__kwdefaults__", {"cwd": str(repo), "check": True})
  assert os.path.samefile(evidence.ensure_worktree(str(tmp_path / "repo-evidence")), elsewhere)
  assert not (tmp_path / "repo-evidence").exists()
