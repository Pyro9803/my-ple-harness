# CLAUDE.md

`pleh` is a harness (WebSocket server) entered in the Kaggle / ple-bench competition "Physical Engineering's Last
Exam". The evaluator connects once per task; the harness drives the model through the task with
`exec`/`read_file`/`write_file` requests that run inside the task container. The goal is the highest score on the 56
**hidden** test tasks. The 29 public dev tasks are only a measuring stick: never tune for one of them. The kit, the
dev-set runner and the docs (`docs/rules.md`, `docs/protocol.md`, `kit/README.md`) are in the sibling checkout `../ple`.

## Commands

```bash
uv run --with pytest --with-requirements requirements.txt python -m pytest -q tests   # CI runs the same
cd ../ple && set -a && . ./local.env && set +a && uv run python -m kit check ../my-ple-harness   # full entry check
scripts/dev3.sh "<label>"          # dev round (TASKS=id,id; PLE_DIR); appends rows to EXPERIMENTS.md
python3 scripts/calibrate.py       # each trial's audits against what its grader found
uv run --with duckdb python scripts/trace_events.py --sql "select phase, sum(seconds) from calls group by all"
python3 scripts/dashboard.py       # every trial, live; --h2 adds Harness² rollouts
```

Each `pleh/` package's `__init__.py` says what belongs in it. Role prompts are `pleh/context/roles/*.md` (after
`common.md`), mid-step messages `pleh/context/followups/*.md`.

## Judgment calls

- Read the evidence before changing the harness (branch `evidence`: `git show origin/evidence:INDEX.md`, one digest
  per trial), and diagnose mechanisms across trials, never one task. In a trial, start with
  `grep -E 'phase|SYMPTOM'` on `agent/my-ple-harness.txt`, or its `agent/events.jsonl`.
- Keep a change only after comparing score **and** cost in `EXPERIMENTS.md`.
- Checks tasks score `0.4·p + 0.6·G·O'`, and `G` is 0 when any hard constraint fails: feasibility before optimising.
  Where a task grades through a register, a met constraint counts only if it is registered.
- Prompts stay generic across mechanical, civil, electrical and structural tasks and across `checks`,
  `checks-judge` and `rubric` grading: no task-specific branching, no hard-coded answers. `tests/test_rules.py`
  catches task ids, network clients and grader paths in the code, not task-shaped wording.
- `artifacts/` must come from `eval/run.py` on this exact harness and `model_api`. Before that run, set `model_api`
  to the entry's `google-cloud/` model and remove every dev-only `env:` line of `submission.yaml` (`COST_CAP_USD`,
  `MODEL_METERED` and the local-model ones `tests/test_submission.py` names).
- Local runs bill the user's GCP project; the model proxy from `../ple/local.env` must be up.
