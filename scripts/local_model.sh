#!/usr/bin/env bash
# Serves a small open model with Ollama for free plumbing runs (../ple/docs/local-models.md); not for scores.
# Listens on the Docker bridge only: task containers reach it as host.docker.internal, the LAN cannot.
# Usage: scripts/local_model.sh
# First time, against the same OLLAMA_HOST: ollama pull qwen3.5:4b, then cap each reply (Ollama ignores
# max_completion_tokens on /v1, and a looping reply ran 30 min):
# and give it 48k of context (the most that stays on a 6 GB GPU; HANDOVER_TOKENS in submission.yaml follows it):
#   printf 'FROM qwen3.5:4b\nPARAMETER num_predict 6000\nPARAMETER num_ctx 49152\n' > Modelfile && ollama create qwen3.5:4b-np -f Modelfile
set -euo pipefail
export OLLAMA_HOST=${OLLAMA_HOST:-172.17.0.1:11434}
export OLLAMA_CONTEXT_LENGTH=${OLLAMA_CONTEXT_LENGTH:-32768}  # per slot; qwen3.5:4b q4 + q4 KV, one slot: 3.2 GB, all on a 6 GB GPU
export OLLAMA_NUM_PARALLEL=${OLLAMA_NUM_PARALLEL:-1}  # one task at a time: a 4B model with two slots spills to CPU
export OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q4_0 OLLAMA_KEEP_ALIVE=-1
exec ollama serve
