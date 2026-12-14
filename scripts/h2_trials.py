"""Harness² ple rollouts (harness2/benchmarks/ple.py) for the dashboard: one OpenCode session in a task image.

A rollout folder under `<harness2>/runs/ple/results/oc/` holds `opencode_session.jsonl` (OpenCode's `--format json`
stream), `rollout.json` (task and model, written at launch), `metrics.json` (written at the end), `artifacts/` (the
deliverables at their absolute paths) and `verifier/` (the task's checker, same files as a ple trial's).
"""

import json
import re
from pathlib import Path

SESSION = "opencode_session.jsonl"
PREFIX = "h2/"  # a dashboard `rel` under the Harness² results, not under ../ple/runs
CLIP = 1200


def results_root(h2: Path) -> Path:
  return h2 / "runs" / "ple" / "results" / "oc"


def rollouts(h2: Path | None) -> list[Path]:
  root = results_root(h2) if h2 else None
  return sorted(p.parent for p in root.rglob(SESSION)) if root and root.is_dir() else []


def container(run_id: str) -> str:
  """The rollout's container name, as ple.py's _launch names it."""
  return "h2-ple-" + re.sub(r"[^a-zA-Z0-9_.-]", "-", run_id)[-80:]


def run_id(d: Path, h2: Path) -> str:
  """namespace/task/label: the result folder may have it flattened with `__`, so the rollout's own files say it first."""
  return str(read_json(d / "metrics.json").get("run_id") or read_json(d / "rollout.json").get("run_id")
             or d.relative_to(results_root(h2)))


def harness_files(d: Path, h2: Path) -> dict[str, Path]:
  """The harness a rollout ran with, by display name: the AGENTS.md installed in its container, then every file of the
  harness tree it was built from (runs/ple/adapt/<namespace>/<task>/harnesses/<label>; `base1` ran `base`)."""
  out = {"AGENTS.md (installed)": d / "AGENTS.md"} if (d / "AGENTS.md").is_file() else {}
  try:
    ns, task, label = Path(run_id(d, h2)).parts[-3:]
  except ValueError:
    return out
  trees = h2 / "runs" / "ple" / "adapt" / ns / task / "harnesses"
  tree = next((t for t in (trees / label, trees / label.rstrip("0123456789")) if t.is_dir()), None)
  if tree:
    out |= {f"harness/{p.relative_to(tree)}": p for p in sorted(tree.rglob("*")) if p.is_file()}
  return out


def read_json(p: Path) -> dict:
  try:
    out = json.loads(p.read_text())
  except (OSError, ValueError):
    return {}
  return out if isinstance(out, dict) else {}


def task_of(d: Path, h2: Path) -> str:
  """metrics.json or rollout.json; a rollout from before rollout.json: the task whose instruction it was given."""
  for name in ("metrics.json", "rollout.json"):
    if task := read_json(d / name).get("task"):
      return task
  try:
    text = (d / "instruction.md").read_text()
  except OSError:
    return d.name
  for f in (h2 / "dependencies" / "ple-tasks").glob("*/instruction.md"):
    if f.read_text(errors="replace") == text:
      return f.parent.name
  return d.name


def solver_model(h2: Path) -> str:
  try:
    m = re.search(r"^HARNESS2_SOLVER_MODEL=(\S+)", (h2 / ".env").read_text(), re.M)
  except OSError:
    m = None
  return m.group(1) if m else "unknown"


def clip(text, limit=CLIP):
  text = str(text or "")
  return text if len(text) <= limit else text[:limit] + f"...[{len(text) - limit} chars cut]"


def session_text(text: str) -> dict:
  """Totals, step lengths, live-card events and trace events from one OpenCode stream."""
  start = last = None
  tin = tcache = tout = 0
  step_secs, live, trace = [], [], []
  exec_total = exec_fail = 0
  step = {"t": None, "tools": [], "text": [], "asked": None}
  finished = None
  lines = text.splitlines()
  for line in lines:
    try:
      e = json.loads(line)
    except ValueError:
      continue  # the line OpenCode is writing
    ts, part = e.get("timestamp"), e.get("part") or {}
    if not isinstance(ts, (int, float)):
      continue
    start = ts if start is None else start
    last = max(last or ts, ts)
    t = round((ts - start) / 1000, 1)
    kind = e.get("type")
    if kind == "step_start":
      # a call runs from the previous step_finish until its reply is done: when its first tool starts, else when its
      # text ends. step_start alone is not it: OpenCode writes it at the first token, which comes with the whole reply
      # behind a buffering proxy (the first call's start is not logged)
      step = {"t": t, "tools": [], "text": [], "asked": finished, "done": None}
    elif kind == "text":
      end = (part.get("time") or {}).get("end")
      if isinstance(end, (int, float)) and step.get("done") is None:
        step["text_end"] = max(step.get("text_end") or 0, round((end - start) / 1000, 1))
      said = str(part.get("text") or "")
      step["text"].append(said)
      live.append({"event": "log", "elapsed": t, "text": clip(said, 2000)})
    elif kind == "tool_use":
      tool, state = str(part.get("tool") or "tool"), part.get("state") or {}
      args = state.get("input") or {}
      times = state.get("time") or {}
      began = round((times.get("start", ts) - start) / 1000, 1)
      step["done"] = began if step.get("done") is None else min(step["done"], began)
      step["tools"].append(tool)
      if tool in ("shell", "bash"):
        exit_code = ((state.get("metadata") or {}).get("metadata") or {}).get("exit")
        exec_total += 1
        exec_fail += exit_code not in (0, None) or state.get("status") == "error"
        live.append({"event": "exec_start", "elapsed": began, "command": clip(args.get("command"), 600)})
        live.append({"event": "exec_end", "elapsed": t, "exit_code": exit_code,
                     "output": clip(state.get("output") or state.get("error"))})
      elif tool in ("read", "write", "edit"):
        live.append({"event": "read_end" if tool == "read" else "write_end", "elapsed": t,
                     "path": args.get("filePath") or args.get("path") or "", "error": state.get("error")})
      else:
        live.append({"event": "log", "elapsed": t, "text": clip(f"{tool} {json.dumps(args)}", 600)})
    elif kind == "step_finish":
      tok = part.get("tokens") or {}
      cache = (tok.get("cache") or {}).get("read") or 0
      out = (tok.get("output") or 0) + (tok.get("reasoning") or 0)
      tin, tcache, tout = tin + (tok.get("input") or 0) + cache, tcache + cache, tout + out
      done = step.get("done") if step.get("done") is not None else step.get("text_end", t)
      secs = round(done - step["asked"], 1) if step["t"] is not None and step.get("asked") is not None else None
      if secs is not None:
        step_secs.append(secs)
      finished = t
      trace.append({"event": "call", "t": step["asked"] if secs is not None else (t if step["t"] is None else step["t"]),
                    "phase": "opencode",
                    "seconds": secs, "output_tokens": out, "tools": step["tools"],
                    "text": " ".join(step["text"])[:800]})
  if trace:
    trace.insert(0, {"event": "phase_start", "t": 0.0, "phase": "opencode"})
    trace.append({"event": "last_seen", "t": round((last - start) / 1000, 1), "phase": "opencode"})
  return {"start": start, "last": last, "tin": tin, "tcache": tcache, "tout": tout, "step_secs": step_secs,
          "calls": sum(e["event"] == "call" for e in trace),
          "live": live[-400:], "trace": trace, "exec_total": exec_total, "exec_fail": exec_fail}


def session(path: Path) -> dict:
  try:
    text = path.read_text(errors="replace")
  except OSError:
    text = ""
  return session_text(text)


def files(d: Path) -> list[Path]:
  root = d / "artifacts"
  return sorted(p for p in root.rglob("*") if p.is_file() and p.name != ".keep") if root.is_dir() else []
