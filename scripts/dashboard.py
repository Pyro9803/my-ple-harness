"""Browser dashboard of every dev-run trial, newest first, with score and spend.

Usage: python3 scripts/dashboard.py [--runs ../ple/runs] [--port 8091]
Finished trials take tokens from result.json. Running ones take the latest
"cost: spent $..." line the harness logs every 10 model calls. Model calls are
counted from the egress proxy log (agent/egress.log, or the live container).
"""

import argparse
import datetime as dt
import html
import json
import os
import re
import subprocess
import sys
import zipfile
from urllib.parse import parse_qs, quote, urlparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pleh.budget import cost_usd  # noqa: E402

LIVE = re.compile(r"(?:cost|done): spent \$([\d.]+)(?: of \$([\d.]+))?;"
                  r" tokens in ([\d,]+) \(cached ([\d,]+)\), out ([\d,]+)")
PHASE = re.compile(r"harness: (round \d+: verifier \w+|deliverables missing|handover|"
                   r"snapshot|restored|final check: verifier \w+|done:)")


def read_json(p):
  try:
    return json.loads(p.read_text())
  except (OSError, ValueError):
    return None


def when(text):
  if not text:
    return None
  try:
    t = dt.datetime.fromisoformat(text.replace("Z", "+00:00"))
  except ValueError:
    return None
  return t.astimezone()  # naive or UTC: show local time


def last_match(path, rx):
  try:
    text = path.read_text(errors="replace")
  except OSError:
    return None
  found = rx.findall(text)
  return found[-1] if found else None


def egress_calls(text):
  """(start time, model calls, seconds of each finished call) from an egress proxy log: one "allowed" line per
  model request, then a "closed" line when it ends (a harness makes one call at a time)."""
  start, calls, opened, secs = None, 0, None, []
  for line in text.splitlines():
    kind = next((k for k in ("allowed", "closed", "start") if f'"kind": "{k}"' in line), None)
    if kind is None or (kind == "start" and start is not None):
      continue
    try:
      t = json.loads(line)["t"]
    except (ValueError, KeyError):
      continue
    if kind == "start":
      start = t
    elif kind == "allowed":
      calls, opened = calls + 1, t
    elif opened is not None:
      secs.append(t - opened)
      opened = None
  return start, calls, secs


def live_egress():
  """[(start time, calls, usage)] for every running serve stack: calls from its egress proxy, usage (spend and
  tokens, or None) from the file the harness keeps in its serve container (pleh.agent.USAGE_FILE)."""
  try:
    names = subprocess.run(["docker", "ps", "--format", "{{.Names}}", "--filter", "name=plebench-egress-"],
                           capture_output=True, text=True, timeout=10).stdout.split()
  except (OSError, subprocess.TimeoutExpired):
    return []
  out = []
  for n in names:
    try:
      text = subprocess.run(["docker", "logs", n], capture_output=True, text=True, timeout=10).stdout
    except subprocess.TimeoutExpired:
      continue
    start, calls, secs = egress_calls(text)
    if start is None:
      continue
    try:
      raw = subprocess.run(["docker", "exec", n.replace("-egress-", "-serve-"), "cat", "/tmp/pleh-usage.json"],
                           capture_output=True, text=True, timeout=10).stdout
      usage = json.loads(raw) if raw else None
    except (subprocess.TimeoutExpired, ValueError):
      usage = None
    out.append((start, calls, usage, secs))
  return out


def trial_row(trial: Path, runs: Path):
  res = read_json(trial / "result.json") or {}
  cfg = read_json(trial / "config.json") or {}
  model = ((cfg.get("agent") or {}).get("model_name") or "gemini-3.8-flash")
  started = when(res.get("started_at")) or dt.datetime.fromtimestamp(
      trial.stat().st_ctime).astimezone()
  finished = when(res.get("finished_at"))
  logs = sorted((trial / "agent").glob("*.txt"))
  log = logs[0] if logs else None
  ar = res.get("agent_result") or {}
  if ar.get("n_input_tokens") is not None:
    tin, tcache, tout = ar["n_input_tokens"], ar.get("n_cache_tokens") or 0, ar.get("n_output_tokens") or 0
    usd, source = cost_usd(model, tin, tout, tcache), "final"
  else:
    m = last_match(log, LIVE) if log else None
    if m:
      usd = float(m[0])
      tin, tcache, tout = (int(x.replace(",", "")) for x in m[2:5])
      source = "live"
    else:
      usd, tin, tcache, tout, source = None, None, None, None, "-"
  egress = trial / "agent" / "egress.log"
  _, calls, secs = egress_calls(egress.read_text(errors="replace")) if egress.is_file() else (None, None, [])
  rewards = (res.get("verifier_result") or {}).get("rewards") or {}
  score = rewards.get("reward")
  if res.get("exception_info"):
    status = "error: " + str((res["exception_info"] or {}).get("exception_type", ""))
  elif finished:
    status = "done"
  else:
    status = "running"
  end = finished or dt.datetime.now().astimezone()
  return {
      "run": str(trial.relative_to(runs)).split("/")[0], "task": trial.name.split("__")[0],
      "rel": str(trial.relative_to(runs)),
      "trial": str(trial), "started": started, "elapsed_min": (end - started).total_seconds() / 60,
      "status": status, "score": score, "usd": usd, "source": source,
      "tin": tin, "tcache": tcache, "tout": tout, "calls": calls, "calls_note": "", "call_secs": secs,
      "model": model.split("/", 1)[-1],
      "phase": (last_match(log, PHASE) if log else None) or "",
  }


def match_live(rows, live):
  """Gives each running trial the calls of the live egress proxy started with it, one proxy per trial.

  shortcut: a serve stack is not labelled with its trial, so trials and proxies are paired in start order;
  pairs started within a minute of each other may be swapped and get a "~".
  """
  running = sorted((r for r in rows if r["status"] == "running" and r["calls"] is None),
                   key=lambda r: r["started"])
  live = sorted(live)[-len(running):] if running else []
  for i, (r, (start, calls, usage, secs)) in enumerate(zip(running, live)):
    r["calls"], r["call_secs"] = calls, secs
    if usage:
      r["usd"], r["source"] = usage["usd"], "live"
      r["tin"], r["tcache"], r["tout"] = usage["input"], usage["cached"], usage["output"]
    if any(abs(start - other[0]) < 60 for j, other in enumerate(live) if j != i):
      r["calls_note"] = "~"


def scan(runs: Path):
  rows = []
  for trial in runs.glob("*/attempt*/jobs/*/*/"):
    if trial.is_dir() and (trial / "config.json").exists() and "__" in trial.name:
      rows.append(trial_row(trial, runs))
  if any(r["status"] == "running" for r in rows):
    match_live(rows, live_egress())
  rows.sort(key=lambda r: r["started"], reverse=True)
  return rows


def speed(r):
  """Output tokens per second of model-call time, and the median seconds per call."""
  secs = sorted(r.get("call_secs") or [])
  if not secs:
    return "-"
  tps = f"{r['tout'] / sum(secs):.0f} tok/s · " if r.get("tout") and sum(secs) > 0 else ""
  return f"{tps}{secs[len(secs) // 2]:.0f} s/call"


def fmt_tok(n):
  return "-" if n is None else f"{n / 1e6:.2f}M" if n >= 1e6 else f"{n / 1e3:.0f}k"


def page(runs: Path):
  rows = scan(runs)
  spent = sum(r["usd"] or 0 for r in rows)
  running = sum(r["status"] == "running" for r in rows)
  scored = [r["score"] for r in rows if r["score"] is not None]
  body = []
  for r in rows:
    cls = "run" if r["status"] == "running" else "err" if r["status"].startswith("error") else ""
    usd = "-" if r["usd"] is None else f"${r['usd']:.2f}" + ("*" if r["source"] == "live" else "")
    score = "-" if r["score"] is None else f"{r['score']:.3f}"
    body.append(
        f"<tr class='{cls}'><td>{r['started']:%m-%d %H:%M}</td><td>{html.escape(r['run'])}</td>"
        f"<td title='{html.escape(r['trial'])}'><a href='/trial?t={quote(r['rel'])}'>"
        f"{html.escape(r['task'])}</a></td><td>{html.escape(r['model'])}</td>"
        f"<td>{html.escape(r['status'])}</td><td>{html.escape(r['phase'])}</td>"
        f"<td class='n'>{r['elapsed_min']:.0f} min</td><td class='n'>{score}</td>"
        f"<td class='n'>{usd}</td><td class='n'>{'-' if r['calls'] is None else str(r['calls']) + r['calls_note']}</td>"
        f"<td class='n'>{speed(r)}</td>"
        f"<td class='n'>{fmt_tok(r['tin'])}</td>"
        f"<td class='n'>{fmt_tok(r['tcache'])}</td><td class='n'>{fmt_tok(r['tout'])}</td></tr>")
  mean = f"{sum(scored) / len(scored):.3f}" if scored else "-"
  return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta http-equiv="refresh" content="15"><title>PLE runs</title>
<style>
body{{font:14px system-ui,sans-serif;margin:24px;color:#1b1b1b;background:#fafafa}}
h1{{font-size:18px;margin:0 0 4px}} .sum{{color:#555;margin-bottom:16px}}
table{{border-collapse:collapse;width:100%;background:#fff}}
th,td{{padding:6px 10px;border-bottom:1px solid #e5e5e5;text-align:left;white-space:nowrap}}
th{{background:#f0f0f0;position:sticky;top:0}} th.n,td.n{{text-align:right;font-variant-numeric:tabular-nums}}
tr.run td{{background:#eef6ff}} tr.err td{{background:#fff0f0}}
</style></head><body>
<h1>PLE dev runs</h1>
<div class="sum">{len(rows)} trials · {running} running · mean score {mean} · total spend ${spent:.2f}
 · * = live estimate · ~ = live calls of trials started together, may be swapped · click a task to view its deliverables (DXF/IFC in 3D) · refreshes every 15 s · {html.escape(str(runs))}</div>
<table><thead><tr><th>Started</th><th>Run</th><th>Task</th><th>Model</th><th>Status</th><th>Last phase</th>
<th class='n'>Elapsed</th><th class='n'>Score</th><th class='n'>Cost</th><th class='n'>Calls</th><th class='n' title='output tokens per second of model-call time; median seconds per call'>Speed</th><th class='n'>In</th><th class='n'>Cached</th><th class='n'>Out</th></tr></thead>
<tbody>{''.join(body) or '<tr><td colspan=14>no trials yet</td></tr>'}</tbody></table></body></html>"""


VIEWER = Path(__file__).with_name("viewer.html")
CTYPES = {"pdf": "application/pdf", "md": "text/plain; charset=utf-8", "txt": "text/plain; charset=utf-8",
          "json": "application/json", "csv": "text/plain; charset=utf-8", "py": "text/plain; charset=utf-8",
          "html": "text/plain; charset=utf-8"}  # html as text: never run a deliverable's scripts here


def inside(base: Path, rel: str) -> Path:
  """Resolves `rel` under `base`; raises ValueError if it escapes."""
  p = (base / rel).resolve()
  if p != base and base not in p.parents:
    raise ValueError("path outside the runs folder")
  return p


def deliverables(trial: Path):
  """Captured deliverable files of a trial, with members of zip files listed too."""
  root = trial / "deliverables" / "files"
  out = []
  for f in sorted(p for p in root.rglob("*") if p.is_file()) if root.is_dir() else []:
    rel = str(f.relative_to(root))
    out.append({"label": rel.split("/")[-1], "f": rel, "m": ""})
    if f.suffix.lower() == ".zip":
      try:
        with zipfile.ZipFile(f) as z:
          out += [{"label": f"{f.name} › {n}", "f": rel, "m": n} for n in z.namelist() if not n.endswith("/")]
      except zipfile.BadZipFile:
        pass
  if (trial / "deliverables" / "final_message.md").is_file():
    out.append({"label": "final_message.md", "f": "../final_message.md", "m": ""})
  return out


def trial_page(runs: Path, rel: str):
  trial = inside(runs, rel)
  files = [{"label": d["label"], "ext": d["label"].rsplit(".", 1)[-1].lower() if "." in d["label"] else "",
            "url": f"/raw?t={quote(rel)}&f={quote(d['f'])}&m={quote(d['m'])}"} for d in deliverables(trial)]
  task = trial.name.split("__")[0]
  return (VIEWER.read_text()
          .replace("__TITLE__", html.escape(task)).replace("__TASK__", html.escape(task))
          .replace("__TRIAL__", html.escape(rel))
          .replace("__FILES__", json.dumps(files).replace("</", "<\\/")))


def raw_file(runs: Path, rel: str, f: str, member: str):
  base = inside(runs, rel) / "deliverables"
  path = inside(base, f"files/{f}")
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
  a = ap.parse_args()
  runs = Path(a.runs).resolve()

  class H(BaseHTTPRequestHandler):
    def do_GET(self):
      url = urlparse(self.path)
      q = {k: v[0] for k, v in parse_qs(url.query).items()}
      try:
        if url.path == "/api":
          data, ctype = json.dumps(scan(runs), default=str).encode(), "application/json"
        elif url.path == "/trial":
          data, ctype = trial_page(runs, q["t"]).encode(), "text/html; charset=utf-8"
        elif url.path == "/raw":
          data, ctype = raw_file(runs, q["t"], q["f"], q.get("m", ""))
        else:
          data, ctype = page(runs).encode(), "text/html; charset=utf-8"
      except (KeyError, ValueError, OSError, zipfile.BadZipFile) as exc:
        self.send_error(404, str(exc))
        return
      self.send_response(200)
      self.send_header("Content-Type", ctype)
      self.send_header("Content-Length", str(len(data)))
      self.end_headers()
      self.wfile.write(data)

    def log_message(self, *args):
      pass

  print(f"http://127.0.0.1:{a.port}/  ({runs})")
  ThreadingHTTPServer(("127.0.0.1", a.port), H).serve_forever()


if __name__ == "__main__":
  main()
