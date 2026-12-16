# pleh-20261216-040157 / frame-extension-method

## Outcome

- score: 0.5949  reward: 0.5949
- status: ok (kind ok)
- grader exec_status: None
- minutes: 79.3  cost: $0.21
- tokens: {"cache": 20131456, "input": 20418777, "output": 183165}
- symptoms: none

## Grader

verifier/metrics.json:

```text
(missing)
```

verifier/test-stdout.txt (last 0 of 0 bytes):

```text
(empty)
```

## Timeline

```text
harness: model deepseek-v4.1-flash, effort max, cap 2.0
harness: phase solve: spent $0.000 of $2.00; tokens in 0 (cached 0), out 0; 1 s elapsed
harness: cost: spent $0.020 of $2.00; tokens in 282,354 (cached 219,904), out 16,887; 172 s elapsed
harness: cost: spent $0.043 of $2.00; tokens in 1,126,801 (cached 1,030,400), out 41,680; 437 s elapsed
harness: cost: spent $0.058 of $2.00; tokens in 2,181,802 (cached 2,066,816), out 57,971; 642 s elapsed
harness: cost: spent $0.088 of $2.00; tokens in 3,490,575 (cached 3,340,544), out 91,646; 1040 s elapsed
harness: cost: spent $0.098 of $2.00; tokens in 5,053,049 (cached 4,888,960), out 98,454; 1404 s elapsed
harness: cost: spent $0.109 of $2.00; tokens in 6,704,894 (cached 6,530,944), out 105,640; 2050 s elapsed
harness: cost: spent $0.122 of $2.00; tokens in 8,460,718 (cached 8,275,072), out 115,705; 2598 s elapsed
harness: cost: spent $0.134 of $2.00; tokens in 10,348,067 (cached 10,146,688), out 121,430; 3168 s elapsed
harness: step ends (done): The submission is complete and verified. Final summary: ## Delivered `/filesystem/field_eng__constructability_4d__blind/output/submission.zip` (six files at the archive root): | File | Content | |---|---| | `const
harness: phase check: spent $0.138 of $2.00; tokens in 11,138,156 (cached 10,933,120), out 124,094; 3222 s elapsed
harness: cost: spent $0.158 of $2.00; tokens in 12,430,054 (cached 12,198,912), out 143,764; 3470 s elapsed
harness: cost: spent $0.173 of $2.00; tokens in 14,747,136 (cached 14,502,784), out 154,403; 4296 s elapsed
harness: step ends (done): All reviewer steps are done and the ledger is written. Final state below. ## 1. Required files, fields and tables — confirmed on disk (all six in `output/submission.zip`) | File | Required content | As delivered |
harness: phase fix: spent $0.182 of $2.00; tokens in 16,200,328 (cached 15,948,544), out 161,229; 4406 s elapsed
harness: cost: spent $0.190 of $2.00; tokens in 17,208,246 (cached 16,944,896), out 165,926; 4488 s elapsed
harness: cost: spent $0.209 of $2.00; tokens in 19,861,833 (cached 19,578,496), out 180,421; 4710 s elapsed
harness: step ends (done): All PROBLEMs are cleared and the checks are green. ## What the PROBLEM was and how it was fixed **PROBLEM `limits.csv: 175 of 175 register limits have no ledger line`** — my ledger was keyed by *my own* clause lab
harness: done: spent $0.213 of $2.00; tokens in 20,418,777 (cached 20,131,456), out 183,165; 4751 s elapsed
```

## Last verifier report

(not logged)

## Notes at the end

Whole file: frame-extension-method.notes.md

```text
(empty)
```

## Deliverables

| path | bytes | at the end |
|---|---|---|
| filesystem/field_eng__constructability_4d__blind/output/submission.zip | 24950 | yes |
| filesystem/filesystem/field_eng__constructability_4d__blind/output/submission.zip |  | MISSING |

Harness listing before the report:

```text
/filesystem/field_eng__constructability_4d__blind/output/submission.zip

--- sizes (missing = not on disk)
-rw-r--r-- 1 root root 24950 Dec 16 05:21 /filesystem/field_eng__constructability_4d__blind/output/submission.zip
--- scratch
-rw-r--r-- 1 root root  9205 Dec 16 04:03 /tmp/harness/bin/conform.py
-rw-r--r-- 1 root root  4166 Dec 16 04:03 /tmp/harness/bin/normative.py
-rw-r--r-- 1 root root 32395 Dec 16 04:03 /tmp/harness/bin/selfcheck.py
-rw-r--r-- 1 root root     0 Dec 16 04:03 /tmp/harness/bin/start
-rw-r--r-- 1 root root 13248 Dec 16 04:03 /tmp/harness/bin/task.md
-rw-r--r-- 1 root root    72 Dec 16 05:22 /tmp/harness/deliverables.txt
-rw-r--r-- 1 root root   688 Dec 16 04:33 /tmp/harness/work/best2_401.json
-rw-r--r-- 1 root root   689 Dec 16 04:33 /tmp/harness/work/best2_402.json
-rw-r--r-- 1 root root   690 Dec 16 04:33 /tmp/harness/work/best2_403.json
-rw-r--r-- 1 root root   689 Dec 16 04:39 /tmp/harness/work/best3_501.json
-rw-r--r-- 1 root root   687 Dec 16 04:39 /tmp/harness/work/best3_502.json
-rw-r--r-- 1 root root   688 Dec 16 04:39 /tmp/harness/work/best3_503.json
-rw-r--r-- 1 root root   688 Dec 16 04:43 /tmp/harness/work/best4_601.json
-rw-r--r-- 1 root root   688 Dec 16 04:43 /tmp/harness/work/best4_602.json
-rw-r--r-- 1 root root   687 Dec 16 04:43 /tmp/harness/work/best4_603.json
-rw-r--r-- 1 root root   687 Dec 16 04:48 /tmp/harness/work/best5_701.json
-rw-r--r-- 1 root root   687 Dec 16 04:48 /tmp/harness/work/best5_702.json
-rw-r--r-- 1 root root  
[... 3356 bytes clipped ...]
-rw-r--r-- 1 root root   410 Dec 16 05:09 /tmp/harness/work/log8_113.txt
-rw-r--r-- 1 root root    88 Dec 16 05:13 /tmp/harness/work/log9_121.txt
-rw-r--r-- 1 root root   208 Dec 16 05:13 /tmp/harness/work/log9_122.txt
-rw-r--r-- 1 root root    72 Dec 16 05:13 /tmp/harness/work/log9_123.txt
-rw-r--r-- 1 root root   447 Dec 16 04:28 /tmp/harness/work/log_101.txt
-rw-r--r-- 1 root root   258 Dec 16 04:28 /tmp/harness/work/log_202.txt
-rw-r--r-- 1 root root   331 Dec 16 04:28 /tmp/harness/work/log_303.txt
-rw-r--r-- 1 root root  8361 Dec 16 05:01 /tmp/harness/work/model.py
-rw-r--r-- 1 root root   346 Dec 16 04:21 /tmp/harness/work/s1.log
-rw-r--r-- 1 root root   314 Dec 16 04:21 /tmp/harness/work/s2.log
-rw-r--r-- 1 root root  8348 Dec 16 04:11 /tmp/harness/work/sched.py
-rw-r--r-- 1 root root  3337 Dec 16 04:13 /tmp/harness/work/search.py
-rw-r--r-- 1 root root  3463 Dec 16 04:27 /tmp/harness/work/solve.py
-rw-r--r-- 1 root root  3674 Dec 16 05:10 /tmp/harness/work/solve2.py
-rw-r--r-- 1 root root 38495 Dec 16 04:56 /tmp/harness/zipcheck/constraint_register.csv
-rw-r--r-- 1 root root 22248 Dec 16 04:56 /tmp/harness/zipcheck/construction_sequence.csv
-rw-r--r-- 1 root root  6565 Dec 16 04:56 /tmp/harness/zipcheck/method_note.md
-rw-r--r-- 1 root root  1800 Dec 16 04:56 /tmp/harness/zipcheck/occupancy_report.csv
-rw-r--r-- 1 root root  2424 Dec 16 04:56 /tmp/harness/zipcheck/stability_check.csv
-rw-r--r-- 1 root root 82367 Dec 16 04:56 /tmp/harness/zipcheck/temporary_works.json
```

## Final message head

```text
All PROBLEMs are cleared and the checks are green.

## What the PROBLEM was and how it was fixed

**PROBLEM `limits.csv: 175 of 175 register limits have no ledger line`** — my ledger was keyed by *my own* clause labels (`TWP-09 4.1 / 1926.451(a)(1)`), so none of the 175 numeric limits registered in `constraint_register.csv` had a line with the register's clause text.

**Fix:** rewrote the ledger generator (`/tmp/review_scripts/ledger_final.py`) so that, after computing the 49 detailed engineering checks, it emits **one line per register limit whose clause text is identical to the register's**, 230 lines in all, each with clause, requirement, limit, elements checked, worst delivered value, margin and a `PASS` / `N/A` verdict. Every line is met (0 not-MET).

## Further fixes made in this round (kept all earlier ones)

- **47 register rows carried no number** (the checker ignores a row with an empty value): each now states the number it leads to — 2.4 → 3 600 sf, 5.4 → 1 000 lb/bay medium duty, 6.5 → 42 zone-lift drawings, 9.1 → 13 674 lb heaviest pick, plus 6.1, 6.2, 6.3, 7.1, 8.3, 8.4, 9.2, 10.1, the CFR rows and the definition row. No row is empty now.
- **26 more applicable adopted-CFR / TWP rows added**: 1926.703(b)(2)–(b)(7), 1926.250(a)(1), (a)(2)(ii), (a)(2), (a)(3), 1926.34(b), 1926.1408(a), (a)(1), (a)(1)(ii), (b), (b)(2), (b)(4), (b)(4)(ii), (b)(4)(iii), (e), TWP‑09 9.2 hazard assessment. Register 320 → **326 rows**.
- Metric equivalents added in the units of the 1926.451(g)(1) and 1926.451(c)(1)(ii) rows.

## NOTEs I judge are not problems (with the governing text)

1. **Six blank `tie_levels_ft`** (L2-Z-E‑N/S, F‑N/S, G‑N/S). TWP‑09 4.4: *“A scaffold with a height to base width ratio of more than **four to one** shall be restrained from tipping by guying, tying or bracing…”*. Those six SF‑5 scaffolds are 18.75 ft / 5.0 ft = **3.75 : 1**, below the threshold, so no tie is required and an empty list is the correct statement of the design. All 36 scaffolds above 4:1 carry ties at the clause levels.
2. **CFR clauses with no row.** The remainder are suspension scaffolds, hoist/rope/counterweight paragraphs (1926.451(a)(2)–(a)(5), (d)(3)–(d)(12), (i)), the ladder‑jack and plastering exceptions ((b)(2)(i)/(ii), (b)(3)(ii)), and the training/spotter/electrical paragraphs of 1926.1408 — their subject does not occur in this work (no suspension scaffold, hoist, plastering, ladder jack or articulated boom; the crane works under Option (3) with a dedicated spotter, 1926.1408(b)(4)(ii) registered).
3. **“cited clauses that print numbers no row gives: 1926.451(g)(1): 3.1 | 1926.451(c)(1)(ii): 0.91, 6.1, 7.9, 9.1”** — these are the metric conversions printed in the CFR text (10 ft = 3.1 m, 3 ft = 0.91 m, 20 ft = 6.1 m, 26 ft = 7.9 m, 30 ft = 9.1 m); the imperial limits are the register values and the metric equivalents sit in the unit column.
4. **28 rows “give words and no number”** — `stair_core: y
[... 1607 bytes clipped]
```

## Sources

- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-040157/attempt1/jobs/dev/frame-extension-method__AUd2qcZ/agent/my-ple-harness.txt
- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-040157/attempt1/jobs/dev/frame-extension-method__AUd2qcZ/agent/trajectory.json
- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-040157/attempt1/jobs/dev/frame-extension-method__AUd2qcZ/verifier/test-stdout.txt
- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-040157/attempt1/jobs/dev/frame-extension-method__AUd2qcZ/deliverables/final_message.md
- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-040157/attempt1/jobs/dev/frame-extension-method__AUd2qcZ/deliverables/capture.json
- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-040157/attempt1/jobs/dev/frame-extension-method__AUd2qcZ/result.json
