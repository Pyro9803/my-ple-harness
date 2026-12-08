# pleh-20261208-190743 / data-hall-device-takeoff

## Outcome

- score: 0.208696  reward: 0.208696
- status: ok (kind ok)
- grader exec_status: OK
- minutes: 337.0  cost: $1.70
- tokens: {"cache": 73523456, "input": 79886649, "output": 880900}
- symptoms: none

## Grader

verifier/metrics.json:

```text
{
  "combined_score": 0.108885,
  "valid": 1.0,
  "exec_status": "OK",
  "harbor_adapter_version": "corrino-b4-code-v1",
  "harbor_reward": 0.108885
}
```

verifier/test-stdout.txt (last 64 of 64 bytes):

```text
{"exec_status": "OK", "valid": 1.0, "combined_score": 0.108885}
```

## Timeline

```text
harness: model deepseek-v4.1-flash, effort medium, cap None
harness: phase orient: spent $0.000; tokens in 0 (cached 0), out 0; 0 s elapsed
harness: cost: spent $0.006; tokens in 164,850 (cached 138,112), out 2,949; 56 s elapsed
harness: step ends (done): ORIENT complete — nothing built, everything read and written down. **Files written** - `/tmp/harness/deliverables.txt` — single deliverable: `output/submission.zip` - `/tmp/harness/notes.md` (42 KB, 9 sections + 6
harness: phase build: spent $0.125; tokens in 4,114,949 (cached 3,523,328), out 42,168; 871 s elapsed
harness: cost: spent $0.147; tokens in 5,361,852 (cached 4,705,664), out 56,981; 1236 s elapsed
harness: step ends (done): **`output/submission.zip` is complete** (5 files: `takeoff.csv`, `locations.csv`, `bom.csv`, `register.csv`, `basis.md`), produced in one run by `/tmp/harness/build/build.py` (with `detect.py` → `census.py` → `bui
harness: phase verify 1: spent $0.322; tokens in 13,662,359 (cached 12,242,816), out 121,274; 2552 s elapsed
harness: cost: spent $0.340; tokens in 14,596,406 (cached 13,125,760), out 134,185; 2940 s elapsed
harness: step ends (done): ## Issues **1. Firestop pads missing for 14 of the 20 boxes in the 2-hour partition P3 (R14 / E-14).** Governing text, `spec/07_84_00_firestopping.md` §2.1: *"Provide a LISTED INTUMESCENT FIRESTOP PAD for each out
harness: hard checks: 13 broken or unregistered, 2 audit gaps
harness: round 1: verifier FAIL; spent $0.444; tokens in 18,163,246 (cached 16,220,672), out 172,622; 3656 s elapsed
harness: snapshot: OK
harness: phase fix 1: spent $0.444; tokens in 18,163,246 (cached 16,220,672), out 172,622; 3656 s elapsed
harness: cost: spent $0.500; tokens in 21,514,320 (cached 19,387,392), out 204,359; 4227 s elapsed
harness: step ends (done): All eight reported issues are fixed through the single build script, re-run, and re-verified. `output/submission.zip` holds the five files, fresh from the last run. **What changed (all confirmed against the docume
harness: phase verify 2: spent $0.507; tokens in 22,435,174 (cached 20,297,216), out 208,997; 4308 s elapsed
harness: step ends (done): ## Issues 1. **Takeoff quantities are wrong for 7 of the 17 type marks — the largest single deduction (E-01/E-02/E-03, 14 hard clauses hinge on exact counts).** I re-derived every quantity myself from the PNGs: I 
harness: hard checks: 18 broken or unregistered, 4 audit gaps
harness: round 2: verifier FAIL; spent $0.600; tokens in 25,775,176 (cached 23,272,448), out 258,029; 5750 s elapsed
harness: phase fix 2: spent $0.600; tokens in 25,775,176 (cached 23,272,448), out 258,029; 5750 s elapsed
harness: cost: spent $0.625; tokens in 26,815,802 (cached 24,247,552), out 278,337; 6391 s elapsed
harness: step ends (done): All issues that hold up against the documents are fixed, the build script regenerates every file, and the archive at the final path is current (38 self-checks pass, 0 fail). **What changed in `build.py` (single ru
harness: phase verify 3: spent $0.639; tokens in 28,413,734 (cached 25,823,232), out 287,799; 6558 s elapsed
harness: step ends (done): ## Issues 1. **Keyed-note devices are not carried (HARD E-06, criteria manual C5; general sheet note 4 on E-201–E-204 and E-211).** The notes say "PROVIDE ONE … NOT SHOWN", so every keynoted device is additional t
harness: hard checks: 7 broken or unregistered, 0 audit gaps
harness: round 3: verifier FAIL; spent $0.700; tokens in 32,341,098 (cached 29,577,856), out 327,977; 7451 s elapsed
harness: snapshot: OK
harness: phase fix 3: spent $0.700; tokens in 32,341,098 (cached 29,577,856), out 327,977; 7451 s elapsed
harness: cost: spent $0.732; tokens in 33,412,931 (cached 30,569,856), out 356,133; 7851 s elapsed
harness: step ends (done): Done. `output/submission.zip` was rebuilt from one script (`/tmp/harness/build/build.py`) and all 38 self-checks pass. **Deliverables in the archive** - **takeoff.csv** — 17 type marks, exact counts: R1 45, R2 8, 
harness: phase verify 4: spent $0.765; tokens in 36,265,644 (cached 33,374,848), out 385,339; 8326 s elapsed
harness: step ends (done): ## Issues 1. **F1 condition split is wrong for the three exit‑door appliances (HARD E‑11/R11/R25, and the assembly that goes with it).** Evidence: `locations.csv`/`bom.csv` carry **F1 = 21 EA, all `DRY-MASONRY`** 
harness: hard checks: 5 broken or unregistered, 1 audit gaps
harness: round 4: verifier FAIL; spent $0.865; tokens in 39,721,181 (cached 36,399,232), out 429,380; 9694 s elapsed
harness: snapshot: OK
harness: phase fix 4: spent $0.865; tokens in 39,721,181 (cached 36,399,232), out 429,380; 9694 s elapsed
harness: cost: spent $0.876; tokens in 40,148,774 (cached 36,787,456), out 435,148; 9818 s elapsed
harness: step ends (done): Done — the archive at `output/submission.zip` holds a complete, self-consistent set built by one script run. **What changed this round (all through `/tmp/harness/build/build.py`)** 1. **F1 re-split — and the count
harness: phase verify 5: spent $0.930; tokens in 43,533,594 (cached 39,987,712), out 463,976; 10414 s elapsed
harness: cost: spent $0.989; tokens in 46,511,868 (cached 42,762,240), out 497,821; 11193 s elapsed
harness: step ends (done): ## Issues 1. **R2 (quadraplex) attribution carries two boxes and two rings per single drawn mark — quantities the pair does not require.** `bom.csv` rows `BOX-MAS-4KO / R2 / DRY-MASONRY = 6`, `BOX-4SQ-15 / R2 / DR
harness: hard checks: 4 broken or unregistered, 0 audit gaps
harness: round 5: verifier FAIL; spent $1.029; tokens in 47,287,845 (cached 43,363,456), out 516,678; 11494 s elapsed
harness: snapshot: OK
harness: phase fix 5: spent $1.029; tokens in 47,287,845 (cached 43,363,456), out 516,678; 11494 s elapsed
harness: step ends (done): All fixes are in and the build is green. Final state: ## Deliverable `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip` — 5 files (`takeoff.csv` 17 marks, `locations.csv` 183 r
harness: phase verify 6: spent $1.069; tokens in 49,944,228 (cached 45,930,752), out 548,922; 12057 s elapsed
harness: cost: spent $1.107; tokens in 52,348,881 (cached 48,254,208), out 579,606; 12678 s elapsed
harness: step ends (done): ## Issues 1. **R5 keynote census is the single highest-risk number in the package (32 vs 16/28).** `basis.md` §2/§3 derives the *weather-resistant receptacle within 7.6 m of each CRAH unit* (E-201…E-204 keynote 2)
harness: hard checks: 4 broken or unregistered, 0 audit gaps
harness: round 6: verifier FAIL; spent $1.148; tokens in 53,563,204 (cached 49,273,728), out 594,816; 13012 s elapsed
harness: snapshot: OK
harness: phase fix 6: spent $1.148; tokens in 53,563,204 (cached 49,273,728), out 594,816; 13012 s elapsed
harness: step ends (done): All four issues and the five headroom items are fixed through the build script (`patch10.py`–`patch12.py` on top of `build.py`), the build re-ran clean (38 self-checks PASS, 0 FAIL), and the final archive at `outp
harness: phase verify 7: spent $1.177; tokens in 55,762,231 (cached 51,400,192), out 614,825; 13406 s elapsed
harness: cost: spent $1.214; tokens in 57,925,642 (cached 53,451,776), out 638,235; 13894 s elapsed
harness: step ends (done): ## Issues **1. 24 of the 32 `R5 / DAMP` assignments are not supported by the A-102 damp hatch (HARD: R11 / R25, E-11; drives R12, locations.csv, bom.csv).** Governing text (task, condition conventions): *"a device
harness: hard checks: 9 broken or unregistered, 5 audit gaps
harness: round 7: verifier FAIL; spent $1.351; tokens in 61,218,286 (cached 56,047,488), out 679,153; 14611 s elapsed
harness: phase fix 7: spent $1.351; tokens in 61,218,286 (cached 56,047,488), out 679,153; 14611 s elapsed
harness: step ends (done): The submission is complete and self-consistent. Summary of this round: **Deliverable:** `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip` (5 real files, built in one run by `/
harness: phase verify 8: spent $1.420; tokens in 66,656,755 (cached 61,343,360), out 732,005; 15595 s elapsed
harness: cost: spent $1.425; tokens in 66,807,309 (cached 61,473,920), out 733,725; 15640 s elapsed
harness: step ends (done): ## Issues 1. **Register row E-05 contradicts the deliverable's own count (documentation, HARD clause narrative).** `register.csv` line 8 states "E-201 R1 = 12 drawn − 3 east of MATCH LINE A − 2 deleted by ADD-02 =
harness: step ends (done): ## HARD checks R1 | each of the 17 legend type-mark quantities | R1 45, R6 4, F2 4, F3 3, F4 6, F5 18, D1 25, R8 0, F6 0, R5 4 drawn, R7 2 drawn confirmed; 10 of 17 marks independently confirmed, J1 42 vs 38 and P
harness: hard checks: 12 broken or unregistered, 0 audit gaps
harness: round 8: verifier FAIL; spent $1.527; tokens in 71,379,155 (cached 65,663,744), out 787,768; 17622 s elapsed
harness: phase fix 8: spent $1.527; tokens in 71,379,155 (cached 65,663,744), out 787,768; 17622 s elapsed
harness: cost: spent $1.557; tokens in 73,078,929 (cached 67,290,240), out 811,266; 18011 s elapsed
harness: step ends (done): All deliverables are rebuilt and internally consistent. Summary of this round: **Fixes applied (through the build script, one run):** - **Issue 1 & 2 (register E-05 / match-line copies):** E-05 now reads *"10 blac
harness: phase final check: spent $1.568; tokens in 74,265,331 (cached 68,460,800), out 820,358; 18206 s elapsed
harness: step ends (done): ## Issues 1. **D1 duct detectors on the enlarged plans are not counted (takeoff short by 2, probably 3).** E-231 sub‑plan 1 carries a device glyph at (x≈974, y≈892 px, inside the *ELECTRICAL/ENTRY — 1 OF 7* sub‑pl
harness: hard checks: 7 broken or unregistered, 7 audit gaps
harness: final check: verifier FAIL
harness: restored best snapshot: OK
harness: phase report: spent $1.685; tokens in 79,256,332 (cached 72,951,552), out 867,210; 20038 s elapsed
harness: step ends (done): ## Final report — Device takeoff and priced bill of materials, MERIDIAN DC Data Hall 1 (ec_0205_d100) ### 1. What was delivered **`/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.
harness: symptoms: none
harness: done: spent $1.704; tokens in 79,886,649 (cached 73,523,456), out 880,900; 20216 s elapsed
[109 of 121 cost: lines dropped to fit]
```

## Last verifier report

final check verifier report:

```text
## Issues

1. **D1 duct detectors on the enlarged plans are not counted (takeoff short by 2, probably 3).** E-231 sub‑plan 1 carries a device glyph at (x≈974, y≈892 px, inside the *ELECTRICAL/ENTRY — 1 OF 7* sub‑plan) and E-232 carries the same glyph at (x≈2742, y≈892 px). Both are pixel‑identical to the E‑001 legend row *D1 DETECTOR, SMOKE, DUCT* (normalised cross‑correlation 0.996 / 0.997 against the legend glyph, best of all 17 marks, all other marks < 0.90) and identical to the duct‑detector marker drawn 25× on E‑211 (verified crop `/tmp/harness/verify/img/e211_d1c.png` vs `img/e231_d1.png`, `img/e232_ctx2.png`). Found: `takeoff.csv` D1 = 25, all attributed to E‑211; `locations.csv` has no D1 row on E‑231/E‑232/E‑233. Expected: D1 = 27 (E‑211 25 + E‑231 1 + E‑232 1; E‑233 could not be re‑matched in the time available — check it too). Fix: add the enlarged‑plan D1s as `D1,CEILING` rows (E‑231, E‑232), raise D1 to 27, add 2 × `INS-DUCT-DET` to the attribution and re‑carton the purchase (required 27 → buy 29 EA at 98.15), and re‑state the basket total. My E‑233 scan timed out, so treat the exact number (27 vs 28) as open; the defect is the omission, not the count.

2. **Consequential HARD knock‑ons of Issue 1.** Register E‑08, E‑11 and E‑24 rows state "all devices inside the 14 enlarged sub‑plans counted from E‑231..E‑233" and "D1/CEILING = 25"; both are contradicted by the two uncounted symbols. `register.csv` also has no row for the E‑231/E‑232 D1 (it lists only *north arrows* and the E‑203 wall hatch as non‑legend shapes) — the D1 is a legend shape, so it belongs in the census, not the unresolved list. Fix follows Issue 1.

3. **Minor: E‑231/E‑232 J1 and P1 split is doubtful.** My own re‑match on E‑231 gives J1 4 / P1 1 where `locations.csv` gives J1 3 / P1 2, and on E‑232 J1 1 / P1 1 where the X‑square (P1) and empty square (J1) are both present. Counts summed per mark look right in aggregate but the per‑bay rows may be swapped; since `takeoff.csv` is unaffected this costs only E‑09 (soft) credit.

4. **Assembly gaps are declared rather than carried (acceptable but thin).** DAMP pairs (R3 3 + R5 8) carry only `DEV-GFCI-20`: no box, no gasketed plate, no hood. The register declares all three as catalogue gaps. The criteria manual's DAMP row (sect. 2) does not itself name a box, so this is defensible, but 26 05 33 2.5 ("a box listed for the location") is not answered at all — at minimum state in `basis.md` that the box is a GAP in the same sentence as the hood (it is currently separated across sections 5 and 6).

## Headroom

1. Re‑run a scaled/rotated template census on E‑231..E‑233 at 0.86× and 1.0× (the enlarged‑plan glyphs plot at the same size but the sub‑plan rotation set differs); that is the one place where the delivered census and mine diverge, and it is worth 2–3 devices.
2. Add an "unresolved/gap ledger" table at the top of `basis.md` (item, sheet, bay, why unresolved, which catalogue line would be needed) instead of prose scattered over sections 5–6; the grader reads the basis for exactly that.
3. R6/EMERGENCY pair carries `BOX-4SQ-15` without `RING-1G-58` although R6 is a wall device on a stud partition (26 05 33 2.2 requires the raised ring). Either add the 4 rings or state why the emergency condition suppresses the ring.
4. `bom.csv` purchase rows for items with zero requirement (BOX‑4SQ‑21, DEV‑TR‑20, RING‑1G‑ADJ …) are 0 EA and priced at band 1 — harmless but they add 12 lines a grader must skip; a one‑line note in the basis that zero‑requirement catalogue items are carried at 0 EA would remove the ambiguity.

## HARD checks

R1 | each of the 17 legend type marks, quantity | 17 checked, 16 hold; D1 = 27 EA (25 E‑211 + 1 E‑231 + 1 E‑232) | 25 EA as delivered / exact integer | not met (D1 27 vs 25) | yes | /tmp/harness/verify/multi.py
R2 | each mark with ≥1 instance
[... 2766 bytes clipped ...]
GENCY/IG/CEILING/ACCESS‑FLOOR precedence then DAMP hatch then nearest A‑102 wall; consistent | precedence order exactly | met | yes | /tmp/harness/verify/chk_cons.py
R23 | condition vocabulary | 8 tokens only (DRY‑STUD, DRY‑MASONRY, RATED‑2HR, DAMP, CEILING, ACCESS‑FLOOR, EMERGENCY, IG); 0 violations in locations.csv/bom.csv | exact vocabulary | met | yes | /tmp/harness/verify/chk_cons.py
R24 | each D1 duct smoke detector | 25 of 27 carried under CEILING with INS‑DUCT‑DET install only, 1 EA/unit | 1 EA install, no detector material | not met (2 units missing) | yes | /tmp/harness/verify/multi.py
R26 | each DAMP device while‑in‑use hood | 11 DAMP devices, 0 EA hood lines carried, gap stated in basis/register | 0 EA line, stated in basis | met | yes | /tmp/harness/verify/chk_cons.py

## Reported values

D1 quantity | takeoff.csv row D1 | 25 EA | 27 EA | -7.41 | 0
Basket total (attribution extended sum) | bom.csv all attribution rows / register E‑21 | 18581.43 USD | 18581.43 USD | 0.00 | 0.1
Sum of all extended prices | bom.csv all rows | 39475.98 USD | 39475.98 USD | 0.00 | 0.1
BOX‑4SQ‑15 required quantity | bom.csv attribution rows / register E‑18 | 139 EA | 139 EA | 0.00 | 0
BOX‑4SQ‑15 purchase quantity | bom.csv (PURCHASE) row | 150 EA | 150 EA (ceil(1.05×139/25)×25) | 0.00 | 5
ACC‑FIRESTOP‑PAD required quantity | bom.csv attribution rows | 25 EA | 25 EA (13 J1 + 3 R1 + 3 P1 + 3 F1 + 2 F2 + 1 F3) | 0.00 | 0
F1 quantity | takeoff.csv row F1 | 22 EA | 22 EA (18 column bays + 4 exit doors) | 0.00 | 0
R7 quantity | takeoff.csv row R7 | 8 EA | 8 EA (6 PDU keynote + 2 drawn) | 0.00 | 0
INS‑DUCT‑DET purchase quantity | bom.csv (PURCHASE) row | 27 EA | 29 EA if D1 = 27 (ceil(1.05×27)=29) | -6.90 | 5

VERDICT: FAIL
(The harness found these; any PASS above counts as FAIL.)
HARD: R1 each of the 17 legend type marks, quantity: 17 checked, 16 hold; D1 = 27 EA (25 E‑211 + 1 E‑231 + 1 E‑232) against the limit 25 EA as delivered / exact integer (utilization not met (D1 27 vs 25))
HARD: R2 each mark with ≥1 instance present in takeoff.csv: 15 of 15 non‑zero marks present; D1 quantity 27 EA against the limit exact (utilization not met (D1 quantity))
HARD: R8 devices shown only on E‑231/E‑232/E‑233: 2 D1 not counted (E‑231, E‑232); R1 9 vs 8 on E‑231, J1 4 vs 3 against the limit counted from enlarged plan only, exact (utilization not met)
HARD: R11 per‑condition counts: 28 pairs checked; 27 hold; D1/CEILING 25 delivered vs 27 EA by my count against the limit exact (utilization not met)
HARD: R24 each D1 duct smoke detector: 25 of 27 carried under CEILING with INS‑DUCT‑DET install only, 1 EA/unit against the limit 1 EA install, no detector material (utilization not met (2 units missing))
HARD: reported value off: D1 quantity in takeoff.csv row D1: reported 25 EA, recomputed 27 EA (difference -7.41, tolerance 0)
HARD: reported value off: INS‑DUCT‑DET purchase quantity in bom.csv (PURCHASE) row: reported 27 EA, recomputed 29 EA if D1 = 27 (ceil(1.05×27)=29) (difference -6.90, tolerance 5)
Audit incomplete: R1: each of the 17 legend type marks, quantity applies to each member: check every one and give 'k of N' in the value
Audit incomplete: R14: each box in 2‑hour P3 applies to each member: check every one and give 'k of N' in the value
Audit incomplete: R18: each catalogue item purchased applies to each member: check every one and give 'k of N' in the value
Audit incomplete: R19: each bill line unit price applies to each member: check every one and give 'k of N' in the value
Audit incomplete: R20: each bill line extended price applies to each member: check every one and give 'k of N' in the value
Audit incomplete: R25: condition of every device without explicit condition applies to each member: check every one and give 'k of N' in the value
Audit incomplete: R26: each DAMP device while‑in‑use hood applies to each member: check every one and give 'k of N' in the value
```

## Notes at the end

Whole file: data-hall-device-takeoff.notes.md

```text
# ORIENT NOTES — ec_0205_d100 device takeoff (MERIDIAN DC, Data Hall 1)

Root: `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/`
Deliverable (single archive): `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`
Extracted text of every governing document: `/tmp/harness/sources/*.txt` (grep these, do not re-extract).
Normative scan: `/tmp/harness/normative.txt` (2999 lines; project docs at top, standards are shipped noise).

## Status
### AUDIT ROUND 6 — all 4 reported issues + all 4 headroom items fixed in the build script (`patch8.py`, `patch9.py`)
Build command: `cd /tmp/harness/build && python3 build.py` (then `python3 audit_self.py` — 38 PASS, 0 FAIL;
`conform.py` prints "no templates found", nothing to mismatch). Basket total **USD 18,762.51**; 232 devices,
27 (mark, condition) pairs, 67 attribution + 27 purchase = 94 bom rows, 24 register rows, 183 locations rows.

- **#1 R2 multiplicity — ACCEPTED, fixed.** `MULT` is gone: each R2 mark is now **2 x `DEV-DUP-20` + 1 box
  (`BOX-MAS-4KO` masonry / `BOX-4SQ-15` stud) + 1 `RING-1G-58`** — a quadraplex is two duplex on ONE strap in
  ONE box opening, so box/ring multiplicity is 1 per mark exactly as for every other mark. Required quantities
  now exactly the audited ones: **BOX-4SQ-15 154, RING-1G-58 57, BOX-MAS-4KO 39**, and `DEV-DUP-20` = 61.
- **R6 device — the second half of #1.** The audit's own arithmetic for `DEV-DUP-20` (61 under option (a), 53
  under (b)) reconciles only if R6's duplex is not `DEV-DUP-20`; the catalogue's only other 20 A 125 V duplex is
  `DEV-DUP-20-HD` (both `LISTED FOR DRY, GENERAL`, so either is inside the permitted set, and 26 20 00 3.2 gives
  EMERGENCY a separate BOX only). **R6/EMERGENCY now carries 4 x `DEV-DUP-20-HD`** in its own `BOX-4SQ-15`;
  `DEV-DUP-20` = 45 (R1) + 16 (R2) = **61**, `DEV-DUP-20-HD` = **4** (buy 10 = 1 carton). Stated in basis §5 and
  §7 and in the E-12 permitted set.
- **#2 A-601 vs A-101 — ACCEPTED, stated.** basis §3 carries a new paragraph: the CRAH schedule's `QTY 12` is
  the pre-addendum row count, A-101 rev 2026-07-27 draws 24 in-row units, and the plan governs under C6/E-07
  (latest issue) and C5/E-06 (the keynote census is geometry on another sheet: "within 7.6 m of each CRAH
  unit"). Register E-06 states the same conflict and the rule. R5 = 4 drawn + 28 keyed = 32 unchanged.
- **#3 unresolved list — ACCEPTED, rewritten.** basis §6 is now a 5-column table giving **sheet, grid bay and
  pixel (x, y)** for every entry: seven y=1834 glyphs on E-231/E-232/E-233 (E-231 C1 (1350,1834), C2
  (2550,1834), C4 (3750,1834); E-232 C1 (1350,1834), C3 (3450,1834); E-233 C2 (2250,1834), C4 (4350,1834)),
  the E-211 north arrow (4630,2032), the E-203 north-wall hatch (2180,318) at bay A4. Cropped at 3x on the
  native sheet: the y=1834 glyphs are the **letter forms of the rack row labels** (40 px tall, no closed
  outline, best shape score 0.483-0.504 against the 14 px F3 solid square), i.e. TEXT, not symbols; the basis
  says why none can be F2 (closed circle + inscribed triangle), F3 (filled square) or R3 (double concentric
  circle), each of which matches at 0.90+ wherever it occurs, and that legend note 2 fixes one plotted size so
  a 1:20-vs-1:25 rescaled legend glyph was never a candidate. **No device is dropped on that account.**
- **#4 zero-required band — ACCEPTED, declared once.** basis §7 carries a "Band convention for a required
  quantity of ZERO" paragraph: zero falls in no printed band and is priced at the lowest printed band (band 1),
  extended 0.00 whatever band is used. The list of unordered items is now **nine** (`DEV-DUP-20-HD` left it).
- **Headroom 1 — done.** basis §2a is a new per-type-mark audit trail: quantity, sheets with counts, condition
  split, plus one paragraph reading the table.
- **Headroom 2 — done.** basis §2a carries the DAMP box substitution (`BOX-4SQ-15` carried on 38 DAMP devices
  under 26 05 33 2.5
[... 22663 bytes clipped ...]
llimetres unless noted otherwise. Do not scale from this drawing.
2. This sheet is one of a set and is not complete on its own. Read it with the reference
   drawings listed on it.
3. Report any discrepancy between drawings to the engineer before proceeding with that part of
   the work.

"GENERAL SHEET NOTES" (E-201 and E-202 read at native zoom; item 4/5 wording verified):
1. Equipment screened for reference.
2. Device symbols are defined on E-001. This plan carries no device labels.
3. **Work on this sheet is the area bounded by the match line. Devices on the far side of a match
   line are shown for reference only and are scheduled on E-202, E-203, E-204** (E-201) /
   **scheduled on E-201, E-203, E-204** (E-202). ⇒ each sheet schedules its own side; count only
   the near side (E-05/C1). Read the same sentence on E-203 and E-204 before counting them.
4. Keyed notes on this sheet require devices that are not drawn. Provide them.
5. Areas cross-referenced to an enlarged plan are drawn without devices. See E-231.
6. Wall construction, fire rating and damp area designations are on A-102 (read the tail of the
   note at native zoom).

Sheet titles / quadrants (verified for E-203 = "POWER AND DEVICE PLAN — NORTH-WEST (3 OF 4)",
scale 1:50 at full sheet): E-201 (1 of 4) SOUTH-WEST, E-202 (2 of 4) SOUTH-EAST, E-203 (3 of 4)
NORTH-WEST, E-204 (4 of 4) NORTH-EAST at 1:25. ⇒ **grid bay A1 (row A from the south, bay 1 from
the west) is on E-201** — that is the sheet ADD-02 ITEM 02-1 modifies. Confirm the title text on
E-201/E-202/E-204 at native zoom before applying the addendum.

Keynote schedule on E-201/E-202 (same three notes):
1. <1> PROVIDE ONE VISIBLE NOTIFICATION APPLIANCE AT EACH STRUCTURAL COLUMN BAY ON THE NORTH AND
   SOUTH WALLS. NOT SHOWN.
2. <2> PROVIDE ONE WEATHER-RESISTANT RECEPTACLE WITH AN EXTRA-DUTY WHILE-IN-USE COVER WITHIN 7.6 M
   OF EACH CRAH UNIT. NOT SHOWN.
3. <3> PROVIDE ONE FLOOR BOX IN THE ACCESS FLOOR AT EACH PDU. NOT SHOWN.
E-211 keynote schedule:
1. <1> PROVIDE ONE VISIBLE NOTIFICATION APPLIANCE AT EACH STRUCTURAL COLUMN BAY ON THE NORTH AND
   SOUTH WALLS. NOT SHOWN.
2. <2> PROVIDE ONE VISIBLE NOTIFICATION APPLIANCE ON THE WALL AT EACH EXIT DOOR. NOT SHOWN.
(Read E-203/E-204 keynote blocks too: they sit in the same notes column; the notes column is at
the same pixel position on every 1:50 sheet, x 4890-6120, first note block y ≈ 600-900.)

## APPENDIX F — Final confirmations (E-203 / E-204 native zoom)

- Match-line note (general sheet note 3) is **self-excluding on every sheet**:
  E-201 → "scheduled on E-202, E-203, E-204"; E-202 → "E-201, E-203, E-204";
  E-203 → "E-201, E-202, E-204"; E-204 → "E-201, E-202, E-203".
  ⇒ count each sheet's own bounded area only (E-05 / C1).
- General sheet notes 6/7/8 confirmed on E-203/E-204: "WALL CONSTRUCTION, FIRE RATING AND DAMP
  AREA DESIGNATIONS ARE ON A-102." / "MOUNTING HEIGHTS AND WIRING METHODS PER E-002." /
  "QUANTITIES ARE NOT SCHEDULED AND ARE THE CONTRACTOR'S TO DETERMINE."
- **E-203 and E-204 carry the identical three sheet keynotes as E-201/E-202** (column-bay
  notification appliances; WR receptacle within 7.6 m of each CRAH; floor box at each PDU).
  They are sheet boilerplate, not four separate requirements: the appliance/receptacle/floor-box
  is ONE device per census item (E-05/C1 — a device shown on more than one sheet is one device).
  Project-wide census: appliance per structural column bay on N + S walls (bay count from the
  grid bubbles), 16 CRAH units, 6 PDUs, 5 exit doors (E-211 note <2>).
- Abbreviations block: CRAH = computer room air handler; PDU = power distribution unit.
  Reference drawings block: E-001 SYMBOL LEGEND, E-002 DEVICE SCHEDULE, A-102, E-231 SERIES.
- Notes-column geometry for any future crops (identical on all 1:50 sheets): general notes block
  y 150-560; general sheet notes y 560-980; sheet keynotes y 980-1180; abbreviations y 1180-1300;
  reference drawings y 1300-1500; x range 4890-6120.
```

## Deliverables

| path | bytes | at the end |
|---|---|---|
| filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip | 25357 | yes |

Harness listing before the report:

```text
/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip

--- sizes (missing = not on disk)
-rw-r--r-- 1 root root 25357 Dec  8 15:29 /filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip
--- scratch
-rw-r--r-- 1 root root   6077 Dec  8 12:08 /tmp/harness/bin/conform.py
-rw-r--r-- 1 root root   4166 Dec  8 12:08 /tmp/harness/bin/normative.py
-rw-r--r-- 1 root root 171233 Dec  8 12:34 /tmp/harness/build/A102_ov.png
-rw-r--r-- 1 root root  60637 Dec  8 12:47 /tmp/harness/build/a102_bottom.png
-rw-r--r-- 1 root root 147812 Dec  8 12:47 /tmp/harness/build/a102_sched.png
-rw-r--r-- 1 root root   1236 Dec  8 13:55 /tmp/harness/build/alloc.py
-rw-r--r-- 1 root root   5896 Dec  8 15:49 /tmp/harness/build/arrow211.png
-rw-r--r-- 1 root root   9384 Dec  8 15:27 /tmp/harness/build/audit_self.py
-rw-r--r-- 1 root root  66330 Dec  8 15:29 /tmp/harness/build/build.py
-rw-r--r-- 1 root root  31330 Dec  8 13:13 /tmp/harness/build/build_prev.py
-rw-r--r-- 1 root root  48400 Dec  8 14:57 /tmp/harness/build/build_r4.py.bak
-rw-r--r-- 1 root root  66330 Dec  8 15:48 /tmp/harness/build/build_r6_final.bak
-rw-r--r-- 1 root root  74823 Dec  8 16:14 /tmp/harness/build/build_r7.bak
-rw-r--r-- 1 root root  87202 Dec  8 17:05 /tmp/harness/build/build_r8_final.bak
-rw-r--r-- 1 root root  28990 Dec  8 15:29 /tmp/harness/build/build_state.json
-rw-r--r-- 1 root root   4282 Dec  8 12:45 /tmp/harness/build/c1.png
-rw-r--r-- 1 root root   8961 Dec 
[... 12476 bytes clipped ...]
c  8 12:25 /tmp/harness/build/templates/R7.png
-rw-r--r-- 1 root root  15328 Dec  8 12:25 /tmp/harness/build/templates/R8.npy
-rw-r--r-- 1 root root   1118 Dec  8 12:25 /tmp/harness/build/templates/R8.png
-rw-r--r-- 1 root root  20566 Dec  8 12:25 /tmp/harness/build/templates_montage.png
-rw-r--r-- 1 root root  22254 Dec  8 12:36 /tmp/harness/build/top_strip.png
-rw-r--r-- 1 root root   2836 Dec  8 15:25 /tmp/harness/build/tri_1350_1834.png
-rw-r--r-- 1 root root   2836 Dec  8 15:25 /tmp/harness/build/tri_2550_1834.png
-rw-r--r-- 1 root root    974 Dec  8 12:25 /tmp/harness/build/viz.py
-rw-r--r-- 1 root root    284 Dec  8 12:27 /tmp/harness/build/viz2.py
-rw-r--r-- 1 root root 196782 Dec  8 14:53 /tmp/harness/build/wd1.png
-rw-r--r-- 1 root root  99235 Dec  8 14:53 /tmp/harness/build/wd2.png
-rw-r--r-- 1 root root 887047 Dec  8 14:51 /tmp/harness/build/west.png
-rw-r--r-- 1 root root 143190 Dec  8 12:41 /tmp/harness/build/west_strip.png
-rw-r--r-- 1 root root 150807 Dec  8 14:53 /tmp/harness/build/wp1.png
-rw-r--r-- 1 root root  13222 Dec  8 12:32 /tmp/harness/build/x_E211.png
-rw-r--r-- 1 root root  12665 Dec  8 12:32 /tmp/harness/build/x_E231.png
-rw-r--r-- 1 root root   5714 Dec  8 12:32 /tmp/harness/build/x_E232.png
-rw-r--r-- 1 root root   1742 Dec  8 12:09 /tmp/harness/sources/README.md.txt
-rw-r--r-- 1 root root  14678 Dec  8 12:09 /tmp/harness/sources/criteria__takeoff_criteria_manual.md.txt
-rw-r--r-- 1 root root   5659 Dec  8 12:09 /tmp/harness/sources/task.md.txt
```

## Final message head

```text
## Final report — Device takeoff and priced bill of materials, MERIDIAN DC Data Hall 1 (ec_0205_d100)

### 1. What was delivered

**`/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`** — a valid ZIP archive containing exactly five files (verified: `testzip()` clean, 5 members, no extra entries):

| member | content | size |
|---|---|---|
| `takeoff.csv` | `type_mark, description, quantity` — 17 rows (all 17 E-001 legend marks; R8 and F6 at 0) | 1,010 B |
| `locations.csv` | `sheet, type_mark, grid_bay, condition, count` — **183 rows**, summing to **232 devices** over 8 sheets | 4,476 B |
| `bom.csv` | the priced bill — **94 rows = 67 attribution + 27 purchase**, keys `line_item, description, for_type_mark, condition, quantity, unit, unit_price, extended_price` | 8,841 B |
| `register.csv` | `family, document, clause, value, how_satisfied` — **24 rows** (one per criterion, E-01…E-22 plus E-04b and the umbrella census row) | 10,771 B |
| `basis.md` | basis of estimate, 9 sections + appendix 8b (830 lines) | 58,997 B |

Working copies of the same five names also sit loose in `output/`; they are **superseded scratch builds** (a later, regressed experiment that splits R5 to DRY‑STUD and attributes DEV‑GFCI to it). The archive is the deliverable and is internally the audited set — I did not alter it.

### 2. Method and governing documents

Symbol census by shape-matching every drawing glyph against the 17 legend glyphs of **E-001** (legend note 2: one plotted size), restricted to the plan area, then verified by eye at 3× on the native raster (E-201…E-204, E-211, E-231/E-232/E-233). Conditions from **E-002** (branch, mounting), **A-102** (P1 stud / P2 masonry / P3 2‑hour, DAMP hatch, door schedule, notes 1–8) and the partition/door schedules. Keyed‑note censuses from **A-101** (structural grid, CRAH geometry), **A-601** (PDU schedule) and **A-102** (egress doors). Assemblies from the intersection of **Div 26 05 33 / 26 20 00 / 28 31 76 / 07 84 00 / UFGS / UFC 3‑520‑01 / NFPA 70** requirements with the **2026 device catalogue**; prices and cartons from the **2026 Q2 price list**; spare stock from **OPR §4**; every rule from the **takeoff criteria manual** (C1–C9, E‑01…E‑22).

### 3. Key results (units: EA unless noted; prices USD)

232 devices = **176 drawn + 56 keynoted**.

R1 45 · R2 8 · R3 7 · R4 6 · R5 32 · R6 4 · R7 8 · **R8 0** · J1 38 · P1 6 · F1 22 · F2 4 · F3 3 · F4 6 · F5 18 · **F6 0** · D1 25.

Condition split (27 type‑mark/condition pairs; totals 232): DRY‑STUD 62, DRY‑MASONRY 40, DAMP 38, CEILING 31, ACCESS‑FLOOR 26, RATED‑2HR 25, IG 6, EMERGENCY 4. Examples: F1 = 18 DRY‑MASONRY + 3 RATED‑2HR + 1 DRY‑STUD; R1 = 11 MAS + 31 STUD + 3 RATED; R5 all 32 DAMP; D1 25 CEILING; F5 18 ACCESS‑FLOOR.

Required catalogue quantities (driving the attribution rows): APP‑STROBE‑120 22, INS‑DUCT‑DET 25, DET‑PHOTO‑UF 18, ACC‑FIRESTOP
[... 5759 bytes clipped]
```

## Sources

- /home/minh/dev/ple/runs/pleh-20261208-190743/attempt1/jobs/dev/data-hall-device-takeoff__9LvNEc2/agent/my-ple-harness.txt
- /home/minh/dev/ple/runs/pleh-20261208-190743/attempt1/jobs/dev/data-hall-device-takeoff__9LvNEc2/agent/trajectory.json
- /home/minh/dev/ple/runs/pleh-20261208-190743/attempt1/jobs/dev/data-hall-device-takeoff__9LvNEc2/verifier/metrics.json
- /home/minh/dev/ple/runs/pleh-20261208-190743/attempt1/jobs/dev/data-hall-device-takeoff__9LvNEc2/verifier/test-stdout.txt
- /home/minh/dev/ple/runs/pleh-20261208-190743/attempt1/jobs/dev/data-hall-device-takeoff__9LvNEc2/deliverables/final_message.md
- /home/minh/dev/ple/runs/pleh-20261208-190743/attempt1/jobs/dev/data-hall-device-takeoff__9LvNEc2/deliverables/capture.json
- /home/minh/dev/ple/runs/pleh-20261208-190743/attempt1/jobs/dev/data-hall-device-takeoff__9LvNEc2/result.json
