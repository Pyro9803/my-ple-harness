"""Prints one EXPERIMENTS.md row per task of a run, plus the mean."""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pleh.budget import cost_usd, is_local_url  # noqa: E402

run, label = sys.argv[1], sys.argv[2]
r = json.load(open(os.path.join(run, "results.json")))
local = is_local_url(r.get("model_base_url") or "")
rows, total = [], 0.0
for t in r["tasks"]:
  tok = t.get("tokens") or {}
  usd = cost_usd(r["model"], tok.get("input", 0), tok.get("output", 0), tok.get("cache", 0), local=local)
  total += usd
  rows.append(f"| {label} | {t['id']} | {t.get('score') or 0:.3f} | ${usd:.2f}"
              f" | {(t.get('seconds') or 0) / 60:.0f} min | {t.get('status')} |")
mean = sum((t.get("score") or 0) for t in r["tasks"]) / max(len(r["tasks"]), 1)
rows.append(f"| {label} | **mean** | **{mean:.3f}** | ${total:.2f} | | {os.path.basename(run)} |")
print("\n".join(rows))
