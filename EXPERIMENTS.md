# Experiments

One row per task per dev round (`scripts/dev3.sh "<label>"`). Cost is estimated from token counts.

| Version | Task | Score | Cost | Time | Status |
|---|---|---|---|---|---|
| baseline plan-verify | wind-diaphragm-shear | 0.133 | $1.00 | 52 min | ok |
| v1 phased (stopped at ~90 min) | wind-diaphragm-shear | - | $1.11 | 91 min | evaluator: CancelledError |
| v1 phased (stopped at ~90 min) | lv-cable-sizing | - | $1.44 | 90 min | evaluator: CancelledError |
| v1 phased (stopped at ~90 min) | fire-solve-convergence | - | $0.00 | 0 min | not run |
| v1 phased (stopped at ~90 min) | **mean** | - | $2.55 | | pleh-20261205-193350 |
