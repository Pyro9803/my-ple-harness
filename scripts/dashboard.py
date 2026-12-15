"""Browser benchmark dashboard of every dev-run trial, grouped by Harness x Model.

Usage: python3 scripts/dashboard.py [--runs ../ple/runs] [--port 8091]
Finished trials take tokens from result.json and score decomposition from
verifier/{metrics,client_metrics,paper_score,grade.failed}.json. Regrade
replay attempts are merged onto their parent trial. Running trials take live
calls/latency from the egress proxy container and live spend/tokens from
/tmp/pleh-usage.json inside the serve container.
"""

import argparse
import csv
import datetime as dt
import html
import io
import json
import os
import re
import subprocess
import sys
import zipfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, urlparse

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pleh.loop.budget import cost_usd, has_listed_price, is_local_url  # noqa: E402
import trace_events  # noqa: E402  (scripts/, next to this file)
import h2_trials  # noqa: E402
import agy_trials  # noqa: E402
from record_round import pair  # noqa: E402

H2: Path | None = None  # a Harness² checkout whose ple rollouts are shown too (--h2)

LIVE = re.compile(
    r"(?:cost|done): spent \$([\d.]+)(?: of \$([\d.]+))?;"
    r" tokens in ([\d,]+) \(cached ([\d,]+)\), out ([\d,]+)")
PHASE = re.compile(
    r"harness: (round \d+: verifier \w+|deliverables missing|handover|"
    r"snapshot|restored|rescue:|final check: verifier \w+|done:|phase [^:]+|stopped early)")
HEADER_RE = re.compile(
    r"harness: model ([^,\n]+), effort ([^,\n]+), cap ([\d.]+)")
VERIFIER_RES_RE = re.compile(
    r"harness: (?:round \d+|final check): verifier (\w+)")
EXEC_CODE_RE = re.compile(r"^exec \{.*?\} -> 'exit_code=(-?\d+)", re.M)
NOTES_READ_RE = re.compile(
    r'^read_file \{"path": "/tmp/harness/notes\.md"\} -> \'([^\n]+)', re.M)
NOTE_NUM_RE = re.compile(r"(\w+)=([\d.]+|True|False)")
RUN_ID_RE = re.compile(r"\b((?:pleh|my-ple-harness)-\d{8}-\d{6})\b")
REPORT_HDR_RE = re.compile(
    r"^harness: === ((?:round \d+|final check) verifier report) \((\d+)/(\d+)\) ===\s*$")
LOG_BOUNDARY_RE = re.compile(
    r"^(?:harness:|exec \{|read_file \{|write_file \{|done after |serve status=|\{\"type\":)")

# Small mtime-keyed cache so repeated refreshes don't re-parse completed logs.
_PARSE_CACHE: dict[tuple, object] = {}


def read_json(p: Path):
  try:
    return json.loads(p.read_text())
  except (OSError, ValueError):
    return None


def _cached(path: Path, tag: str, fn):
  try:
    st = path.stat()
  except OSError:
    return None
  key = (tag, str(path), st.st_mtime_ns, st.st_size)
  if key not in _PARSE_CACHE:
    if len(_PARSE_CACHE) > 2000:
      _PARSE_CACHE.clear()
    _PARSE_CACHE[key] = fn(path)
  return _PARSE_CACHE[key]


def when(text):
  if not text:
    return None
  try:
    t = dt.datetime.fromisoformat(text.replace("Z", "+00:00"))
  except ValueError:
    return None
  return t.astimezone()  # naive or UTC: show local time


def percentile(vals, q):
  if not vals:
    return None
  s = sorted(vals)
  idx = min(len(s) - 1, max(0, int(round(q * (len(s) - 1)))))
  return s[idx]


def egress_calls(text):
  """Returns (start, total_calls, ok_secs, fail_calls) from an egress proxy log.

  Each model request emits an "allowed" line then a "closed" line. Failed/dropped
  calls have bytes_down == 0 and are excluded from ok_secs so throughput and
  latency aren't distorted by dead connections.
  """
  start, calls, opened, ok_secs, fail_calls = None, 0, None, [], 0
  for line in text.splitlines():
    kind = next((k for k in ("allowed", "closed", "start") if f'"kind": "{k}"' in line), None)
    if kind is None or (kind == "start" and start is not None):
      continue
    try:
      rec = json.loads(line)
      t = rec["t"]
    except (ValueError, KeyError, TypeError):
      continue
    if kind == "start":
      start = t
    elif kind == "allowed":
      calls, opened = calls + 1, t
    elif opened is not None:
      dur = max(0.0, t - opened)
      if rec.get("bytes_down", 1) == 0:
        fail_calls += 1
      else:
        ok_secs.append(dur)
      opened = None
  return start, calls, ok_secs, fail_calls


def docker_out(args, timeout=10):
  try:
    p = subprocess.run(["docker"] + args, capture_output=True, text=True, timeout=timeout)
    return p.stdout if p.returncode == 0 else ""
  except (OSError, subprocess.TimeoutExpired):
    return ""


def live_events(serve):
  raw = docker_out(["exec", serve, "tail", "-c", "600000", "/tmp/pleh-live.jsonl"])
  events = []
  for line in raw.splitlines():
    try:
      event = json.loads(line)
    except ValueError:
      continue
    if isinstance(event, dict) and event.get("event"):
      events.append(event)
  return events[-400:]  # ~4 events per tool call (echo, start, end, usage); about 100 calls of history


def live_trace(serve):
  """The trace events of a running trial, from its serve container: the evaluator writes the log only at the end."""
  raw = docker_out(["exec", serve, "grep", "-F", '"text":"EVENT ', "/tmp/pleh-live.jsonl"], timeout=20)
  texts = []
  for line in raw.splitlines():
    try:
      texts.append(str(json.loads(line).get("text", "")))
    except ValueError:
      continue
  return trace_events.events("\n".join(texts))


def legacy_workspace_snapshot(env):
  if not env:
    return {}
  out = docker_out([
      "exec", env, "sh", "-c",
      "find /filesystem -path '*/output/*' -type f ! -name .keep -printf 'output %p %s\\n' 2>/dev/null; "
      "find /tmp/harness -maxdepth 1 -type f -printf 'harness %f %s\\n' 2>/dev/null; "
      "find /tmp/harness/build -maxdepth 1 -type f -printf 'build %f %s\\n' 2>/dev/null; "
      "find /tmp/harness/verify -maxdepth 1 -type f -printf 'verify %f %s\\n' 2>/dev/null",
  ])
  files = {"output": [], "harness": [], "build": [], "verify": []}
  for line in out.splitlines():
    kind, rest = line.split(" ", 1) if " " in line else ("", "")
    if kind in files and rest.rsplit(" ", 1)[-1].isdigit():
      path, size = rest.rsplit(" ", 1)
      files[kind].append({"path": path, "bytes": int(size)})
  return files


def live_egress():
  names = docker_out(["ps", "--format", "{{.Names}}", "--filter", "name=plebench-egress-"]).split()
  out = []
  for n in names:
    text = docker_out(["logs", n])
    start, calls, ok_secs, fail_calls = egress_calls(text)
    if start is None:
      continue
    serve = n.replace("-egress-", "-serve-")
    try:
      raw = docker_out(["exec", serve, "cat", "/tmp/pleh-usage.json"])
      usage = json.loads(raw) if raw else None
    except ValueError:
      usage = None
    run_id = docker_out(["inspect", serve, "--format", '{{index .Config.Labels "plebench.run"}}']).strip()
    # run_meta.json, which _is_local_trial reads, is written only once the run ends
    metered = docker_out(["exec", serve, "printenv", "MODEL_METERED"]).strip() == "1"
    out.append({
        "start": start, "calls": calls, "usage": usage, "ok_secs": ok_secs, "metered": metered,
        "fail_calls": fail_calls, "serve": serve, "run_id": run_id, "events": live_events(serve),
    })
  return out


def parse_experiments_labels(exp_path: Path):
  """Reads EXPERIMENTS.md to map run folder IDs to human labels for historical runs."""
  labels = {}
  if not exp_path.is_file():
    return labels
  try:
    lines = exp_path.read_text(errors="replace").splitlines()
  except OSError:
    return labels
  for line in lines:
    if not line.startswith("|"):
      continue
    parts = [c.strip() for c in line.strip("|").split("|")]
    if len(parts) < 6:
      continue
    ver, _, _, _, _, status = parts[:6]
    m = RUN_ID_RE.search(status)
    if m and ver and ver != "Version":
      labels[m.group(1)] = ver
  return labels


def load_run_info(runs: Path, exp_labels: dict[str, str]):
  """Per-run metadata from run_meta.json, results.json, and EXPERIMENTS.md."""
  info = {}
  if not runs.is_dir():
    return info
  for d in runs.iterdir():
    if not d.is_dir() or d.name.startswith("_"):
      continue
    meta = read_json(d / "run_meta.json") or {}
    res = read_json(d / "results.json") or {}
    label = meta.get("label") or exp_labels.get(d.name) or ""
    if not label and d.name.startswith("my-ple-harness-"):
      label = "baseline"
    tasks_res = {t["id"]: t for t in (res.get("tasks") or []) if isinstance(t, dict) and "id" in t}
    info[d.name] = {
        "label": label,
        "git_sha": meta.get("git_sha") or "",
        "git_dirty": bool(meta.get("git_dirty")),
        "env": meta.get("env") or {},
        "model_base_url": res.get("model_base_url") or "",
        "tasks_res": tasks_res,
    }
  return info


def _parse_log_text(path: Path):
  try:
    text = path.read_text(errors="replace")
  except OSError:
    return {}
  hdr = HEADER_RE.search(text)
  effort = hdr.group(2).strip() if hdr else ""
  cap_usd = None
  if hdr:
    try:
      c = float(hdr.group(3))
      cap_usd = c if c > 0 else None
    except ValueError:
      pass
  phases = PHASE.findall(text)
  live_matches = LIVE.findall(text)
  live = None
  if live_matches:
    m = live_matches[-1]
    live = {
        "usd": float(m[0]),
        "tin": int(m[2].replace(",", "")),
        "tcache": int(m[3].replace(",", "")),
        "tout": int(m[4].replace(",", "")),
    }
  verdicts = VERIFIER_RES_RE.findall(text)
  exec_codes = EXEC_CODE_RE.findall(text)
  exec_total = len(exec_codes)
  exec_fail = sum(1 for c in exec_codes if c != "0")
  notes_read = NOTES_READ_RE.search(text)
  orient_notes = (not notes_read.group(1).startswith("error:")) if notes_read else None
  return {
      "effort": effort,
      "cap_usd": cap_usd,
      "phase": phases[-1] if phases else "",
      "live": live,
      "verify_pass": sum(1 for v in verdicts if v.upper() == "PASS"),
      "verify_fail": sum(1 for v in verdicts if v.upper() == "FAIL"),
      "handovers": len(re.findall(r"harness: handover", text)),
      "snapshots": len(re.findall(r"harness: snapshot:", text)),
      "restores": len(re.findall(r"harness: restored best snapshot:", text)),
      "rescue": len(re.findall(r"harness: rescue:", text)),
      "symptoms": sorted(set(re.findall(r"harness: SYMPTOM (\w+)", text))),
      "money_hard_cap": "harness: money cap reached" in text,
      "retries": len(re.findall(r"harness: model call failed", text)),
      "orient_notes": orient_notes,
      "exec_total": exec_total,
      "exec_fail": exec_fail,
      "tool_fail_pct": round(100.0 * exec_fail / exec_total, 1) if exec_total else None,
  }


def extract_verifier_reports(log_path: Path):
  """Extracts verifier report chunks from agent/*.txt for the /trial diagnostics view."""
  if not log_path or not log_path.is_file():
    return []
  try:
    lines = log_path.read_text(errors="replace").splitlines()
  except OSError:
    return []
  reports, cur_title, cur_buf = [], None, []
  by_title = {}

  def flush():
    nonlocal cur_title, cur_buf
    if cur_title is not None:
      body = "\n".join(cur_buf).strip()
      if cur_title in by_title:
        by_title[cur_title]["text"] += "\n" + body
      else:
        item = {"title": cur_title, "text": body}
        by_title[cur_title] = item
        reports.append(item)
    cur_title, cur_buf = None, []

  for line in lines:
    m = REPORT_HDR_RE.match(line)
    if m:
      flush()
      cur_title = m.group(1)
      continue
    if cur_title is not None:
      if LOG_BOUNDARY_RE.match(line):
        flush()
      else:
        cur_buf.append(line)
  flush()
  for rep in reports:
    m_v = re.findall(r"VERDICT\s*[:\-]\s*(PASS|FAIL)", rep["text"], re.I)
    rep["verdict"] = m_v[-1].upper() if m_v else "FAIL"
  return reports


def summarize_grader_error(msg: str) -> str:
  if not msg:
    return ""
  s = str(msg)
  if "429" in s or "Quota exceeded" in s or "RateLimitError" in s:
    return "judge 429 quota"
  if "judge_status='unavailable'" in s or "did not answer" in s:
    return "judge unavailable"
  return s.splitlines()[0][:90]


def parse_verifier(trial: Path, include_details=False):
  """Reads verifier/{metrics,client_metrics,paper_score,grade.failed}.json."""
  vdir = trial / "verifier"
  if not vdir.is_dir():
    return {}
  metrics = read_json(vdir / "metrics.json")
  client = read_json(vdir / "client_metrics.json")
  paper = read_json(vdir / "paper_score.json")
  failed = read_json(vdir / "grade.failed.json")

  partial = False
  src = metrics or client or {}
  if not src and isinstance(failed, dict) and isinstance(failed.get("metrics"), dict):
    src = failed["metrics"]
    partial = True

  note = (paper or {}).get("note") or ""
  note_kv = {}
  for k, val in NOTE_NUM_RE.findall(note):
    if val in ("True", "False"):
      note_kv[k] = val == "True"
    else:
      try:
        note_kv[k] = float(val)
      except ValueError:
        pass

  reg = src.get("register") if isinstance(src.get("register"), dict) else {}

  def first_num(*vals):
    for x in vals:
      if isinstance(x, (int, float)) and not isinstance(x, bool):
        return float(x)
    return None

  parse_ok = src.get("parse_ok")
  if parse_ok is None and isinstance(client, dict):
    parse_ok = client.get("parse_ok")
  parse_errors = src.get("parse_errors") or (client or {}).get("parse_errors") or []
  if not isinstance(parse_errors, list):
    parse_errors = [str(parse_errors)]

  exec_status = src.get("exec_status") or (client or {}).get("exec_status") or ""
  mean_p = first_num(src.get("mean_p"))
  hard_rate = first_num(src.get("hard_pass_rate"), src.get("hard_rate"))
  mean_h = first_num(note_kv.get("mean_h"), hard_rate)
  min_h = first_num(note_kv.get("min_h"))
  feasible_all = src.get("feasible_all_scenarios")
  if feasible_all is None and "feasible_all" in note_kv:
    feasible_all = note_kv["feasible_all"]
  if feasible_all is None and hard_rate is not None:
    feasible_all = hard_rate >= 1.0

  o_raw = first_num(src.get("objective_raw"), note_kv.get("O_raw"), src.get("mean_objective_prime"),
                    src.get("mean_objective"))
  o_paid = first_num(src.get("objective_paid"), note_kv.get("paid"), src.get("mean_gated_objective"))

  reg_recall_hard = first_num(reg.get("recall_hard"), src.get("register_recall_hard"))
  reg_recall_all = first_num(reg.get("recall_all"), src.get("register_recall_all"))
  reg_precision = first_num(reg.get("precision"), src.get("register_precision"))
  reg_wrong = reg.get("wrong_rows")
  if reg_wrong is None:
    reg_wrong = src.get("register_bad_rows")
  reg_wrong = int(reg_wrong) if isinstance(reg_wrong, (int, float)) else None

  installed_cost = first_num(src.get("installed_cost"), src.get("package_total_usd"))
  bound = first_num(src.get("bound"), src.get("certified_bound_usd"))
  grader_failed = summarize_grader_error((failed or {}).get("grader_failed") or "")

  out = {
      "partial": partial,
      "parse_ok": parse_ok,
      "parse_errors": [str(e) for e in parse_errors[:10]],
      "exec_status": exec_status,
      "mean_p": mean_p,
      "mean_h": mean_h,
      "min_h": min_h,
      "hard_rate": hard_rate,
      "feasible_all": feasible_all,
      "o_raw": o_raw,
      "o_paid": o_paid,
      "reg_recall_hard": reg_recall_hard,
      "reg_recall_all": reg_recall_all,
      "reg_precision": reg_precision,
      "reg_wrong_rows": reg_wrong,
      "installed_cost": installed_cost,
      "bound": bound,
      "grader_failed": grader_failed,
      "grader_failed_full": str((failed or {}).get("grader_failed") or "")[:600],
      "paper_note": note,
  }
  if include_details:
    scenarios = {}
    if isinstance(src.get("scenarios"), dict):
      for sid, sdata in src["scenarios"].items():
        if isinstance(sdata, dict):
          scenarios[sid] = {
              "p": sdata.get("p"),
              "failed": list(sdata.get("failed") or []),
              "unregistered": list(sdata.get("unregistered") or []),
          }
    out["scenarios"] = scenarios
    out["per_item"] = src.get("per_item") if isinstance(src.get("per_item"), dict) else {}
    out["register_rows_filed"] = reg.get("rows_filed") or src.get("register_rows")
    out["register_matched_count"] = len(reg.get("matched") or []) if "matched" in reg else None
    out["cost_parts"] = src.get("cost_parts") if isinstance(src.get("cost_parts"), dict) else {}
  return out


def classify_outcome(status, score, exc_type, v, funnel, cap_usd, usd, regrade_count):
  """Returns (outcome, outcome_detail, measured)."""
  if status == "running":
    return "RUNNING", "", False

  if v.get("grader_failed") or exc_type == "RewardFileNotFoundError":
    parts = [v.get("grader_failed") or "grader failed"]
    if regrade_count:
      parts.append(f"{regrade_count} regrade{'s' if regrade_count > 1 else ''}")
    if v.get("partial") and v.get("mean_p") is not None:
      parts.append(f"partial p={v['mean_p']:.2f}")
    return "GRADER_FAIL", " · ".join(parts), False

  if exc_type == "CancelledError":
    return "CANCELLED", "CancelledError", False

  if exc_type:
    return "ERROR", exc_type, False

  soft_capped = bool(funnel.get("money_hard_cap")) or (
      cap_usd is not None and usd is not None and usd >= cap_usd * 0.85)

  exec_st = v.get("exec_status") or ""
  if exec_st and exec_st.lower() != "ok":
    detail = f"cap ${cap_usd:g} · {exec_st}" if soft_capped and cap_usd else exec_st
    # only a missing hand-in is NO_SUBMISSION; ERR_CLASH, ERR_CONNECTIVITY ... grade a file that failed a gate
    return ("NO_SUBMISSION" if "NO_SUBMISSION" in exec_st.upper() else "INFEASIBLE"), detail, True

  if v.get("parse_ok") is False:
    err = (v.get("parse_errors") or ["parse_ok=false"])[0]
    return "PARSE_ERR", err[:110], True

  if score is not None:
    if v.get("feasible_all") is True or ((v.get("o_paid") or 0) > 0):
      return "FEASIBLE", v.get("paper_note") or "", True
    if v.get("parse_ok") is True and v.get("feasible_all") is False:
      bits = []
      if v.get("mean_h") is not None:
        bits.append(f"h={v['mean_h']:.2f}")
      if v.get("o_raw") is not None:
        bits.append(f"O_raw={v['o_raw']:.2f}")
      if soft_capped and cap_usd:
        bits.append(f"cap ${cap_usd:g}")
      return "INFEASIBLE", " · ".join(bits) or v.get("paper_note") or "", True
    detail = f"cap ${cap_usd:g}" if soft_capped and cap_usd else (v.get("paper_note") or "")
    return "DONE", detail, True

  return "ERROR", status, False


def _is_local_trial(cfg, run_meta, model_full):
  kwargs = ((cfg.get("agent") or {}).get("kwargs") or {})
  # only submission.yaml env: reaches the serve container and Budget; --env-file does not
  if (run_meta.get("env") or {}).get("MODEL_METERED") == "1":
    return False
  if has_listed_price(model_full):
    return False
  if is_local_url(run_meta.get("model_base_url") or ""):
    return True
  exc = kwargs.get("exceptions") or []
  if any(is_local_url(e) for e in exc):
    return True
  name = model_full.lower().split("/", 1)[-1]
  return ":" in name


def _apply_derived(r, ok_secs):
  """Computes latency, throughput, cache %, and avg token/call metrics."""
  tin, tcache, tout, calls = r["tin"], r["tcache"], r["tout"], r["calls"]
  r["cache_pct"] = round(100.0 * tcache / tin, 1) if tin and tcache is not None else None
  r["avg_ctx_tok"] = int(round(tin / calls)) if tin and calls else None
  r["avg_out_tok"] = int(round(tout / calls)) if tout and calls else None
  if ok_secs:
    total_s = sum(ok_secs)
    r["tok_per_s"] = round(tout / total_s, 1) if tout and total_s > 0 else None
    r["p50_sec"] = round(percentile(ok_secs, 0.50), 1)
    r["p95_sec"] = round(percentile(ok_secs, 0.95), 1)
    r["max_sec"] = round(max(ok_secs), 1)
    r["model_time_min"] = round(total_s / 60.0, 1)
  else:
    r["tok_per_s"] = r["p50_sec"] = r["p95_sec"] = r["max_sec"] = r["model_time_min"] = None
  r["_ok_secs_sum"] = sum(ok_secs) if ok_secs else 0.0
  r["_ok_secs_count"] = len(ok_secs) if ok_secs else 0


def trial_row(trial: Path, runs: Path, run_info: dict):
  res = read_json(trial / "result.json") or {}
  cfg = read_json(trial / "config.json") or {}
  rel_path = trial.relative_to(runs)
  parts = rel_path.parts
  run_name = parts[0]
  attempt_dir = parts[1] if len(parts) > 1 else "attempt1"
  task = trial.name.split("__")[0]
  rmeta = run_info.get(run_name) or {}

  model_full = (cfg.get("agent") or {}).get("model_name") or "gemini-3.8-flash"
  model_short = model_full.split("/", 1)[-1]
  is_local = _is_local_trial(cfg, rmeta, model_full)

  image = ((cfg.get("agent") or {}).get("kwargs") or {}).get("image") or ""
  harness_hash = image.split(":", 1)[1][:8] if ":" in image else ""
  run_label = rmeta.get("label") or harness_hash or run_name

  started = when(res.get("started_at")) or dt.datetime.fromtimestamp(
      trial.stat().st_ctime).astimezone()
  finished = when(res.get("finished_at"))
  end = finished or dt.datetime.now().astimezone()

  logs = sorted((trial / "agent").glob("*.txt"))
  log = logs[0] if logs else None
  log_info = (_cached(log, "log", _parse_log_text) if log else None) or {}

  ar = res.get("agent_result") or {}
  if ar.get("n_input_tokens") is not None:
    tin = ar["n_input_tokens"]
    tcache = ar.get("n_cache_tokens") or 0
    tout = ar.get("n_output_tokens") or 0
    usd = cost_usd(model_full, tin, tout, tcache, local=is_local)
    source = "final"
  elif log_info.get("live"):
    lv = log_info["live"]
    tin, tcache, tout = lv["tin"], lv["tcache"], lv["tout"]
    # reprice from tokens: the in-container Budget may have run with local=free
    usd = 0.0 if is_local else max(
        lv["usd"], cost_usd(model_full, tin or 0, tout or 0, tcache or 0))
    source = "live"
  else:
    usd = tin = tcache = tout = None
    source = "-"

  egress = trial / "agent" / "egress.log"
  if egress.is_file():
    _, calls, ok_secs, fail_calls = _cached(
        egress, "egress", lambda p: egress_calls(p.read_text(errors="replace")))
  else:
    calls, ok_secs, fail_calls = None, [], 0

  rewards = (res.get("verifier_result") or {}).get("rewards") or {}
  score = rewards.get("reward")
  exc_info = res.get("exception_info") or {}
  exc_type = str(exc_info.get("exception_type") or "")
  if exc_info:
    status = "error: " + exc_type
  elif finished:
    status = "done"
  else:
    status = "running"

  v = parse_verifier(trial)

  # Config badge from log header + run_meta env
  env = rmeta.get("env") or {}
  effort = log_info.get("effort") or env.get("REASONING_EFFORT") or ""
  cap_usd = log_info.get("cap_usd")
  if cap_usd is None and env.get("COST_CAP_USD"):
    try:
      c = float(env["COST_CAP_USD"])
      cap_usd = c if c > 0 else None
    except ValueError:
      pass
  time_limit_min = None
  if env.get("TIME_LIMIT_SEC"):
    try:
      time_limit_min = int(round(float(env["TIME_LIMIT_SEC"]) / 60))
    except ValueError:
      pass
  cfg_bits = []
  if effort:
    cfg_bits.append(f"effort={effort}")
  if cap_usd is not None and not is_local:
    cfg_bits.append(f"cap=${cap_usd:g}")
  if time_limit_min:
    cfg_bits.append(f"{time_limit_min}m")
  if is_local:
    cfg_bits.append("local")

  funnel = {
      "verify_pass": log_info.get("verify_pass", 0),
      "verify_fail": log_info.get("verify_fail", 0),
      "handovers": log_info.get("handovers", 0),
      "snapshots": log_info.get("snapshots", 0),
      "restores": log_info.get("restores", 0),
      "rescue": log_info.get("rescue", 0),
      "symptoms": log_info.get("symptoms", []),
      "money_hard_cap": bool(log_info.get("money_hard_cap")),
      "money_soft_cap": bool(cap_usd is not None and usd is not None and usd >= cap_usd * 0.85),
      "orient_notes": log_info.get("orient_notes"),
      "exec_total": log_info.get("exec_total", 0),
      "exec_fail": log_info.get("exec_fail", 0),
      "tool_fail_pct": log_info.get("tool_fail_pct"),
  }

  outcome, outcome_detail, measured = classify_outcome(
      status, score, exc_type, v, funnel, cap_usd, usd, regrade_count=0)

  row = {
      "run": run_name,
      "run_label": run_label,
      "harness_hash": harness_hash,
      "serve_run": ((cfg.get("agent") or {}).get("kwargs") or {}).get("run") or "",
      "git_sha": rmeta.get("git_sha") or "",
      "attempt": attempt_dir,
      "task": task,
      "rel": str(rel_path),
      "trial": str(trial),
      "started": started.isoformat(),
      "started_fmt": started.strftime("%m-%d %H:%M"),
      "_started_dt": started,
      "elapsed_min": round((end - started).total_seconds() / 60.0, 1),
      "model": model_short,
      "model_full": model_full,
      "is_local": is_local,
      "effort": effort,
      "cap_usd": cap_usd,
      "time_limit_min": time_limit_min,
      "config_badge": " · ".join(cfg_bits),
      "status": status,
      "exc_type": exc_type,
      "outcome": outcome,
      "outcome_detail": outcome_detail,
      "measured": measured,
      "score": score,
      "usd": round(usd, 4) if usd is not None else None,
      "source": source,
      "tin": tin,
      "tcache": tcache,
      "tout": tout,
      "calls": calls,
      "calls_note": "",
      "fail_calls": fail_calls,
      "retries": log_info.get("retries", 0),
      "phase": log_info.get("phase") or "",
      "regrade_count": 0,
      "regrades": [],
      "graded_from": "",
      "verifier": v,
      "funnel": funnel,
  }
  _apply_derived(row, ok_secs)
  return row


def merge_regrades(rows):
  """Merges attemptN-regradeK replay trials into their parent attemptN trial."""
  parents = {}
  regrades = []
  others = []
  for r in rows:
    is_regrade = "-regrade" in r["attempt"] or r["model"] == "replay"
    if is_regrade:
      regrades.append(r)
    else:
      key = (r["run"], r["attempt"], r["task"])
      parents[key] = r
      others.append(r)

  def regrade_num(r):
    m = re.search(r"-regrade(\d+)", r["attempt"])
    return int(m.group(1)) if m else 0

  regrades.sort(key=lambda r: (regrade_num(r), r["started"]))
  orphans = []
  for rg in regrades:
    base_att = rg["attempt"].split("-regrade", 1)[0]
    parent = parents.get((rg["run"], base_att, rg["task"]))
    if parent is None:
      orphans.append(rg)
      continue
    parent["regrades"].append({
        "attempt": rg["attempt"],
        "rel": rg["rel"],
        "score": rg["score"],
        "outcome": rg["outcome"],
        "detail": rg["outcome_detail"],
    })
    parent["regrade_count"] = len(parent["regrades"])
    # Promote a successful regrade's score & verifier details onto the parent trial.
    if rg["measured"] and rg["score"] is not None:
      parent["score"] = rg["score"]
      parent["verifier"] = rg["verifier"]
      parent["graded_from"] = rg["attempt"]
      parent["outcome"] = rg["outcome"]
      parent["outcome_detail"] = (
          f"{rg['outcome_detail']} (via {rg['attempt']})" if rg["outcome_detail"]
          else f"via {rg['attempt']}")
      parent["measured"] = True
    elif not parent["measured"]:
      # Keep parent's partial verifier metrics if regrade had none; otherwise update detail.
      if not parent["verifier"].get("mean_p") and rg["verifier"].get("mean_p") is not None:
        parent["verifier"] = rg["verifier"]
      parent["outcome"], parent["outcome_detail"], parent["measured"] = classify_outcome(
          parent["status"], parent["score"], parent["exc_type"], parent["verifier"],
          parent["funnel"], parent["cap_usd"], parent["usd"], parent["regrade_count"])
  return others + orphans


def live_env_for_trial(rel):
  prefix = Path(rel).name.lower() + "__env-main"
  return next((n for n in docker_out(["ps", "--format", "{{.Names}}"]).split() if n.startswith(prefix)), "")


def match_live(rows, live):
  running = sorted(
      (r for r in rows if r["status"] == "running" and r["calls"] is None),
      key=lambda r: r["_started_dt"])
  # one eval/run.py call shares its run id across parallel trials: pair exactly only on unique ids
  ids = [item.get("run_id") for item in live]
  by_id = {item["run_id"]: item for item in live if item.get("run_id") and ids.count(item["run_id"]) == 1}
  # parallel trials start within a second of each other, so a start order pairs them wrongly (pleh-20261214-023434):
  # the folder names in a trial's /filesystem tell which log is its own
  worlds = {}
  if any(ids.count(i) > 1 for i in ids):
    worlds = {r["rel"]: docker_out(["exec", env, "ls", "/filesystem"]).split()
              for r in running if (env := live_env_for_trial(r["rel"]))}
  by_world = pair(worlds, {item["serve"]: json.dumps(item["events"]) for item in live})
  by_serve = {item["serve"]: item for item in live}
  exact = [by_id.get(r["serve_run"]) or by_serve.get(by_world.get(r["rel"])) for r in running]
  remaining = sorted((x for x in live if x not in exact), key=lambda x: x["start"])
  fallback = iter(remaining)
  pairs = [(r, item or next(fallback, None)) for r, item in zip(running, exact)]
  for r, item in pairs:
    if item is None:
      continue
    start, usage = item["start"], item["usage"]
    r["calls"], r["fail_calls"] = item["calls"], item["fail_calls"]
    if item.get("metered"):
      r["is_local"] = False
    if usage:
      r["tin"] = usage.get("input")
      r["tcache"] = usage.get("cached")
      r["tout"] = usage.get("output")
      # reprice from tokens: the in-container Budget may have run with local=free
      r["usd"] = 0.0 if r["is_local"] else round(max(
          float(usage.get("usd") or 0.0),
          cost_usd(r["model_full"], r["tin"] or 0, r["tout"] or 0, r["tcache"] or 0)), 4)
      r["source"] = "live"
    env = live_env_for_trial(r["rel"])
    r["live"] = {
        "serve": item["serve"],
        "events": item["events"],
        "telemetry": "serve-jsonl" if item["events"] else "docker-fallback",
        "workspace": legacy_workspace_snapshot(env) if env and not item["events"] else {},
    }
    _apply_derived(r, item["ok_secs"])
    if any(abs(start - other["start"]) < 60 for other in live if other is not item):
      r["calls_note"] = "~"


def h2_model_env(h2: Path, key: str) -> str:
  try:
    m = re.search(rf"^{re.escape(key)}=(\S+)", (h2 / ".env").read_text(), re.M)
  except OSError:
    return ""
  return m.group(1) if m else ""


def h2_context_index(h2: Path) -> list[dict]:
  root = h2 / "runs" / "ple" / "adapt"
  out = []
  if not root.is_dir():
    return out
  for task_md in root.glob("*/*/context/*/task.md"):
    try:
      rel = task_md.relative_to(root)
      namespace, task_dir, _, stage = rel.parts[:4]
      text = task_md.read_text(errors="replace")
    except (OSError, ValueError):
      continue
    out.append({"namespace": namespace, "task_dir": task_dir, "stage": stage, "text": text,
                "path": task_md})
  return out


def _h2_stage_plan(namespace: str) -> list[dict]:
  m = re.search(r"-(agg|seq)(\d+)$", namespace)
  mode, k = (m.group(1), int(m.group(2))) if m else ("agg", 1)
  stages = [{"key": "base1", "kind": "probe", "label": "base probe"}]
  if mode == "agg":
    for i in range(1, k + 1):
      stages += [
          {"key": f"inv{i}", "kind": "propose", "label": f"INV{i} propose"},
          {"key": f"inv{i}", "kind": "probe", "label": f"INV{i} probe"},
          {"key": f"dom{i}", "kind": "propose", "label": f"DOM{i} propose"},
          {"key": f"dom{i}", "kind": "probe", "label": f"DOM{i} probe"},
          {"key": f"agg{i}", "kind": "compose", "label": f"AGG{i} compose"},
          {"key": f"agg{i}", "kind": "probe", "label": f"AGG{i} probe"},
      ]
  else:
    for i in range(1, k + 1):
      stages += [
          {"key": f"inv{i}", "kind": "propose", "label": f"INV{i} propose"},
          {"key": f"inv{i}", "kind": "probe", "label": f"INV{i} probe"},
          {"key": f"dom{i}", "kind": "propose", "label": f"DOM{i} propose"},
          {"key": f"dom{i}", "kind": "probe", "label": f"DOM{i} probe"},
          {"key": f"c{i}", "kind": "compose", "label": f"C{i} compose"},
          {"key": f"c{i}", "kind": "probe", "label": f"C{i} probe"},
      ]
  stages.append({"key": "selection", "kind": "select", "label": "select"})
  return stages


def _h2_rollout_state(h2: Path, namespace: str, task_id: str, label: str) -> dict:
  run_id = f"{namespace}/{task_id}/{label}"
  d = h2_trials.results_root(h2) / run_id.replace("/", "__")
  exists = (d / h2_trials.SESSION).is_file() or (d / "rollout.json").is_file()
  launch = h2_trials.read_json(d / "rollout.json")
  complete = (d / ".adapt_complete").is_file()
  up = bool(docker_out(["ps", "-q", "--filter", f"name=^{h2_trials.container(run_id)}$"]).strip()) if exists else False
  status = "done" if complete else "running" if up else "stopped" if exists else "pending"
  started = launch.get("started_at")
  finished = launch.get("finished_at")
  now = dt.datetime.now().timestamp()
  elapsed = None
  if isinstance(started, (int, float)):
    elapsed = round(((finished if isinstance(finished, (int, float)) else now) - started) / 60, 1)
  return {"status": status, "elapsed_min": elapsed, "exit_code": launch.get("exit_code"),
          "artifacts": len(launch.get("artifacts_copied") or []), "run_id": run_id}


def _h2_workspace_stats(workspace: Path) -> dict:
  def size(path: Path) -> int:
    try:
      return path.stat().st_size
    except OSError:
      return 0

  context = workspace / "context"
  rollouts = list((context / "rollouts").glob("*")) if (context / "rollouts").is_dir() else []
  harness_files = [p for p in (context / "harness").rglob("*") if p.is_file()] if (context / "harness").is_dir() else []
  source_files = [p for p in (context / "source").rglob("*") if p.is_file()] if (context / "source").is_dir() else []
  forbidden = []
  if context.is_dir():
    for p in context.rglob("*"):
      if not p.is_file():
        continue
      rel = str(p.relative_to(context)).replace("\\", "/").lower()
      if rel.startswith(("tests/", "reference/", "grader/", "verifier/")) or p.name == "metrics.json":
        forbidden.append(rel)
  return {
      "mission_bytes": size(workspace / "MISSION.md"),
      "rollout_bytes": sum(size(p) for p in rollouts if p.is_file()),
      "harness_files": len(harness_files),
      "source_files": len(source_files),
      "answer_bytes": size(workspace / "output" / "answer.md"),
      "forbidden": forbidden[:8],
      "blind_ok": not forbidden,
  }


def h2_active_proposers(h2: Path, contexts: list[dict]) -> list[dict]:
  names = docker_out(["ps", "--format", "{{.Names}}", "--filter", "name=h2-prop-"]).split()
  out = []
  for name in sorted(names):
    raw = docker_out(["inspect", name])
    try:
      infos = json.loads(raw)
      info = infos[0] if infos else {}
    except (ValueError, IndexError, TypeError):
      continue
    workspace_src = ""
    for mount in info.get("Mounts") or []:
      if mount.get("Destination") == "/work":
        workspace_src = mount.get("Source") or ""
    workspace = Path(workspace_src) if workspace_src else None
    if not workspace or not (workspace / "context" / "task.md").is_file():
      continue
    try:
      task_text = (workspace / "context" / "task.md").read_text(errors="replace")
    except OSError:
      continue
    mission = ""
    try:
      mission = (workspace / "MISSION.md").read_text(errors="replace")[:4000]
    except OSError:
      pass
    if "YOUR DIMENSION: INVARIANT" in mission:
      dimension = "inv"
    elif "YOUR DIMENSION: DOMAIN" in mission:
      dimension = "dom"
    elif "You are composing THE final harness" in mission:
      dimension = "agg"
    else:
      dimension = ""
    candidates = [c for c in contexts if c["text"] == task_text]
    preferred = [c for c in candidates
                 if dimension and (c["stage"].startswith(dimension)
                                   or (dimension == "agg" and c["stage"].startswith("c")))]
    match = (preferred or candidates or [{}])[0]
    stage = match.get("stage") or (dimension + "1" if dimension else "")
    logs = docker_out(["logs", name], timeout=20)
    sess = h2_trials.session_text(logs)
    first = sess["start"] / 1000 if sess["start"] else workspace.stat().st_ctime
    elapsed = round((dt.datetime.now().timestamp() - first) / 60, 1)
    networks = sorted((info.get("NetworkSettings") or {}).get("Networks") or {})
    stats = _h2_workspace_stats(workspace)
    events = sess["live"]
    latest = ""
    for event in reversed(events):
      latest = event.get("text") or event.get("command") or event.get("path") or ""
      if latest:
        break
    out.append({
        "container": name,
        "namespace": match.get("namespace") or "",
        "task_dir": match.get("task_dir") or "",
        "stage": stage or "proposer",
        "elapsed_min": elapsed,
        "calls": sess["calls"],
        "tin": sess["tin"], "tcache": sess["tcache"], "tout": sess["tout"],
        "exec_total": sess["exec_total"], "exec_fail": sess["exec_fail"],
        "events": events[-160:], "latest": h2_trials.clip(latest, 220),
        "workspace": str(workspace), "stats": stats,
        "isolated": networks == ["h2-ple-internal"],
        "networks": networks,
    })
  return out


def h2_method_state(h2: Path | None) -> dict:
  if not h2:
    return {"items": [], "active_proposers": 0}
  adapt = h2 / "runs" / "ple" / "adapt"
  contexts = h2_context_index(h2)
  active = h2_active_proposers(h2, contexts)
  keys = {(c["namespace"], c["task_dir"]) for c in contexts}
  if adapt.is_dir():
    for ns_dir in adapt.iterdir():
      if not ns_dir.is_dir() or ns_dir.name.startswith("_"):
        continue
      for task_dir in ns_dir.iterdir():
        if task_dir.is_dir():
          keys.add((ns_dir.name, task_dir.name))
  items = []
  for namespace, task_dirname in sorted(keys):
    task_path = adapt / namespace / task_dirname
    task_id = task_dirname.replace("__", "/")
    active_here = [p for p in active if p["namespace"] == namespace and p["task_dir"] == task_dirname]
    summary = h2_trials.read_json(task_path / "summary.json")
    stages = []
    for spec in _h2_stage_plan(namespace):
      key, kind = spec["key"], spec["kind"]
      state = {"status": "pending"}
      if kind == "probe":
        state = _h2_rollout_state(h2, namespace, task_id, key)
      elif kind in ("propose", "compose"):
        act = next((p for p in active_here if p["stage"] == key), None)
        done = (task_path / "harnesses" / key).is_dir()
        state = {"status": "running" if act else "done" if done else "pending"}
        if act:
          state.update({"elapsed_min": act["elapsed_min"], "container": act["container"]})
      elif kind == "select":
        state = {"status": "done" if summary else "pending"}
      stages.append({**spec, **state})
    running = sum(1 for s in stages if s["status"] == "running")
    done = sum(1 for s in stages if s["status"] == "done")
    items.append({
        "namespace": namespace,
        "task": task_id,
        "stages": stages,
        "active_proposers": active_here,
        "running": running,
        "done": done,
        "total": len(stages),
        "solver_model": h2_model_env(h2, "HARNESS2_SOLVER_MODEL"),
        "proposer_model": h2_model_env(h2, "HARNESS2_IMPROVER_MODEL"),
    })
  items.sort(key=lambda x: (x["running"] == 0, x["namespace"], x["task"]))
  return {"items": items, "active_proposers": len(active)}


def _solo_row(d: Path, s: dict, status, stopped_detail, note, graded: Path | None = None, **own):
  """The row of a trial without pleh, from its session `s`; `own` holds what only its source knows, `graded` is the
  folder with the checker's output when it is not the trial's."""
  graded = graded or d
  score = agy_trials.grader_score(graded / "verifier")
  v = parse_verifier(graded)
  funnel = {"verify_pass": 0, "verify_fail": 0, "handovers": 0, "snapshots": 0, "restores": 0, "rescue": 0,
            "symptoms": [], "money_hard_cap": False, "money_soft_cap": False, "orient_notes": None,
            "exec_total": s["exec_total"], "exec_fail": s["exec_fail"],
            "tool_fail_pct": round(100.0 * s["exec_fail"] / s["exec_total"], 1) if s["exec_total"] else None}
  if status == "stopped":
    outcome, detail, measured = "STOPPED", stopped_detail, False
  elif status == "done" and score is None:
    outcome, detail, measured = "DONE", "not graded", False
  else:
    outcome, detail, measured = classify_outcome(status, score, "", v, funnel, None, None, regrade_count=0)
  row = {
      "serve_run": "", "git_sha": "", "trial": str(d), "is_local": False, "effort": "", "cap_usd": None,
      "time_limit_min": None, "status": status, "exc_type": "", "outcome": outcome,
      "outcome_detail": " · ".join(x for x in (detail, note) if x), "measured": measured, "score": score,
      "tin": s["tin"], "tcache": s["tcache"], "tout": s["tout"], "calls": s.get("calls", len(s["step_secs"])), "calls_note": "",
      "fail_calls": 0, "retries": 0, "regrade_count": 0, "regrades": [], "graded_from": "", "verifier": v,
      "funnel": funnel, **own,
  }
  if status == "running":
    row["live"] = {"serve": "", "events": s["live"], "telemetry": row["source"], "workspace": {}}
  _apply_derived(row, s["step_secs"])
  return row


def h2_row(d: Path, h2: Path):
  """One Harness² rollout as a trial row: OpenCode in the task image, no pleh, graded by the task's checker."""
  metrics, launch = h2_trials.read_json(d / "metrics.json"), h2_trials.read_json(d / "rollout.json")
  run_id = h2_trials.run_id(d, h2)
  parts = Path(run_id).parts
  s = h2_trials.session(d / h2_trials.SESSION)
  model_full = metrics.get("model") or launch.get("model") or h2_trials.solver_model(h2)
  first = s["start"] / 1000 if s["start"] else launch.get("started") or d.stat().st_ctime
  started = dt.datetime.fromtimestamp(first).astimezone()
  name = h2_trials.container(run_id)
  up = bool(docker_out(["ps", "-q", "--filter", f"name=^{name}$"]).strip()) if not metrics else False
  status = "done" if metrics else "running" if up else "stopped"
  if metrics.get("wall_s") is not None:
    elapsed = metrics["wall_s"] / 60
  else:
    end = s["last"] / 1000 if s["last"] and not up else dt.datetime.now().timestamp()
    elapsed = (end - first) / 60
  harness = metrics.get("harness") or "base"
  return _solo_row(
      d, s, status, "no metrics.json and no live container",
      f"cut at {metrics.get('timeout_s')} s" if metrics.get("timed_out") else "",
      run="harness2/" + (parts[0] if len(parts) > 1 else "probe"), run_label=f"harness² {harness[:8]}",
      harness_hash=harness[:8], attempt=parts[-1], task=h2_trials.task_of(d, h2), rel=h2_trials.PREFIX + run_id,
      started=started.isoformat(), started_fmt=started.strftime("%m-%d %H:%M"), _started_dt=started,
      elapsed_min=round(elapsed, 1), model=model_full.split("/", 1)[-1], model_full=model_full,
      config_badge=" · ".join(x for x in ("opencode", f"{launch['timeout_s'] // 60}m"
                                          if launch.get("timeout_s") else "") if x),
      usd=round(cost_usd(model_full, s["tin"], s["tout"], s["tcache"]), 4), source="opencode", phase="opencode")


def agy_row(d: Path, runs: Path):
  """One scripts/agy_solo.py run as a trial row. It spends subscription quota, so it has no price."""
  s, ended = agy_trials.session(d / agy_trials.SESSION), agy_trials.result(d)
  status = "done" if ended else "running" if agy_trials.alive(d) else "stopped"
  started = dt.datetime.fromtimestamp(s["start"] / 1000).astimezone()
  end = dt.datetime.now().timestamp() if status == "running" else s["last"] / 1000
  model = s["model"] or ended.get("model") or "unknown"
  home, scores = agy_trials.task_dir(d), agy_trials.stage_scores(d)
  return _solo_row(
      d, s, status, "no result.json and no live process", " → ".join(f"{k} {v[0]:.3f}" for k, v in scores.items()),
      graded=[v[1] for v in scores.values()][-1] if scores else None, run=home.parent.name,
      run_label="agy, no harness" if home == d else "agy-entry stages", harness_hash="agy", attempt="agy", task=home.name,
      rel=str(d.relative_to(runs)), started=started.isoformat(), started_fmt=started.strftime("%m-%d %H:%M"),
      _started_dt=started, elapsed_min=ended.get("minutes") or round((end - s["start"] / 1000) / 60, 1),
      model=model, model_full=model, config_badge="agy", usd=None, source="agy", phase="agy")


def trial_path(runs: Path, rel: str) -> Path:
  if rel.startswith(h2_trials.PREFIX):
    if H2 is None:
      raise ValueError("no Harness² checkout (--h2)")
    root = h2_trials.results_root(H2)
    rel_id = rel[len(h2_trials.PREFIX):]
    nested = inside(root, rel_id)
    return nested if nested.exists() else inside(root, rel_id.replace("/", "__"))
  return inside(runs, rel)


def scan(runs: Path, exp_path: Path | None = None):
  if exp_path is None:
    exp_path = Path(__file__).resolve().parents[1] / "EXPERIMENTS.md"
  exp_labels = parse_experiments_labels(exp_path)
  run_info = load_run_info(runs, exp_labels)
  raw_rows = []
  for trial in runs.glob("*/attempt*/jobs/*/*/"):
    if trial.is_dir() and (trial / "config.json").exists() and "__" in trial.name:
      raw_rows.append(trial_row(trial, runs, run_info))
  rows = merge_regrades(raw_rows)
  solo_rows = [h2_row(d, H2) for d in h2_trials.rollouts(H2)] + [agy_row(d, runs) for d in agy_trials.trials(runs)]
  if any(r["status"] == "running" for r in rows):
    match_live(rows, live_egress())
    # a killed run never writes finished_at: with no live proxy and no task container it is not running
    for r in rows:
      if r["status"] == "running" and "live" not in r and not live_env_for_trial(r["rel"]):
        r["status"], r["outcome"], r["outcome_detail"] = "stopped", "STOPPED", "no live container"
  rows += solo_rows
  rows.sort(key=lambda r: r["_started_dt"], reverse=True)
  for r in rows:
    r.pop("_started_dt", None)
  return rows


def _attempt_rank(r):
  """Higher rank wins as the representative trial for a (run, task) cell in the matrix."""
  m = re.search(r"attempt(\d+)", r["attempt"])
  att_n = int(m.group(1)) if m else 0
  if r["measured"]:
    tier = 4
  elif r["outcome"] == "RUNNING":
    tier = 3
  elif r["outcome"] == "GRADER_FAIL":
    tier = 2
  elif r["outcome"] == "CANCELLED":
    tier = 1
  else:
    tier = 0
  return (tier, att_n, r["started"])


def build_matrix(rows):
  """Groups trials into Harness x Model benchmark rows over the union of tasks."""
  groups: dict[tuple[str, str], list[dict]] = {}
  task_first_seen: dict[str, str] = {}
  for r in rows:
    groups.setdefault((r["run"], r["model"]), []).append(r)
    task_first_seen.setdefault(r["task"], r["started"])

  # Stable, readable task order (most frequently run tasks first, then alphabetical).
  task_counts: dict[str, int] = {}
  for r in rows:
    task_counts[r["task"]] = task_counts.get(r["task"], 0) + 1
  tasks = sorted(task_counts, key=lambda t: (-task_counts[t], t))

  matrix = []
  for (run, model), g in groups.items():
    g_sorted = sorted(g, key=lambda x: x["started"], reverse=True)
    rep = g_sorted[0]
    by_task: dict[str, list[dict]] = {}
    for r in g:
      by_task.setdefault(r["task"], []).append(r)

    cells = {}
    best_trials = []
    for t, ts in by_task.items():
      best = max(ts, key=_attempt_rank)
      best_trials.append(best)
      v = best["verifier"]
      cells[t] = {
          "rel": best["rel"],
          "score": best["score"],
          "measured": best["measured"],
          "outcome": best["outcome"],
          "outcome_detail": best["outcome_detail"],
          "mean_p": v.get("mean_p"),
          "mean_h": v.get("mean_h"),
          "o_raw": v.get("o_raw"),
          "partial": bool(v.get("partial")),
          "usd": best["usd"],
          "elapsed_min": best["elapsed_min"],
          "attempts": len(ts),
          "regrade_count": best["regrade_count"],
      }

    measured_trials = [b for b in best_trials if b["measured"] and b["score"] is not None]
    mean_score = (round(sum(b["score"] for b in measured_trials) / len(measured_trials), 4)
                  if measured_trials else None)
    total_usd = round(sum(r["usd"] or 0.0 for r in g), 4)
    has_usd = any(r["usd"] is not None for r in g)
    tin_sum = sum(r["tin"] for r in g if r["tin"] and r["tcache"] is not None)
    tcache_sum = sum(r["tcache"] for r in g if r["tin"] and r["tcache"] is not None)
    tout_sum = sum(r["tout"] for r in g if r["tout"] and (r.get("_ok_secs_sum") or 0.0) > 0)
    secs_sum = sum(r["_ok_secs_sum"] for r in g if r["tout"] and (r.get("_ok_secs_sum") or 0.0) > 0)
    exec_tot = sum(r["funnel"]["exec_total"] for r in g)
    exec_fail = sum(r["funnel"]["exec_fail"] for r in g)
    mean_elapsed = round(sum(b["elapsed_min"] for b in best_trials) / len(best_trials), 1)

    matrix.append({
        "key": f"{run}|{model}",
        "run": run,
        "run_label": rep["run_label"],
        "harness_hash": rep["harness_hash"],
        "git_sha": rep["git_sha"],
        "model": model,
        "is_local": rep["is_local"],
        "config_badge": rep["config_badge"],
        "started": rep["started"],
        "started_fmt": rep["started_fmt"],
        "cells": cells,
        "mean_score": mean_score,
        "n_measured": len(measured_trials),
        "n_tasks": len(cells),
        "n_feasible": sum(1 for b in best_trials if b["outcome"] == "FEASIBLE"),
        "n_running": sum(1 for b in best_trials if b["outcome"] == "RUNNING"),
        "n_grader_fail": sum(1 for b in best_trials if b["outcome"] == "GRADER_FAIL"),
        "total_usd": total_usd if has_usd else None,
        "mean_elapsed_min": mean_elapsed,
        "tok_per_s": round(tout_sum / secs_sum, 1) if tout_sum and secs_sum > 0 else None,
        "cache_pct": round(100.0 * tcache_sum / tin_sum, 1) if tin_sum else None,
        "tool_fail_pct": round(100.0 * exec_fail / exec_tot, 1) if exec_tot else None,
    })

  matrix.sort(key=lambda m: m["started"], reverse=True)
  totals = {
      "trials": len(rows),
      "running": sum(1 for r in rows if r["outcome"] == "RUNNING"),
      "measured": sum(1 for r in rows if r["measured"]),
      "grader_fail": sum(1 for r in rows if r["outcome"] == "GRADER_FAIL"),
      "total_usd": round(sum(r["usd"] or 0.0 for r in rows), 2),
      "runs": len(matrix),
  }
  return {"tasks": tasks, "matrix": matrix, "totals": totals}


def _strip_internal(rows):
  return [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows]


def to_csv(rows) -> str:
  cols = [
      "started", "run", "run_label", "harness_hash", "git_sha", "attempt", "task",
      "model", "is_local", "effort", "cap_usd", "outcome", "outcome_detail", "measured",
      "score", "mean_p", "mean_h", "min_h", "o_raw", "o_paid", "feasible_all",
      "reg_recall_hard", "reg_precision", "reg_wrong_rows", "installed_cost", "bound",
      "elapsed_min", "model_time_min", "usd", "calls", "fail_calls", "retries",
      "tok_per_s", "p50_sec", "p95_sec", "max_sec", "tin", "tcache", "cache_pct",
      "tout", "avg_ctx_tok", "avg_out_tok", "verify_pass", "verify_fail", "handovers",
      "snapshots", "restores", "rescue", "orient_notes", "exec_fail", "exec_total",
      "tool_fail_pct", "regrade_count", "graded_from",
  ]
  buf = io.StringIO()
  w = csv.DictWriter(buf, fieldnames=cols)
  w.writeheader()
  for r in rows:
    v, f = r["verifier"], r["funnel"]
    flat = {**r, **v, **f}
    w.writerow({c: flat.get(c, "") for c in cols})
  return buf.getvalue()


DASHBOARD_HTML = Path(__file__).with_name("dashboard.html")
VIEWER_HTML = Path(__file__).with_name("viewer.html")
CTYPES = {
    "pdf": "application/pdf",
    "md": "text/plain; charset=utf-8",
    "txt": "text/plain; charset=utf-8",
    "json": "application/json",
    "csv": "text/plain; charset=utf-8",
    "py": "text/plain; charset=utf-8",
    "html": "text/plain; charset=utf-8",  # html as text: never run deliverable scripts
}


def inside(base: Path, rel: str) -> Path:
  """Resolves `rel` under `base`; raises ValueError if it escapes."""
  p = (base / rel).resolve()
  if p != base and base not in p.parents:
    raise ValueError("path outside the runs folder")
  return p


def solo_session(trial: Path):
  """(session file, its reader) of a trial that ran without pleh, or (None, None)."""
  return next(((trial / m.SESSION, m.session) for m in (h2_trials, agy_trials) if (trial / m.SESSION).is_file()),
              (None, None))


def files_root(trial: Path) -> Path:
  """Where a trial's deliverables were captured: one without pleh keeps them at their absolute paths."""
  return trial / "artifacts" if solo_session(trial)[0] else trial / "deliverables" / "files"


def deliverables(trial: Path):
  """Captured deliverable files of a trial, with members of zip files listed too."""
  root = files_root(trial)
  out = []
  for f in sorted(p for p in root.rglob("*") if p.is_file()) if root.is_dir() else []:
    rel = str(f.relative_to(root))
    out.append({"label": rel.split("/")[-1], "f": rel, "m": ""})
    if f.suffix.lower() == ".zip":
      try:
        with zipfile.ZipFile(f) as z:
          out += [{"label": f"{f.name} › {n}", "f": rel, "m": n}
                  for n in z.namelist() if not n.endswith("/")]
      except zipfile.BadZipFile:
        pass
  if (trial / "deliverables" / "final_message.md").is_file():
    out.append({"label": "final_message.md", "f": "../final_message.md", "m": ""})
  return out


def trace_phases(events):
  """A trial's trace events (pleh/loop/events.py) as one row per phase: start, length, model calls, and what happened.

  Each row also lists its events as {t, kind, text} lines, for the /trial page. No events (a run from before the
  trace): no rows."""
  rows = []
  for e in events:
    name = e.get("event")
    if name == "phase_start" or not rows:
      rows.append({"phase": e.get("phase"), "t": e.get("t"), "seconds": None, "calls": 0, "call_seconds": 0.0,
                   "output_tokens": 0, "failed_calls": 0, "notes": [], "lines": []})
    r, note, kind = rows[-1], None, "note"
    if name == "call":
      r["calls"] += 1
      r["call_seconds"] = round(r["call_seconds"] + (e.get("seconds") or 0), 1)
      r["output_tokens"] += e.get("output_tokens") or 0
      said = " ".join(str(e.get("text") or "").split())
      tools = ", ".join(e.get("tools") or [])
      if said or tools:
        r["lines"].append({"t": e.get("t"), "kind": "call", "text": (f"[{tools}] " if tools else "") + said})
      continue
    if name == "call_failed":
      r["failed_calls"] += 1
      note, kind = f"model call failed after {e.get('seconds')} s: {e.get('error')}", "bad"
    elif name == "audit_start":
      note = (f"audit covers {len(e.get('hard_ids') or [])} HARD ids and {len(e.get('deliverables') or {})}"
              " deliverables")
    elif name == "audit":
      cut = f", cut short ({e['cut_short']})" if e.get("cut_short") else ""
      note = (f"audit {e.get('verdict')} (the verifier said {e.get('said')}): {len(e.get('broken') or [])} broken,"
              f" {len(e.get('gaps') or [])} gaps{cut}")
      kind = "good" if e.get("verdict") == "PASS" else "bad"
    elif name == "snapshot":
      note, kind = ("snapshot kept", "good") if e.get("ok") else ("snapshot failed", "bad")
    elif name == "restore":
      note = "restored the best snapshot"
    elif name == "symptom":
      note, kind = f"SYMPTOM {e.get('code')}: {e.get('detail')}", "bad"
    elif name == "step_end" and e.get("reason") != "done":
      note = f"step ended: {e.get('reason')}"
    elif name == "orient_end":
      note = f"orient left {e.get('notes_chars')} characters of notes and {e.get('hard_ids')} HARD ids"
    elif name == "run_end":
      note = f"run ended: ${e.get('spent')}, {e.get('calls')} model calls"
    if note:
      r["notes"].append(note)
      r["lines"].append({"t": e.get("t"), "kind": kind, "text": note})
  end = events[-1].get("t") if events else None
  for r, nxt in zip(rows, rows[1:] + [{"t": end}]):
    if r["t"] is not None and nxt["t"] is not None:
      r["seconds"] = round(nxt["t"] - r["t"], 1)
  return rows


def trial_diagnostics(runs: Path, rel: str):
  """Full diagnostic payload for /trial and /api/trial."""
  trial = trial_path(runs, rel)
  rows = scan(runs)
  row = next((r for r in rows if r["rel"] == rel), None)
  if row is None:
    exp_labels = parse_experiments_labels(Path(__file__).resolve().parents[1] / "EXPERIMENTS.md")
    row = trial_row(trial, runs, load_run_info(runs, exp_labels))
  # Enrich verifier with scenario/family details (preferring graded_from regrade if promoted).
  v_trial, v_rel = trial, rel
  if row.get("graded_from"):
    rg = next((x for x in row.get("regrades", []) if x["attempt"] == row["graded_from"]), None)
    if rg:
      v_trial, v_rel = inside(runs, rg["rel"]), rg["rel"]
  if graded := agy_trials.stage_scores(trial):
    v_trial = [v[1] for v in graded.values()][-1]
    v_rel = str(v_trial.relative_to(runs))
  v_detail = parse_verifier(v_trial, include_details=True)
  session, read_session = solo_session(trial)
  logs = [session] if session else sorted((trial / "agent").glob("*.txt"))
  log = logs[0] if logs else None
  reports = [] if session else extract_verifier_reports(log)
  diag_links = []
  if log and log.is_file():
    diag_links.append({"label": log.name, "url": f"/diag_file?t={quote(rel)}&kind=log"})
  for kind, fname in (("metrics", "metrics.json"), ("paper", "paper_score.json"),
                      ("grade_failed", "grade.failed.json")):
    if (v_trial / "verifier" / fname).is_file():
      diag_links.append({"label": f"verifier/{fname}", "url": f"/diag_file?t={quote(v_rel)}&kind={kind}"})
  if H2 and session and session.name == h2_trials.SESSION:
    diag_links += [{"label": name, "url": f"/diag_file?t={quote(rel)}&kind=harness&f={quote(name)}"}
                   for name in h2_trials.harness_files(trial, H2)]
  clean_row = {k: v for k, v in row.items() if not k.startswith("_")}
  clean_row["verifier"] = v_detail
  if session:
    events = read_session(session)["trace"]
  else:
    events = trace_events.events(log.read_text(encoding="utf-8", errors="replace")) if log and log.is_file() else []
  if not events and (row.get("live") or {}).get("serve"):
    events = live_trace(row["live"]["serve"])
  return {
      "trial": clean_row,
      "trace": trace_phases(events),
      "verifier_reports": reports,
      "diag_links": diag_links,
  }


def diag_file(runs: Path, rel: str, kind: str, name: str = ""):
  trial = trial_path(runs, rel)
  if kind == "harness":  # only a name harness_files lists: no path from the query reaches the disk
    files = h2_trials.harness_files(trial, H2) if H2 else {}
    if name not in files:
      raise ValueError("no such harness file")
    return files[name].read_bytes(), "text/plain; charset=utf-8"
  if kind == "log":
    session, _ = solo_session(trial)
    logs = [session] if session else sorted((trial / "agent").glob("*.txt"))
    if not logs:
      raise ValueError("no agent log")
    return logs[0].read_bytes(), "text/plain; charset=utf-8"
  mapping = {
      "metrics": "metrics.json",
      "paper": "paper_score.json",
      "grade_failed": "grade.failed.json",
  }
  if kind not in mapping:
    raise ValueError("unknown diagnostic file kind")
  p = trial / "verifier" / mapping[kind]
  if not p.is_file():
    raise ValueError("file not found")
  return p.read_bytes(), "application/json"


def page(runs: Path):
  rows = scan(runs)
  payload = {
      "runs_dir": str(runs),
      "generated_at": dt.datetime.now().astimezone().strftime("%H:%M:%S"),
      "summary": build_matrix(rows),
      "trials": _strip_internal(rows),
      "h2method": h2_method_state(H2),
  }
  return DASHBOARD_HTML.read_text().replace(
      "__DATA__", json.dumps(payload, default=str).replace("</", "<\\/"))


def trial_page(runs: Path, rel: str):
  trial = trial_path(runs, rel)
  files = [{
      "label": d["label"],
      "ext": d["label"].rsplit(".", 1)[-1].lower() if "." in d["label"] else "",
      "url": f"/raw?t={quote(rel)}&f={quote(d['f'])}&m={quote(d['m'])}",
  } for d in deliverables(trial)]
  diag = trial_diagnostics(runs, rel)
  task = diag["trial"].get("task") or trial.name.split("__")[0]
  return (VIEWER_HTML.read_text()
          .replace("__TITLE__", html.escape(task))
          .replace("__TASK__", html.escape(task))
          .replace("__TRIAL__", html.escape(rel))
          .replace("__FILES__", json.dumps(files).replace("</", "<\\/"))
          .replace("__DIAG__", json.dumps(diag, default=str).replace("</", "<\\/")))


def raw_file(runs: Path, rel: str, f: str, member: str):
  root = files_root(trial_path(runs, rel))
  path = inside(root.parent, f"{root.name}/{f}")  # final_message.md sits next to files/
  if member:
    with zipfile.ZipFile(path) as z:
      if member not in z.namelist():
        raise ValueError("no such zip member")
      data, name = z.read(member), member
  else:
    data, name = path.read_bytes(), path.name
  ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""
  return data, CTYPES.get(ext, "application/octet-stream")


def main():
  ap = argparse.ArgumentParser()
  ap.add_argument("--runs", default=str(Path(__file__).resolve().parents[2] / "ple" / "runs"))
  ap.add_argument("--port", type=int, default=8091)
  ap.add_argument("--h2", default=str(Path(__file__).resolve().parents[2] / "harness2"),
                  help="a Harness² checkout: its ple rollouts are listed too (skipped when missing)")
  a = ap.parse_args()
  runs = Path(a.runs).resolve()
  global H2
  H2 = Path(a.h2).resolve() if Path(a.h2).is_dir() else None

  class H(BaseHTTPRequestHandler):
    def do_GET(self):
      url = urlparse(self.path)
      q = {k: v[0] for k, v in parse_qs(url.query).items()}
      try:
        if url.path == "/api":
          data = json.dumps(_strip_internal(scan(runs)), default=str).encode()
          ctype = "application/json"
        elif url.path == "/api/summary":
          data = json.dumps(build_matrix(scan(runs)), default=str).encode()
          ctype = "application/json"
        elif url.path == "/api/h2":
          data = json.dumps(h2_method_state(H2), default=str).encode()
          ctype = "application/json"
        elif url.path == "/api/csv":
          data = to_csv(scan(runs)).encode("utf-8")
          ctype = "text/csv; charset=utf-8"
        elif url.path == "/api/trial":
          data = json.dumps(trial_diagnostics(runs, q["t"]), default=str).encode()
          ctype = "application/json"
        elif url.path == "/trial":
          data = trial_page(runs, q["t"]).encode("utf-8")
          ctype = "text/html; charset=utf-8"
        elif url.path == "/raw":
          data, ctype = raw_file(runs, q["t"], q["f"], q.get("m", ""))
        elif url.path == "/diag_file":
          data, ctype = diag_file(runs, q["t"], q["kind"], q.get("f", ""))
        else:
          data = page(runs).encode("utf-8")
          ctype = "text/html; charset=utf-8"
      except (KeyError, ValueError, OSError, zipfile.BadZipFile) as exc:
        self.send_error(404, str(exc))
        return
      self.send_response(200)
      self.send_header("Content-Type", ctype)
      if url.path == "/api/csv":
        self.send_header("Content-Disposition", 'attachment; filename="ple-benchmark.csv"')
      self.send_header("Content-Length", str(len(data)))
      self.end_headers()
      self.wfile.write(data)

    def log_message(self, *args):
      pass

  print(f"http://127.0.0.1:{a.port}/  ({runs})")
  ThreadingHTTPServer(("127.0.0.1", a.port), H).serve_forever()


if __name__ == "__main__":
  main()
