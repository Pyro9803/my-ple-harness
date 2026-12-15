# pleh: a phased harness for Physical Engineering's Last Exam

One model (`google-cloud/gemini-3.8-flash`), several roles in fresh conversations, sharing state through a notes
file in the task container (`/tmp/harness/notes.md`).

| Phase | Role | Ends when this share of the time is left |
|---|---|---|
| Orient | read every document; write deliverables, grading rules, requirement matrix, method, plan to the notes | 90% |
| Build | one build script writes every deliverable; a complete version early (also ends at 35% of a money cap; a missing deliverable then gets its own step) | 80% |
| Verify → fix | the harness runs `agy-entry/selfcheck.py` (task-blind: broken or empty files, template drift, overlapping solids in IFC) and gives its output to the verifier; each PROBLEM fails the audit and goes to the fixer. The independent verifier recomputes and lists every HARD requirement as `R<n> \| quantity \| value \| limit \| utilization \| registered \| script`; `VERDICT: FAIL`, an audit cut short, a missing deliverable, a broken or unregistered HARD line, or an incomplete audit sends the issues back to a builder | 10% |
| Verify → optimize | each audit that ranks best so far (missing files, then HARD limits broken or unchecked, then FAIL) snapshots the deliverables; after a PASS a builder improves the objective (max 3 rounds) | 10% |
| Final check | unchecked work after the last snapshot is audited once; anything worse than the snapshot, or unaudited, restores it | |
| Rescue | deliverables still missing get one last builder step, past the money soft cap | |
| Report | writes the final message from the delivered files | 60 s |

A builder whose prompt passes `HANDOVER_TOKENS` (250k) saves its state to `/tmp/harness/handover.md` (never
over the notes) and continues in a fresh
conversation. Each step reports usage; `COST_CAP_USD` (set in `submission.yaml` `env:` for local runs only) makes
every step wrap up at 85% of the cap and stops model calls at 100%.

`pleh/` is grouped by what each part does around the model:

| Group | Path | Purpose |
|---|---|---|
| context: what enters the model's context | `pleh/context/roles/*.md` | role prompts: common, orient, build, verify, report (generic: no task is named) |
| | `pleh/context/followups/*.md` | messages sent mid-step: fix, optimize, rescue, write now, audit gaps, HARD list, continue |
| | `pleh/context/prompts.py`, `paths.py` | reads the prompt files; paths of the state files in the task container |
| tools: what the model can call | `pleh/tools/toolbox.py` | bash, read/write/edit file, the task's MCP tools |
| | `pleh/tools/documents.py` | what `read_file` shows for PDF, XLSX, DOCX, DXF, IFC and images |
| | `pleh/tools/helpers/` | `normative.py`, `conform.py`, copied into the task container |
| loop: around every model call | `pleh/loop/agent.py` | tool-calling loop, retries, wrap-up, handover |
| | `pleh/loop/budget.py` | time and money |
| | `pleh/loop/events.py`, `live.py`, `symptoms.py` | trace events, live telemetry, signs of trouble |
| phases: when a fresh conversation starts | `pleh/phases/orchestrator.py` | orient, build, verify, fix, optimize, report; snapshot and restore |
| | `pleh/phases/verdict.py` | reading the verifier's report |

| Path | Purpose |
|---|---|
| `serve.py` | entrypoint |
| `taskbridge.py` | the serve protocol (from the kit, unchanged) |
| `tests/` | `uv run --with pytest --with-requirements requirements.txt python -m pytest -q tests` |
| `scripts/dev3.sh` | 3-task dev round, appends to `EXPERIMENTS.md` |

Before the final dev-set run that produces `artifacts/`, remove `COST_CAP_USD` from `submission.yaml`: the
contest's models are sponsored and only the 6-hour limit applies there.
