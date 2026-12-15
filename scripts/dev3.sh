#!/usr/bin/env bash
# Runs the dev round (2 tasks, $2 and 2 h per task: the operator's experiment budget since 2026-12-12)
# and appends its scores and cost to EXPERIMENTS.md.
# Usage: scripts/dev3.sh "<label>"   (needs ../ple with local.env and the model proxy up)
# Launch it detached, or a closing session kills the round mid-run (pleh-20261212-011948):
#   setsid nohup scripts/dev3.sh "<label>" > /tmp/dev_round.log 2>&1 < /dev/null &
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
ple=${PLE_DIR:-$here/../ple}
# code-graded (checks) tasks only: no judge cost or quota. Default pair: heat-rejection (closest to a full HARD
# pass) and data-hall (weakest, counting from drawings); swap via TASKS to avoid tuning to one pair
tasks=${TASKS:-heat-rejection-life-cycle-cost,data-hall-device-takeoff}
out=$ple/runs/pleh-$(date +%Y%m%d-%H%M%S)
cd "$ple"
set -a; . ./local.env; set +a
# The budget goes into the env: of a staged copy: submission.yaml env is the only thing the kit passes to the serve
# container (local.env never got there, and pleh-20261212-094719 ran past 2 h), and the entry itself must not ship it.
cap_usd=${DEV_COST_CAP_USD:-2} limit_sec=${DEV_TIME_LIMIT_SEC:-7200}
stage=$(mktemp -d)/my-ple-harness
trap 'rm -rf "$(dirname "$stage")"' EXIT
mkdir "$stage"
tar -C "$here" --exclude=./.git --exclude=./artifacts --exclude=./notes --exclude=__pycache__ -cf - . | tar -C "$stage" -xf -
# DEV_ENV: more KEY=VALUE pairs for the staged env, space separated (PLEH_MODE=solo runs version B of the A/B)
read -ra more <<< "${DEV_ENV:-}"
python3 "$here/scripts/stage_env.py" "$stage/submission.yaml" "COST_CAP_USD=$cap_usd" "TIME_LIMIT_SEC=$limit_sec" "${more[@]}"
# the code and commit of the start: read at the end, they named a commit made after the round began (pleh-20261214-023434)
sha=$(git -C "$here" rev-parse --short HEAD)
dirty=$(git -C "$here" status --porcelain)
tar -C "$stage" -czf "$(dirname "$stage")/code-as-run.tar.gz" .
# --attempts 1: the runner re-runs a failed trial up to 3 times by default, each one paid in full.
# --no-export: a dev round must not overwrite the entry's artifacts/ (they come from the final full run).
extra=()
if grep -q '^model_api:[[:space:]]*openai-compatible/' "$here/submission.yaml"; then
  # a model served on this machine (scripts/local_model.sh); Ollama ignores the key; LOCAL_TRIALS tasks at once
  # (match OLLAMA_NUM_PARALLEL)
  export MODEL_API_KEY="${MODEL_API_KEY:-local}"
  extra=(--model-base-url "${LOCAL_MODEL_URL:-http://localhost:11434/v1}" --trials "${LOCAL_TRIALS:-1}")
fi
# the containers go when the round ends: a diary, the full live logs and the work files of each phase stay in $out/live
(until [ -d "$out/tasks" ]; do sleep 5; done; cp "$(dirname "$stage")/code-as-run.tar.gz" "$out/"; exec python3 "$here/scripts/record_round.py" "$out") \
  > /tmp/record_round.log 2>&1 &
recorder=$!
trap 'kill "$recorder" 2>/dev/null; rm -rf "$(dirname "$stage")"' EXIT
# a wall-clock stop in case the harness's own limit fails again: one limit per batch of tasks that run at once
# (LOCAL_TRIALS; a hosted model is counted as one at a time), and 20 min for the image build and grading
n=$(tr ',' '\n' <<< "$tasks" | grep -c .)
at_once=1
[ ${#extra[@]} -gt 0 ] && at_once=${LOCAL_TRIALS:-1}
batches=$(((n + at_once - 1) / at_once))
timeout --signal=INT --kill-after=300 "$((batches * limit_sec + 1200))" \
  uv run python eval/run.py "$stage" --tasks "$tasks" --attempts 1 --no-export --env-file local.env "${extra[@]}" \
  --out "$out" || true
label=${1:-$sha}
python3 - "$here" "$out" "$label" "$tasks" "$stage" "$sha" "$dirty" <<'PY' || true
import json, os, re, sys
here, out, label, tasks, stage, sha, dirty = sys.argv[1:8]
if os.path.isdir(out):
  sub = open(os.path.join(stage, "submission.yaml")).read()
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
  meta = {"label": label, "git_sha": sha, "git_dirty": bool(dirty),
          "model_api": m_api.group(1) if m_api else "", "env": env, "tasks": tasks.split(",")}
  with open(os.path.join(out, "run_meta.json"), "w") as f:
    json.dump(meta, f, indent=2)
PY
python3 "$here/scripts/summarize.py" "$out" "$label" | tee -a "$here/EXPERIMENTS.md"
# the trace of every trial (pleh/loop/events.py), as agent/events.jsonl; a trial that logged no event is said loudly
python3 "$here/scripts/trace_events.py" --require "$out" || echo "trace_events.py: this round has a trial with no trace events" >&2
# per-run evidence on the orphan `evidence` branch (scripts/evidence.py); a failure here must not fail the round
PLE_DIR="$ple" python3 "$here/scripts/evidence.py" --push "$out" || echo "evidence.py failed; rerun: scripts/evidence.py --push $out" >&2
