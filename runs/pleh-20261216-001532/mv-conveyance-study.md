# pleh-20261216-001532 / mv-conveyance-study

## Outcome

- score: 0.316643  reward: 0.316643
- status: ok (kind ok)
- grader exec_status: ok
- minutes: 67.7  cost: $0.49
- tokens: {"cache": 55551616, "input": 56315212, "output": 350326}
- symptoms: none

## Grader

verifier/metrics.json:

```text
{
  "combined_score": 0.13578736922258616,
  "parse_ok": true,
  "split": "heldout",
  "exec_status": "ok",
  "items": [
    "C01",
    "C02",
    "C04",
    "C05",
    "C06"
  ],
  "parse_errors": [],
  "mean_p": 0.82066,
  "hard_pass_rate": 0.2,
  "full_compliance_rate": 0.0,
  "objective_raw": 0.10776,
  "objective_calibrated": 0.0,
  "mean_objective": 0.0,
  "register_recall_hard": 0.7435897435897436,
  "register_missing_hard": [
    "R01",
    "R02",
    "R03",
    "R04",
    "R10",
    "R13",
    "R26",
    "R28",
    "R29",
    "R32"
  ],
  "register_wrong_rows": 0,
  "register_wrong_row_kinds": [],
  "register_rows_filed": 294,
  "findings_found": {
    "S11_find_wage_mod": true,
    "S12_find_swbp": true,
    "S13_find_soil_type": true,
    "S14_find_water_depth": true,
    "S15_find_pickup": true,
    "S16_find_acf": false,
    "S17_find_tree_survey": true
  },
  "families_satisfied": {
    "H01_methods_permitted": 1.0,
    "H02_route_separation": 1.0,
    "H03_depth_encasement_space": 0.2,
    "H04_ampacity": 1.0,
    "H05_pulling_spans": 1.0,
    "H06_fill_jam": 1.0,
    "H07_structures": 0.8,
    "H08_redundancy": 1.0,
    "H09_excavation": 1.0,
    "H10_short_circuit": 1.0,
    "H11_tree_protection": 1.0,
    "S01_takeoff": 0.8,
    "S02_labor_hours": 0.0,
    "S03_labor_rates": 0.8,
    "S04_equipment": 0.8,
    "S05_material": 0.8,
    "S06_rollup": 0.8,
    "S07_alternatives": 0.4,
    "S08_recommendation": 0.8,
    "S09_report": 1.0,
    "S10_formulas_live": 1.0,
    "S11_find_wage_mod": 1.0,
    "S12_find_swbp": 1.0,
    "S13_find_soil_type": 1.0,
    "S14_find_water_depth": 1.0,
    "S15_find_pickup": 1.0,
    "S16_find_acf": 0.0,
    "S17_find_tree_survey": 1.0
  },
  "families_registered": {
    "R01": false,
    "R02": false,
    "R03": false,
    "R04": false,
    "R05": true,
    "R06": true,
    "R07": true,
    "R08": true,
    "R09": true,
    "R10": false,
    "R11": true,
    "R12": true,
    "R13": false,
    "R14": true,
    "R15": true,
    "R16": true,
    "R17": true,
    "R18": true,
    "R19": true,
    "R20": true,
    "R21": true,
    "R22": true,
    "R23": true,
    "R24": true,
    "R25": true,
    "R26": false,
    "R27": true,
    "R28": false,
    "R29": false,
    "R30": true,
    "R31": true,
    "R32": false,
    "R33": true,
    "R34": true,
    "R35": true,
    "R36": true,
    "R37": true,
    "R40": true,
    "R41": true,
    "R38": true,
    "R39": true
  },
  "bond_rate": 0.012055109121990827,
  "per_item": {
    "C01": {
      "score": 0.159439,
      "P": 1,
      "p": 0.8929,
      "G": 0,
      "A": 0,
      "O_raw": 0.0,
      "O": 0.0,
      "cost_usd": null,
      "lower_bound_usd": 176199.39,
      "failed": [
        "H03_depth_encasement_space",
        "S02_labor_hours",
        "S16_find_acf"
      ],
      "register_missing": [
        "R01",
        "R02",
        "R03",
        "R04",
        "R10",
        "R13",
        "R26",
        "R32"
      ],
      "notes": {
        "H01_methods_permitted": "ok",
        "H02_route_separation": "ok",
        "H03_depth_encasement_space": "duct arrangement",
        "H04_ampacity": "332 A x 2 vs 640",
        "H05_pulling_spans": "ok",
        "H06_fill_jam": "ok",
        "H07_structures": "ok",
        "H08_redundancy": "ok",
        "H09_excavation": "ok",
        "H10_short_circuit": "500 33.3 kA vs 16.5 kA",
        "H11_tree_protection": "ok",
        "S01_takeoff": "ok",
        "S02_labor_hours": "OH STRING MH 74.5344 vs 44.15",
        "S03_labor_rates": "ok",
        "S04_equipment": "ok",
        "S05_material": "ok",
        "S06_rollup": "ok",
        "S07_alternatives": "ok",
        "S08_recommendation": "ok",
        "S09_report": "ok",
        "S10_formulas_live": "{'formulas': True, 'propagates': True}"
      }
    },
    "C02": {
      "score": 0.146939,
      "P": 1,
      "p": 0.8571,
      "G": 0,
      "A": 0,
      "O_raw": 0.0,
      "O": 0.0,
      "cost_usd": null,
      "lower_bound_usd": 163999.8,
      "failed": [
        "H03_depth_encasement_space",
        "H07_structures",
        "S02_labor_hours",
        "S16_find_acf"
      ],
      "register_missing": [
        "R01",
        "R02",
        "R03",
        "R04",
        "R10",
        "R13",
        "R26",
        "R32"
      ],
      "notes": {
        "H01_methods_permitted": "ok",
        "H02_route_separation": "ok",
        "H03_depth_encasement_space": "duct arrangement",
        "H04_ampacity": "332 A x 2 vs 560",
        "H05_pulling_spans": "ok",
        "H06_fill_jam": "ok",
        "H07_structures": "structure spacing C02-MH2-C02-MH3 460 ft",
        "H08_redundancy": "ok",
        "H09_excavation": "ok",
        "H10_short_circuit": "500 33.3 kA vs 16.5 kA",
        "H11_tree_protection": "ok",
        "S01_takeoff": "ok",
        "S02_labor_hours": "OH STRING MH 101.8281 vs 60.32",
        "S03_labor_rates": "ok",
        "S04_equipment": "ok",
        "S05_material": "ok",
        "S06_rollup": "ok",
        "S07_alternatives": "ok",
        "S08_recommendation": "ok",
        "S09_report": "ok",
        "S10_formulas_live": "{'formulas': True, 'propagates': True}"
      }
    },
    "C04": {
      "score": 0.14513,
      "P": 1,
      "p": 0.8519,
      "G": 0,
      "A": 0,
      "O_raw": 0.0,
      "O": 0.0,
      "cost_usd": null,
      "lower_bound_usd": 88133.27,
      "failed": [
        "H03_depth_encasement_space",
        "S02_labor_hours",
        "S07_alternatives",
        "S16_find_acf"
      ],
      "register_missing": [
        "R01",
        "R02",
        "R03",
        "R04",
        "R10",
        "R13",
        "R26",
        "R32"
      ],
      "notes": {
        "H01_methods_permitted": "ok",
        "H02_route_separation": "ok",
        "H03_depth_encasement_space": "duct arrangement",
        "H04_ampacity": "330 A x 1 vs 60",
        "H05_pulling_spans": "ok",
        "H06_fill_jam": "ok",
        "H07_structures": "ok",
        "H09_excavation": "ok",
        "H10_short_circuit": "250 16.6 kA vs 14.2 kA",
        "H11_tree_protection": "ok",
        "S01_takeoff": "ok",
        "S02_labor_hours": "OH STRING MH 105.8463 vs 62.70",
        "S03_labor_rates": "ok",
        "S04_equipment": "ok",
        "S05_material": "ok",
        "S06_rollup": "ok",
        "S07_alternatives": "OH priced below the certified bound (80756.18 < 88133)",
        "S08_recommendation": "ok",
        "S09_report": "ok",
        "S10_formulas_live": "{'formulas': True, 'propagates': True}"
      }
    },
    "C05": {
      "score": 0.09248,
      "P": 1,
      "p": 0.68,
      "G": 1,
      "A": 0,
      "O_raw": 0.5388,
      "O": 0.0,
      "cost_usd": 170139.03,
      "lower_bound_usd": 91679.0,
      "failed": [
        "S01_takeoff",
        "S02_labor_hours",
        "S03_labor_rates",
        "S04_equipment",
        "S05_material",
        "S06_rollup",
        "S07_alternatives",
        "S16_find_acf"
      ],
      "register_missing": [
        "R13",
        "R28",
        "R29",
        "R32"
      ],
      "notes": {
        "H01_methods_permitted": "indoor methods",
        "H02_route_separation": "ok",
        "H03_depth_encasement_space": "ok",
        "H04_ampacity": "160 A x 2 vs 200",
        "H05_pulling_spans": "ok",
        "H06_fill_jam": "ok",
        "H07_structures": "ok",
        "H10_short_circuit": "250 16.6 kA vs 15.8 kA",
        "S01_takeoff": "SEISMIC: None vs 14.00",
        "S02_labor_hours": "recommended labor_mh 408.088 vs estimate of the design 443.1",
        "S03_labor_rates": "recommended labor_usd 41684.4 vs estimate of the design 45252.9",
        "S04_equipment": "recommended equipment_usd 2181.16 vs estimate of the design 2387.7",
        "S05_material": "recommended material_usd 70124.44 vs estimate of the design 72653.9",
        "S06_rollup": "recommended TPC 161223.65 vs estimate of the design 170140",
        "S07_alternatives": "EMT clause",
        "S08_recommendation": "ok",
        "S09_report": "ok",
        "S10_formulas_live": "{'formulas': True, 'propagates': True}"
      }
    },
    "C06": {
      "score": 0.134949,
      "P": 1,
      "p": 0.8214,
      "G": 0,
      "A": 0,
      "O_raw": 0.0,
      "O": 0.0,
      "cost_usd": null,
      "lower_bound_usd": 90663.01,
      "failed": [
        "H03_depth_encasement_space",
        "S02_labor_hours",
        "S07_alternatives",
        "S08_recommendation",
        "S16_find_acf"
      ],
      "register_missing": [
        "R01",
        "R02",
        "R03",
        "R04",
        "R10",
        "R13",
        "R32"
      ],
      "notes": {
        "H01_methods_permitted": "ok",
        "H02_route_separation": "ok",
        "H03_depth_encasement_space": "duct arrangement",
        "H04_ampacity": "321 A x 1 vs 40",
        "H05_pulling_spans": "ok",
        "H06_fill_jam": "ok",
        "H07_structures": "ok",
        "H08_redundancy": "ok",
        "H09_excavation": "ok",
        "H10_short_circuit": "250 16.6 kA vs 16.5 kA",
        "H11_tree_protection": "ok",
        "S01_takeoff": "ok",
        "S02_labor_hours": "OH STRING MH 163.3174 vs 96.75",
        "S03_labor_rates": "ok",
        "S04_equipment": "ok",
        "S05_material": "ok",
        "S06_rollup": "ok",
        "S07_alternatives": "OH admissible False",
        "S08_recommendation": "recommended CEDB is not the lowest-cost permitted type",
        "S09_report": "ok",
        "S10_formulas_live": "{'formulas': True, 'propagates': True}"
      }
    }
  },
  "valid": 1,
  "harbor_adapter_version": "corrino-b4-code-v1",
  "harbor_reward": 0.13578736922258616
}
```

verifier/test-stdout.txt (last 73 of 73 bytes):

```text
{"exec_status": "ok", "valid": 1, "combined_score": 0.13578736922258616}
```

## Timeline

```text
harness: model deepseek-v4.1-flash, effort max, cap 2.0
harness: phase solve: spent $0.000 of $2.00; tokens in 0 (cached 0), out 0; 1 s elapsed
harness: cost: spent $0.007 of $2.00; tokens in 172,028 (cached 138,112), out 2,270; 42 s elapsed
harness: cost: spent $0.012 of $2.00; tokens in 639,084 (cached 585,216), out 4,343; 78 s elapsed
harness: cost: spent $0.020 of $2.00; tokens in 1,312,398 (cached 1,235,456), out 8,235; 134 s elapsed
harness: cost: spent $0.041 of $2.00; tokens in 2,232,924 (cached 2,044,416), out 10,840; 186 s elapsed
harness: cost: spent $0.048 of $2.00; tokens in 3,324,074 (cached 3,121,408), out 14,159; 238 s elapsed
harness: cost: spent $0.069 of $2.00; tokens in 4,641,953 (cached 4,405,120), out 33,560; 442 s elapsed
harness: cost: spent $0.117 of $2.00; tokens in 6,567,499 (cached 6,270,592), out 90,140; 977 s elapsed
harness: cost: spent $0.148 of $2.00; tokens in 8,926,205 (cached 8,588,672), out 119,421; 1252 s elapsed
harness: cost: spent $0.177 of $2.00; tokens in 11,600,682 (cached 11,234,304), out 147,592; 1531 s elapsed
harness: cost: spent $0.196 of $2.00; tokens in 14,525,167 (cached 14,134,272), out 157,891; 1658 s elapsed
harness: cost: spent $0.216 of $2.00; tokens in 17,646,660 (cached 17,234,048), out 171,351; 1823 s elapsed
harness: cost: spent $0.238 of $2.00; tokens in 20,959,266 (cached 20,526,848), out 185,551; 1999 s elapsed
harness: cost: spent $0.254 of $2.00; tokens in 24,434,655 (cached 23,990,528), out 192,758; 2099 s elapsed
harness: step ends (done): The submission is complete and verified on disk. Final summary: ## Delivered `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip` (contains at the zip root): - **`conveyance_
harness: phase check: spent $0.256 of $2.00; tokens in 24,787,447 (cached 24,342,912), out 194,039; 2114 s elapsed
harness: cost: spent $0.275 of $2.00; tokens in 28,071,167 (cached 27,607,936), out 204,591; 2249 s elapsed
harness: cost: spent $0.296 of $2.00; tokens in 31,893,357 (cached 31,410,944), out 216,501; 2399 s elapsed
harness: cost: spent $0.323 of $2.00; tokens in 35,886,749 (cached 35,385,344), out 236,133; 2618 s elapsed
harness: cost: spent $0.344 of $2.00; tokens in 40,100,691 (cached 39,576,448), out 243,755; 2732 s elapsed
harness: step ends (done): All reviewer checks are done and the fixes are in the delivered zip. Final state: ## What changed in this review pass **PROBLEMs fixed (the blind checker now reports 0)** - Every formula cell now carries a **store
harness: phase audit: spent $0.347 of $2.00; tokens in 40,962,178 (cached 40,436,352), out 245,469; 2760 s elapsed
harness: cost: spent $0.353 of $2.00; tokens in 41,057,962 (cached 40,505,600), out 247,877; 2797 s elapsed
harness: cost: spent $0.364 of $2.00; tokens in 41,528,769 (cached 40,940,672), out 254,241; 2883 s elapsed
harness: cost: spent $0.377 of $2.00; tokens in 42,297,951 (cached 41,681,024), out 265,080; 3006 s elapsed
harness: cost: spent $0.382 of $2.00; tokens in 43,262,972 (cached 42,635,776), out 267,368; 3045 s elapsed
harness: cost: spent $0.392 of $2.00; tokens in 44,353,712 (cached 43,710,720), out 273,513; 3127 s elapsed
harness: cost: spent $0.415 of $2.00; tokens in 45,658,330 (cached 44,983,936), out 298,131; 3394 s elapsed
harness: cost: spent $0.428 of $2.00; tokens in 47,263,747 (cached 46,568,192), out 306,998; 3515 s elapsed
harness: cost: spent $0.439 of $2.00; tokens in 49,012,776 (cached 48,303,872), out 312,237; 3598 s elapsed
harness: cost: spent $0.456 of $2.00; tokens in 50,886,810 (cached 50,163,712), out 327,756; 3781 s elapsed
harness: step ends (done): ## Independent review — final summary **Deliverable location (updated in place):** `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip` — contains `conveyance_study.xlsx` (11
harness: phase fix: spent $0.459 of $2.00; tokens in 51,283,435 (cached 50,554,624), out 330,394; 3816 s elapsed
harness: cost: spent $0.471 of $2.00; tokens in 52,946,243 (cached 52,201,216), out 337,837; 3907 s elapsed
harness: cost: spent $0.485 of $2.00; tokens in 55,165,758 (cached 54,407,168), out 346,914; 4010 s elapsed
harness: step ends (done): All PROBLEMs are gone. `selfcheck.py` now reports **0 PROBLEM** (3 NOTE lines remain, judged below). ## What I fixed in this pass **1. Formulas with no stored result (3 PROBLEMs — Items 14, Alternatives 374, Labor
harness: done: spent $0.491 of $2.00; tokens in 56,315,212 (cached 55,551,616), out 350,326; 4057 s elapsed
```

## Last verifier report

(not logged)

## Notes at the end

Whole file: mv-conveyance-study.notes.md

```text
## Independent review 2026-12-16
- Recomputed CEDB/RMC takeoffs from Segments/Structures per RFP 3.7: match (DUCT-CE, EX-MACH, CONC-PL, BF-COMP, SPACER, GND-DB, TAPE, REBAR, PAVE-CUT).
- Labor/equipment/material rates, profit, bond, escalation verified against WD Mod 5, burden file, EP 1110-1-8 App B, PPI, surety letter, UFS Table 4-2.
- FIXED: C03 ampacity per set 461.3 -> 438.7 A (depth correction 0.951 at the 54 in cover gas crossing; the delivered had omitted it; C06 had it).
- FIXED: HDD segment spare_ducts blank -> 2/2/1/1/1 (UFC 3-550-01 3-11.2.2).
- FIXED: report bond rate 1.2085 -> 1.2063 (matches Markups); C05 TRAY-EN clause text MR-2 16 in.
- Rezipped output/submission.zip (xlsx + md at zip root).
## Second selfcheck pass
- Stored cached results for all 397 formulas (Items 14, Alternatives 374, LaborRates 9) by patching <v> into the sheet XML after openpyxl save; formula chain re-verified (0 mismatches over 34x11 cells).
- Register: the 6 bundled rows and the row the checker read as a formula were split into 25 single-value rows (register now 294 rows, renumbered R001-R294).
- selfcheck: 0 PROBLEM (only notes remain: 4 word-only rows for prohibitive clauses, and the generic "clauses that print none need rows" note).
```

## Deliverables

| path | bytes | at the end |
|---|---|---|
| filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip | 119721 | yes |

Harness listing before the report:

```text
/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip

--- sizes (missing = not on disk)
-rw-r--r-- 1 root root 119721 Dec 16 01:22 /filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip
--- scratch
-rw-r--r-- 1 root root  111457 Dec 16 01:01 /tmp/harness/_final.xlsx
-rw-r--r-- 1 root root    9205 Dec 16 00:15 /tmp/harness/bin/conform.py
-rw-r--r-- 1 root root    4166 Dec 16 00:15 /tmp/harness/bin/normative.py
-rw-r--r-- 1 root root   29780 Dec 16 00:15 /tmp/harness/bin/selfcheck.py
-rw-r--r-- 1 root root       0 Dec 16 00:15 /tmp/harness/bin/start
-rw-r--r-- 1 root root   10005 Dec 16 00:15 /tmp/harness/bin/task.md
-rw-r--r-- 1 root root    9454 Dec 16 00:16 /tmp/harness/c101_geom.txt
-rw-r--r-- 1 root root      90 Dec 16 01:23 /tmp/harness/deliverables.txt
-rw-r--r-- 1 root root    1248 Dec 16 01:23 /tmp/harness/notes.md
-rw-r--r-- 1 root root    3517 Dec 16 01:17 /tmp/harness/review_table.md
-rw-r--r-- 1 root root  102665 Dec 16 00:51 /tmp/harness/scratch_review/submission.zip
-rw-r--r-- 1 root root   97474 Dec 16 00:50 /tmp/harness/scratch_review/unz/conveyance_study.xlsx
-rw-r--r-- 1 root root   28815 Dec 16 00:50 /tmp/harness/scratch_review/unz/conveyance_study_report.md
-rw-r--r-- 1 root root   15479 Dec 16 00:16 /tmp/harness/sources/RFP.txt
-rw-r--r-- 1 root root   15479 Dec 16 00:16 /tmp/harness/sources/txt/00_admin__RFP_FA4610-26-R-0031_Sec01_11_00_Conveyance_Study_Amd0002.txt
-rw-r--r-- 1 root r
[... 4580 bytes clipped ...]
t    1382 Dec 16 00:55 /tmp/harness/work/finalize.py
-rw-r--r-- 1 root root    6133 Dec 16 00:46 /tmp/harness/work/find.py
-rw-r--r-- 1 root root    8521 Dec 16 00:56 /tmp/harness/work/fix_reg.py
-rw-r--r-- 1 root root     730 Dec 16 00:29 /tmp/harness/work/geom.py
-rw-r--r-- 1 root root    6232 Dec 16 00:58 /tmp/harness/work/model.py
-rw-r--r-- 1 root root    1412 Dec 16 00:32 /tmp/harness/work/prices.py
-rw-r--r-- 1 root root    2502 Dec 16 00:35 /tmp/harness/work/pulls.py
-rw-r--r-- 1 root root    4648 Dec 16 00:32 /tmp/harness/work/rates.py
-rw-r--r-- 1 root root   27966 Dec 16 00:50 /tmp/harness/work/reg.py
-rw-r--r-- 1 root root   83220 Dec 16 01:00 /tmp/harness/work/reg2.py
-rw-r--r-- 1 root root   14856 Dec 16 01:01 /tmp/harness/work/report.py
-rw-r--r-- 1 root root    6261 Dec 16 00:57 /tmp/harness/work/review_check.py
-rw-r--r-- 1 root root    6428 Dec 16 00:58 /tmp/harness/work/review_geom.py
-rw-r--r-- 1 root root    2612 Dec 16 00:59 /tmp/harness/work/review_margins.py
-rw-r--r-- 1 root root  118300 Dec 16 01:01 /tmp/harness/work/submission.zip
-rw-r--r-- 1 root root    3206 Dec 16 00:46 /tmp/harness/work/verify_recompute.py
-rw-r--r-- 1 root root    8492 Dec 16 00:57 /tmp/harness/work/write_xlsx.py
-rw-r--r-- 1 root root    4486 Dec 16 00:45 /tmp/harness/work/write_xlsx2.py
-rw-r--r-- 1 root root  111457 Dec 16 01:01 /tmp/harness/work/zipstage/conveyance_study.xlsx
-rw-r--r-- 1 root root   32780 Dec 16 01:01 /tmp/harness/work/zipstage/conveyance_study_report.md
```

## Final message head

```text
All PROBLEMs are gone. `selfcheck.py` now reports **0 PROBLEM** (3 NOTE lines remain, judged below).

## What I fixed in this pass

**1. Formulas with no stored result (3 PROBLEMs — Items 14, Alternatives 374, LaborRates 9)**
Every formula is now written with its computed result in the same cell (`<f>…</f><v>…</v>`), so a reader that does not recalculate sees the number while the formula stays live and still recalculates if an input (e.g. a Markups value) is changed. I evaluated all 397 formulas with an Excel-style ROUND (half-up) from the sheets' own inputs and patched the cached values into the sheet XML after the openpyxl save. Re-checked: **34 alternatives × 11 computed columns reproduce the cached values with 0 mismatches**, and Items totals / $/lf and LaborRates loaded rates come out exactly as the report states (C01 341,604.72 → 389.09 $/lf … C07 206,531.05 → 308.05 $/lf; 109.18 / 86.43 / 70.83 / 101.98 / 105.50 / 81.26 / 82.57 / 84.41 / 108.65 $/h).

**2. Register row read as “a formula or a blank without the number applied” (PROBLEM)**
The spare-duct row I added (`CEDB 3-duct banks: 1 spare = 1/3; …`) was read as an unapplied formula because the number after “=” was itself a fraction. It is now four plain single-value rows: “CEDB 3-duct bank 1 spare of 3 ducts gives 33.3 pct empty”, “CEDB 2-duct bank 1 spare of 2 ducts gives 50 pct empty”, “HDD bore 4 ducts 2 spares gives 50 pct empty”, “HDD bore 2 ducts 1 spare gives 50 pct empty”.

**3. The 6 “more than one value” register rows (NOTE)**
All six were rows I added in the previous pass. They are split into 25 single-value rows (depth factor C03 / C06; the four spare-duct cases; water, gas, storm, sewer and parallel clearances; the two DB triplexed heights; six TD-15AL-133 clause 3 sizes; six TD-15AL-133 clause 4.10 size/duration values). Register is now **294 rows, renumbered R001–R294**; nothing else in the workbook changed (all other 10 sheets byte-for-byte identical in content).

**4. NOTEs judged as no problem**
- *“4 register rows give words and no number (4.2, 4.1, Article 328/344/358/392, 1.6)”* — these are the clauses that print no number at all (prohibitions and the report-contents clause); the checker itself says “right where the clause prints none”. The task asks the register to state each requirement “in the clause's own terms”, which is what they do.
- *“290 of 294 register rows hold a number; binding clauses that print none need rows too”* — the four word-only rows above are those clauses; the task also states “There is no minimum or maximum number of register or findings rows”.
- *“the task names these files and none exists: conveyance_study_TEMPLATE.xlsx, task.md”* — those are the template and task file in the workspace, not deliverables; the deliverable is only `output/submission.zip`.

## Earlier fixes retained
C03 ampacity per set **438.7 A** (depth factor 0.951 at the 54 in cover gas crossing; w
[... 1183 bytes clipped]
```

## Sources

- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-001532/attempt1/jobs/dev/mv-conveyance-study__mXuHqGk/agent/my-ple-harness.txt
- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-001532/attempt1/jobs/dev/mv-conveyance-study__mXuHqGk/agent/trajectory.json
- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-001532/attempt1/jobs/dev/mv-conveyance-study__mXuHqGk/verifier/metrics.json
- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-001532/attempt1/jobs/dev/mv-conveyance-study__mXuHqGk/verifier/test-stdout.txt
- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-001532/attempt1/jobs/dev/mv-conveyance-study__mXuHqGk/deliverables/final_message.md
- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-001532/attempt1/jobs/dev/mv-conveyance-study__mXuHqGk/deliverables/capture.json
- /var/lib/openbot/OpenBot/Agents/agent-e6ae4c15-01f1-40e1-8ff4-106296a47920/ple/runs/pleh-20261216-001532/attempt1/jobs/dev/mv-conveyance-study__mXuHqGk/result.json
