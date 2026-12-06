# Experiments

One row per task per dev round (`scripts/dev3.sh "<label>"`). Cost is estimated from token counts.

| Version | Task | Score | Cost | Time | Status |
|---|---|---|---|---|---|
| baseline plan-verify | wind-diaphragm-shear | 0.133 | $3.16 | 52 min | ok |
| v1 phased (stopped at ~90 min) | wind-diaphragm-shear | - | ~$3.7 | 91 min | evaluator: CancelledError |
| v1 phased (stopped at ~90 min) | lv-cable-sizing | - | ~$4.8 | 90 min | evaluator: CancelledError |
| v1 phased (stopped at ~90 min) | fire-solve-convergence | - | $0.00 | 0 min | not run |
| v1 phased (stopped at ~90 min) | **mean** | - | $8.54 | | pleh-20261205-193350 |
| v2 handover-fix | wind-diaphragm-shear | 0.154 | $13.29 | 309 min | ok (infeasible: max drift 0.594 in > 0.55; verifier passed it) |
| v2 handover-fix | lv-cable-sizing | - | $11.16 | 251 min | judge 429 quota; without judge all engineering families pass, register recall 0.63 |
| v2 handover-fix | fire-solve-convergence | - | $5.96 | 107 min | judge 429 quota (auto-retried attempt2 after its first trial was killed) |
| v2 handover-fix | **total** | - | $30.41 | | pleh-20261205-215958; costs at real Vertex prices (rows above corrected too) |
| local qwen3:4b plumbing | seismic-diaphragm-shear | 0.000 | $0.00 | 90 min | ok |
| local qwen3:4b plumbing | **mean** | **0.000** | $0.00 | | pleh-20261206-093513 |
| local granite4:micro x2 plumbing | seismic-diaphragm-shear | 0.000 | $0.00 | 48 min | ok |
| local granite4:micro x2 plumbing | data-hall-device-takeoff | 0.000 | $0.00 | 61 min | ok |
| local granite4:micro x2 plumbing | **mean** | **0.000** | $0.00 | | pleh-20261206-111707 |
| local qwen3:4b-instruct-np, HARD checks + bounded build | seismic-diaphragm-shear | 0.000 | $0.00 | 89 min | ok |
| local qwen3:4b-instruct-np, HARD checks + bounded build | **mean** | **0.000** | $0.00 | | pleh-20261206-145322 |
| local qwen3.5:4b-np thinking, doc extraction + symptoms | seismic-diaphragm-shear | 0.000 | $0.00 | 30 min | ok; bad_deliverables_list, no_notes, nothing_built, reply_cut |
| local qwen3.5:4b-np thinking, doc extraction + symptoms | **mean** | **0.000** | $0.00 | | pleh-20261206-165124 |
| local qwen3.5:4b-np thinking 48k, context-full fix | seismic-diaphragm-shear | 0.000 | $0.00 | 31 min | ok; bad_deliverables_list, context_full, no_notes, nothing_built, reply_cut |
| local qwen3.5:4b-np thinking 48k, context-full fix | **mean** | **0.000** | $0.00 | | pleh-20261206-172656 |
