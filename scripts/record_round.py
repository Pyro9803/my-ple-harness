"""Records a running dev round from outside its containers, which are removed with everything in them when it ends.

  python3 scripts/record_round.py <run dir> [seconds between looks, default 300]

Under <run dir>/live/ it keeps, per task, the full live log (live.jsonl) and the harness's work files at each new
phase (<minute>-<phase>.tar.gz), and in diary.md one line per task and look: phase, spend, audits, warnings. It only
reads from the containers, never writes to them, and stops when results.json appears or the containers are gone."""

import json
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import trace_events  # noqa: E402

SLOW_CALL = 240  # seconds: one reply this long takes a third of a 2 h round's build step
KEEP = ("tar -C / --exclude=tmp/harness/sources --exclude=tmp/harness/best --exclude='tmp/harness/normative*' "
        "-czf - tmp/harness $(cd / && find filesystem -path '*/output/*' -type f ! -name .keep)")


def docker(*args, text=True):
  try:
    p = subprocess.run(["docker", *args], capture_output=True, text=text, timeout=120)
  except (OSError, subprocess.TimeoutExpired):
    return "" if text else b""
  return p.stdout if p.returncode == 0 else ("" if text else b"")


def pair(worlds, logs):
  """{task: serve}: the log that names the folder found only in that task's /filesystem. worlds: {task: folders}."""
  out = {}
  for task, names in worlds.items():
    own = [n for n in names if not any(n in other for t, other in worlds.items() if t != task)]
    hits = {serve: sum(log.count(n) for n in own) for serve, log in logs.items()}
    if hits and max(hits.values()):
      out[task] = max(hits, key=hits.get)
  return out


def spent_of(log):
  """The latest running cost in a live log; the trace events carry it only at the start of a phase."""
  found = re.findall(r"cost: spent \$([\d.]+)", log)
  return float(found[-1]) if found else 0


def trace_of(log):
  texts = []
  for line in log.splitlines():
    try:
      texts.append(str(json.loads(line).get("text", "")))
    except (ValueError, AttributeError):
      continue
  return trace_events.events("\n".join(texts))


def look(events, since):
  """(phase, minutes, spent, warnings) of a trace; only events with seq above `since` can warn."""
  phase = next((e["phase"] for e in reversed(events) if e["event"] == "phase_start"), "start")
  spent = max((e.get("spent") or 0 for e in events), default=0)
  warn = []
  for e in events:
    if e.get("seq", 0) <= since:
      continue
    kind, at = e["event"], f"{e.get('t', 0) / 60:.0f}m"
    if kind == "symptom":
      warn.append(f"{at} SYMPTOM {e.get('code')}: {str(e.get('detail', ''))[:100]}")
    elif kind == "audit":
      warn.append(f"{at} {e['phase']}: {e.get('verdict')}, {len(e.get('broken') or [])} broken,"
                  f" {len(e.get('gaps') or [])} gaps")
    elif kind == "call" and e.get("seconds", 0) > SLOW_CALL:
      warn.append(f"{at} slow call: {e['seconds']:.0f} s, {e.get('output_tokens')} tokens")
    elif kind == "call_failed":
      warn.append(f"{at} call failed: {str(e.get('error') or e.get('status'))[:80]}")
    elif kind == "step_end" and e.get("reason") != "done":
      warn.append(f"{at} {e['phase']} ended by {e.get('reason')}")
    elif kind == "restore":
      warn.append(f"{at} restored the best version {e.get('best')} over {e.get('last')}")
  return phase, (events[-1].get("t", 0) / 60 if events else 0), spent, warn


def main(run, every):
  live = run / "live"
  live.mkdir(exist_ok=True)
  diary, seen, saved, idle = live / "diary.md", {}, {}, 0
  if not diary.exists():
    diary.write_text("| UTC | task | minute | phase | spent | new since the last look |\n|---|---|---|---|---|---|\n")
  while True:
    names = docker("ps", "--format", "{{.Names}}").split()
    tasks = {p.name for p in (run / "tasks").glob("*")}
    envs = {n.split("__")[0]: n for n in names if "__env-main" in n and n.split("__")[0] in tasks}
    logs = {n: docker("exec", n, "cat", "/tmp/pleh-live.jsonl") for n in names if n.startswith("plebench-serve-")}
    worlds = {t: docker("exec", n, "ls", "/filesystem").split() for t, n in envs.items()}
    for task, serve in pair(worlds, logs).items():
      folder = live / task
      folder.mkdir(exist_ok=True)
      (folder / "live.jsonl").write_text(logs[serve])
      events = trace_of(logs[serve])
      phase, minute, spent, warn = look(events, seen.get(task, 0))
      spent = max(spent, spent_of(logs[serve]))
      seen[task] = max((e.get("seq", 0) for e in events), default=0)
      if saved.get(task) != phase and (data := docker("exec", envs[task], "sh", "-c", KEEP, text=False)):
        (folder / f"{minute:03.0f}-{re.sub(r'[^a-z0-9]+', '-', phase)}.tar.gz").write_bytes(data)
        saved[task] = phase
      with diary.open("a") as f:
        f.write(f"| {time.strftime('%H:%M', time.gmtime())} | {task} | {minute:.0f} | {phase} | ${spent:.2f} |"
                f" {'; '.join(warn).replace('|', '/') or '-'} |\n")
    idle = 0 if envs else idle + 1
    if (run / "results.json").exists() or idle * every > 1200:  # 20 min without containers: image build or the end
      return
    time.sleep(every)


if __name__ == "__main__":
  main(Path(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 300)
