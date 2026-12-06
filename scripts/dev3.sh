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
  extra=(--model-base-url "${LOCAL_MODEL_URL:-http://localhost:11434/v1}" --trials "${LOCAL_TRIALS:-2}")
fi
uv run python eval/run.py "$here" --tasks "$tasks" --attempts 1 --no-export --env-file local.env "${extra[@]}" \
  --out "$out" || true
python3 "$here/scripts/summarize.py" "$out" "${1:-$(git -C "$here" rev-parse --short HEAD)}" | tee -a "$here/EXPERIMENTS.md"
