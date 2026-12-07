# pleh: a phased harness for Physical Engineering's Last Exam

One model (`google-cloud/gemini-3.8-flash`), several roles in fresh conversations, sharing state through a notes
file in the task container (`/tmp/harness/notes.md`).

| Phase | Role | Ends when this share of the time is left |
|---|---|---|
| Orient | read every document; write deliverables, grading rules, requirement matrix, method, plan to the notes | 90% |
| Build | one build script writes every deliverable; a complete version early (also ends at 35% of a money cap; a missing deliverable then gets its own step) | 80% |
| Verify → fix | independent verifier recomputes and lists every HARD requirement as `R<n> \| quantity \| value \| limit \| utilization \| registered \| script`; `VERDICT: FAIL`, an audit cut short, a missing deliverable, a broken or unregistered HARD line, or an incomplete audit sends the issues back to a builder | 10% |
| Verify → optimize | each audit that ranks best so far (missing files, then HARD limits broken or unchecked, then FAIL) snapshots the deliverables; after a PASS a builder improves the objective (max 3 rounds) | 10% |
| Final check | unchecked work after the last snapshot is audited once; anything worse than the snapshot, or unaudited, restores it | |
| Rescue | deliverables still missing get one last builder step, past the money soft cap | |
| Report | writes the final message from the delivered files | 60 s |

A builder whose prompt passes `HANDOVER_TOKENS` (250k) saves its state to `/tmp/harness/handover.md` (never
over the notes) and continues in a fresh
conversation. Each step reports usage; `COST_CAP_USD` (set in `submission.yaml` `env:` for local runs only) makes
every step wrap up at 85% of the cap and stops model calls at 100%.

| Path | Purpose |
|---|---|
| `serve.py` | entrypoint |
| `pleh/orchestrator.py` | phases, time shares, snapshot and restore |
| `pleh/agent.py` | tool-calling loop, retries, wrap-up, handover |
| `pleh/tools.py` | bash, read/write/edit file, task MCP tools |
| `pleh/prompts.py` | role prompts (generic: no task is named) |
| `pleh/budget.py`, `pleh/verdict.py` | cost and time accounting, verdict parsing |
| `taskbridge.py` | the serve protocol (from the kit, unchanged) |
| `tests/` | `uv run --with pytest --with-requirements requirements.txt python -m pytest -q tests` |
| `scripts/dev3.sh` | 3-task dev round, appends to `EXPERIMENTS.md` |

Before the final dev-set run that produces `artifacts/`, remove `COST_CAP_USD` from `submission.yaml`: the
contest's models are sponsored and only the 6-hour limit applies there.
