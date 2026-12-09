#!/usr/bin/env bash
# Runs the 3-task dev round and appends its scores and cost to EXPERIMENTS.md.
# Usage: scripts/dev3.sh "<label>"   (needs ../ple with local.env and the model proxy up)
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
ple=${PLE_DIR:-$here/../ple}
# code-graded (checks) tasks only: no judge cost or quota; wind-diaphragm-shear is the baseline's task
tasks=${TASKS:-seismic-diaphragm-shear,data-hall-device-takeoff,heat-rejection-life-cycle-cost}
out=$ple/runs/pleh-$(date +%Y%m%d-%H%M%S)
cd "$ple"
set -a; . ./local.env; set +a
# --attempts 1: the runner re-runs a failed trial up to 3 times by default, each one paid in full.
# --no-export: a dev round must not overwrite the entry's artifacts/ (they come from the final full run).
extra=()
if grep -q '^model_api:[[:space:]]*openai-compatible/' "$here/submission.yaml"; then
  # a model served on this machine (scripts/local_model.sh); Ollama ignores the key; LOCAL_TRIALS tasks at once
  # (match OLLAMA_NUM_PARALLEL)
  export MODEL_API_KEY="${MODEL_API_KEY:-local}"
  extra=(--model-base-url "${LOCAL_MODEL_URL:-http://localhost:11434/v1}" --trials "${LOCAL_TRIALS:-1}")
fi
uv run python eval/run.py "$here" --tasks "$tasks" --attempts 1 --no-export --env-file local.env "${extra[@]}" \
  --out "$out" || true
label=${1:-$(git -C "$here" rev-parse --short HEAD)}
python3 - "$here" "$out" "$label" "$tasks" <<'PY' || true
import json, os, re, subprocess, sys
here, out, label, tasks = sys.argv[1:5]
if os.path.isdir(out):
  sha = subprocess.check_output(["git", "-C", here, "rev-parse", "--short", "HEAD"], text=True).strip()
  dirty = bool(subprocess.check_output(["git", "-C", here, "status", "--porcelain"], text=True).strip())
  sub = open(os.path.join(here, "submission.yaml")).read()
  m_api = re.search(r"^model_api:\s*(\S+)", sub, re.M)
  env, in_env = {}, False
  for line in sub.splitlines():
    if re.match(r"^env:\s*$", line):
      in_env = True; continue
    if in_env:
      if line and not line[0].isspace():
        break
      m = re.match(r"^\s+([A-Z0-9_]+):\s*['\"]?([^'\"#\n]+?)['\"]?\s*(?:#.*)?$", line)
      if m:
        env[m.group(1)] = m.group(2).strip()
  meta = {"label": label, "git_sha": sha, "git_dirty": dirty,
          "model_api": m_api.group(1) if m_api else "", "env": env, "tasks": tasks.split(",")}
  with open(os.path.join(out, "run_meta.json"), "w") as f:
    json.dump(meta, f, indent=2)
PY
python3 "$here/scripts/summarize.py" "$out" "$label" | tee -a "$here/EXPERIMENTS.md"
# the trace of every trial (pleh/loop/events.py), as agent/events.jsonl; a trial that logged no event is said loudly
python3 "$here/scripts/trace_events.py" --require "$out" || echo "trace_events.py: this round has a trial with no trace events" >&2
# per-run evidence on the orphan `evidence` branch (scripts/evidence.py); a failure here must not fail the round
PLE_DIR="$ple" python3 "$here/scripts/evidence.py" --push "$out" || echo "evidence.py failed; rerun: scripts/evidence.py --push $out" >&2
