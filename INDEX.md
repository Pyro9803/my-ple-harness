# Evidence index

One row per trial, newest run first. See README.md for what each file holds.

| run | date | label | sha | model | task | score | cost | min | status | digest |
|---|---|---|---|---|---|---|---|---|---|---|
| pleh-20261206-132824 | 2026-12-06 | deepseek-flash-first | 991fa7b | openai-compatible/deepseek-v4.1-flash | seismic-diaphragm-shear | 0.000 | $0.01 | 2 | evaluator: CancelledError | [digest](runs/pleh-20261206-132824/seismic-diaphragm-shear.md) |
| pleh-20261206-121721 | 2026-12-06 | qwen35-9b-first | 991fa7b | openai-compatible/qwen3.5:9b-np | seismic-diaphragm-shear | 0.000 | $0.00 | 68 | ok; bad_deliverables_list, context_full, nothing_built, reply_cut | [digest](runs/pleh-20261206-121721/seismic-diaphragm-shear.md) |
| pleh-20261206-111457 | 2026-12-06 | qwen35-latest-tested | 991fa7b | openai-compatible/qwen3.5:4b-np | seismic-diaphragm-shear | 0.000 | $0.00 | 56 | evaluator: CancelledError; bad_deliverables_list, context_full, no_notes, reply_cut | [digest](runs/pleh-20261206-111457/seismic-diaphragm-shear.md) |
| pleh-20261206-172656 | 2026-12-06 | local qwen3.5:4b-np thinking 48k, context-full fix | b0fad03 | openai-compatible/qwen3.5:4b-np | seismic-diaphragm-shear | 0.000 | $0.00 | 31 | ok; bad_deliverables_list, context_full, no_notes, nothing_built, reply_cut | [digest](runs/pleh-20261206-172656/seismic-diaphragm-shear.md) |
| pleh-20261206-165124 | 2026-12-06 | local qwen3.5:4b-np thinking, doc extraction + symptoms | f3ce128 | openai-compatible/qwen3.5:4b-np | seismic-diaphragm-shear | 0.000 | $0.00 | 30 | ok; bad_deliverables_list, no_notes, nothing_built, reply_cut | [digest](runs/pleh-20261206-165124/seismic-diaphragm-shear.md) |
| pleh-20261206-145322 | 2026-12-06 | local qwen3:4b-instruct-np, HARD checks + bounded build | e9cd2f6 | openai-compatible/qwen3:4b-instruct-np | seismic-diaphragm-shear | 0.000 | $0.00 | 89 | ok | [digest](runs/pleh-20261206-145322/seismic-diaphragm-shear.md) |
| pleh-20261206-123631 | 2026-12-06 | unlabeled |  | openai-compatible/qwen3:4b-instruct | data-hall-device-takeoff | 0.000 | $0.00 | 90 | ok | [digest](runs/pleh-20261206-123631/data-hall-device-takeoff.md) |
| pleh-20261206-123631 | 2026-12-06 | unlabeled |  | openai-compatible/qwen3:4b-instruct | seismic-diaphragm-shear | 0.000 | $0.00 | 0 | not run | [digest](runs/pleh-20261206-123631/seismic-diaphragm-shear.md) |
| pleh-20261206-111707 | 2026-12-06 | local granite4:micro x2 plumbing | 289d04b | openai-compatible/granite4:micro | seismic-diaphragm-shear | 0.000 | $0.00 | 48 | ok | [digest](runs/pleh-20261206-111707/seismic-diaphragm-shear.md) |
| pleh-20261206-111707 | 2026-12-06 | local granite4:micro x2 plumbing | 289d04b | openai-compatible/granite4:micro | data-hall-device-takeoff | 0.000 | $0.00 | 61 | ok | [digest](runs/pleh-20261206-111707/data-hall-device-takeoff.md) |
| pleh-20261206-093513 | 2026-12-06 | local qwen3:4b plumbing |  | openai-compatible/qwen3:4b | seismic-diaphragm-shear | 0.000 | $0.00 | 90 | ok | [digest](runs/pleh-20261206-093513/seismic-diaphragm-shear.md) |
| pleh-20261206-080822 | 2026-12-06 | unlabeled |  | google-cloud/gemini-3.8-flash | seismic-diaphragm-shear | 0.000 | $1.89 | 33 | ok | [digest](runs/pleh-20261206-080822/seismic-diaphragm-shear.md) |
| pleh-20261206-080822 | 2026-12-06 | unlabeled |  | google-cloud/gemini-3.8-flash | data-hall-device-takeoff | 0.000 | $1.92 | 31 | ok | [digest](runs/pleh-20261206-080822/data-hall-device-takeoff.md) |
| pleh-20261206-080822 | 2026-12-06 | unlabeled |  | google-cloud/gemini-3.8-flash | heat-rejection-life-cycle-cost | 0.000 | $0.89 | 12 | evaluator: RuntimeError | [digest](runs/pleh-20261206-080822/heat-rejection-life-cycle-cost.md) |
| pleh-20261205-215958 | 2026-12-06 | v2 handover-fix |  | google-cloud/gemini-3.8-flash | wind-diaphragm-shear | 0.154 | $13.29 | 309 | ok | [digest](runs/pleh-20261205-215958/wind-diaphragm-shear.md) |
| pleh-20261205-215958 | 2026-12-06 | v2 handover-fix |  | google-cloud/gemini-3.8-flash | lv-cable-sizing | 0.000 | $11.16 | 251 | grader failed: GRADER FAILED: the in-grader judge did not answer: judge_status=' | [digest](runs/pleh-20261205-215958/lv-cable-sizing.md) |
| pleh-20261205-215958 | 2026-12-06 | v2 handover-fix |  | google-cloud/gemini-3.8-flash | fire-solve-convergence | 0.000 | $5.96 | 107 | grader failed: GRADER FAILED: judge failed: {"error":{"message":"litellm.RateLim | [digest](runs/pleh-20261205-215958/fire-solve-convergence.md) |
| pleh-20261205-193350 | 2026-12-05 | v1 phased (stopped at ~90 min) |  | google-cloud/gemini-3.8-flash | wind-diaphragm-shear | 0.000 | $3.83 | 91 | evaluator: CancelledError | [digest](runs/pleh-20261205-193350/wind-diaphragm-shear.md) |
| pleh-20261205-193350 | 2026-12-05 | v1 phased (stopped at ~90 min) |  | google-cloud/gemini-3.8-flash | lv-cable-sizing | 0.000 | $4.71 | 90 | evaluator: CancelledError | [digest](runs/pleh-20261205-193350/lv-cable-sizing.md) |
| pleh-20261205-193350 | 2026-12-05 | v1 phased (stopped at ~90 min) |  | google-cloud/gemini-3.8-flash | fire-solve-convergence | 0.000 | $0.00 | 0 | not run | [digest](runs/pleh-20261205-193350/fire-solve-convergence.md) |
| my-ple-harness-20261205-170334 | 2026-12-05 | unlabeled |  | google-cloud/gemini-3.8-flash | wind-diaphragm-shear | 0.133 | $3.16 | 52 | ok | [digest](runs/my-ple-harness-20261205-170334/wind-diaphragm-shear.md) |
