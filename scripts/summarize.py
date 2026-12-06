"""Prints one EXPERIMENTS.md row per task of a run, plus the mean."""

import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pleh.budget import cost_usd, is_local_url  # noqa: E402

run, label = sys.argv[1], sys.argv[2]
r = json.load(open(os.path.join(run, "results.json")))
try:
  meta = json.load(open(os.path.join(run, "run_meta.json")))
except (OSError, ValueError):
  meta = {}
metered = (meta.get("env") or {}).get("MODEL_METERED") == "1"
local = False if metered else is_local_url(r.get("model_base_url") or "")
rows, total = [], 0.0


def symptoms(task):
  """The harness's SYMPTOM codes for a task, from its agent log."""
  codes = set()
  for log in glob.glob(os.path.join(run, "attempt*", "jobs", "*", f"{task}__*", "agent", "my-ple-harness.txt")):
    codes |= set(re.findall(r"harness: SYMPTOM (\w+)", open(log, errors="replace").read()))
  return f"; {', '.join(sorted(codes))}" if codes else ""


for t in r["tasks"]:
  tok = t.get("tokens") or {}
  usd = cost_usd(r["model"], tok.get("input", 0), tok.get("output", 0), tok.get("cache", 0), local=local)
  total += usd
  rows.append(f"| {label} | {t['id']} | {t.get('score') or 0:.3f} | ${usd:.2f}"
              f" | {(t.get('seconds') or 0) / 60:.0f} min | {t.get('status')}{symptoms(t['id'])} |")
mean = sum((t.get("score") or 0) for t in r["tasks"]) / max(len(r["tasks"]), 1)
rows.append(f"| {label} | **mean** | **{mean:.3f}** | ${total:.2f} | | {os.path.basename(run)} |")
print("\n".join(rows))
