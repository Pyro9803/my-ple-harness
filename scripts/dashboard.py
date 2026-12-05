"""Browser dashboard of every dev-run trial, newest first, with score and spend.

Usage: python3 scripts/dashboard.py [--runs ../ple/runs] [--port 8091]
Finished trials take tokens from result.json. Running ones take the latest
"cost: spent $..." line the harness logs every 10 model calls.
"""

import argparse
import datetime as dt
import html
import json
import os
import re
import sys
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
      "trial": str(trial), "started": started, "elapsed_min": (end - started).total_seconds() / 60,
      "status": status, "score": score, "usd": usd, "source": source,
      "tin": tin, "tcache": tcache, "tout": tout,
      "phase": (last_match(log, PHASE) if log else None) or "",
  }


def scan(runs: Path):
  rows = []
  for trial in runs.glob("*/attempt*/jobs/*/*/"):
    if trial.is_dir() and (trial / "config.json").exists() and "__" in trial.name:
      rows.append(trial_row(trial, runs))
  rows.sort(key=lambda r: r["started"], reverse=True)
  return rows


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
        f"<td title='{html.escape(r['trial'])}'>{html.escape(r['task'])}</td>"
        f"<td>{html.escape(r['status'])}</td><td>{html.escape(r['phase'])}</td>"
        f"<td class='n'>{r['elapsed_min']:.0f} min</td><td class='n'>{score}</td>"
        f"<td class='n'>{usd}</td><td class='n'>{fmt_tok(r['tin'])}</td>"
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
 · * = live estimate · refreshes every 15 s · {html.escape(str(runs))}</div>
<table><thead><tr><th>Started</th><th>Run</th><th>Task</th><th>Status</th><th>Last phase</th>
<th class='n'>Elapsed</th><th class='n'>Score</th><th class='n'>Cost</th><th class='n'>In</th><th class='n'>Cached</th><th class='n'>Out</th></tr></thead>
<tbody>{''.join(body) or '<tr><td colspan=11>no trials yet</td></tr>'}</tbody></table></body></html>"""


def main():
  ap = argparse.ArgumentParser()
  ap.add_argument("--runs", default=str(Path(__file__).resolve().parents[2] / "ple" / "runs"))
  ap.add_argument("--port", type=int, default=8091)
  a = ap.parse_args()
  runs = Path(a.runs).resolve()

  class H(BaseHTTPRequestHandler):
    def do_GET(self):
      if self.path == "/api":
        data = json.dumps(scan(runs), default=str).encode()
        ctype = "application/json"
      else:
        data, ctype = page(runs).encode(), "text/html; charset=utf-8"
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
