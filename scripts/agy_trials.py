"""Runs of scripts/agy_solo.py (Google's Antigravity CLI on one task, no pleh) for the dashboard.

A trial is `<runs>/<run>/<task>/` with `stream.jsonl` (agy's stream-json) and, once it has ended, `result.json`,
`artifacts/` (the deliverables) and `verifier/` (the task's checker). Under scripts/agy_round.py the trial is
`<runs>/<round>/<task>/run/` and each stage is graded beside it, in `grade_<stage>/`. Events carry durations but no clock, so the
trace adds them up from the start.
"""

import json
from pathlib import Path

from h2_trials import clip, read_json

SESSION = "stream.jsonl"


def trials(runs: Path) -> list[Path]:
  found = [p.parent.parent for pattern in ("*/*/empty/.agents", "*/*/run/empty/.agents") for p in runs.glob(pattern)]
  found += runs.glob("*/*/run")  # a check-only run (--after-solve) has no empty/ of its own
  return sorted({d for d in found if (d / SESSION).is_file()})


def task_dir(d: Path) -> Path:
  return d.parent if d.name == "run" else d


def grader_score(verifier: Path) -> float | None:
  """The score a task's checker wrote: some tasks write reward.txt, others reward.json."""
  try:
    return float((verifier / "reward.txt").read_text())
  except (OSError, ValueError):
    score = read_json(verifier / "reward.json").get("reward")
    return None if score is None else float(score)


def stage_scores(d: Path) -> dict:
  """{stage: (score, the folder that holds the stage's verifier/)} of a round's trial, in the order of the stages."""
  found = {}
  for stage in ("solve", "audit", "check", "fix", "review", "last"):
    for verifier in (d.parent / f"grade_{stage}").glob("attempt*/jobs/*/*/verifier") if d.name == "run" else ():
      score = grader_score(verifier)
      if score is not None:
        found[stage] = (score, verifier.parent)
  return found


def alive(d: Path) -> bool:
  for f in Path("/proc").glob("[0-9]*/cmdline"):
    try:
      args = f.read_bytes().decode("utf-8", "replace").split("\0")
    except OSError:
      continue
    if any(a.endswith("agy_solo.py") for a in args) and str(d) in args:
      return True
  return False


def session(path: Path) -> dict:
  """The same dict as h2_trials.session, from agy's stream; `model` is the one agy reports."""
  # agy's settings folder, written as the run began: empty/ itself changes when a later check-only run borrows it
  marker = next(m for m in (path.parent / "empty" / ".agents", path.parent / "agents_used", path.parent / "stderr.txt") if m.exists())
  start = marker.stat().st_mtime
  model = ""
  tin = tcache = tout = exec_total = exec_fail = 0
  t, step_secs, live, trace, text = 0.0, [], [], [], []
  for line in path.read_text(errors="replace").splitlines():
    try:
      e = json.loads(line)
    except ValueError:
      continue  # the line agy is writing
    model = (e.get("init") or {}).get("model") or model
    s = e.get("step_update") or {}
    kind, state, secs = s.get("step_type"), s.get("state"), s.get("duration_seconds") or 0.0
    if kind == "agent_response":
      text.append(s.get("text_delta") or "")
      if state == "DONE":
        u, said = s.get("usage") or {}, "".join(text).strip()
        cache, out = u.get("cache_read_tokens") or 0, u.get("output_tokens") or 0
        tin, tcache, tout = tin + (u.get("input_tokens") or 0) + cache, tcache + cache, tout + out
        step_secs.append(round(secs, 1))
        trace.append({"event": "call", "t": round(t, 1), "phase": "agy", "seconds": round(secs, 1),
                      "output_tokens": out, "tools": [], "text": said[:800]})
        t, text = t + secs, []
        if said:
          live.append({"event": "log", "elapsed": round(t, 1), "text": clip(said, 2000)})
    elif kind == "tool" and state in ("DONE", "ERROR"):
      info = s.get("tool_info") or {}
      args = info.get("parameters") or {}
      name, args = args.get("ToolName") or s.get("tool_name"), args.get("Arguments") or args
      output = str(info.get("output") or (info.get("error") or {}).get("message") or "")
      if trace:
        trace[-1]["tools"].append(name)
      if name == "bash":
        tail = output.rstrip().rsplit("[exit code ", 1)
        code = tail[1].rstrip("]") if len(tail) == 2 else "0" if state == "DONE" else "error"
        exec_total, exec_fail = exec_total + 1, exec_fail + (code != "0")
        live.append({"event": "exec_start", "elapsed": round(t, 1), "command": clip(args.get("command"), 600)})
        live.append({"event": "exec_end", "elapsed": round(t + secs, 1), "exit_code": code, "output": clip(output)})
      else:
        live.append({"event": "log", "elapsed": round(t + secs, 1), "text": clip(f"{name} {json.dumps(args)}", 600)})
      t += secs
  if trace:
    trace.insert(0, {"event": "phase_start", "t": 0.0, "phase": "agy"})
    trace.append({"event": "last_seen", "t": round(t, 1), "phase": "agy"})
  return {"start": start * 1000, "last": path.stat().st_mtime * 1000, "model": model, "tin": tin, "tcache": tcache,
          "tout": tout, "step_secs": step_secs, "live": live[-400:], "trace": trace, "exec_total": exec_total,
          "exec_fail": exec_fail}


def result(d: Path) -> dict:
  return read_json(d / "result.json")
