# pleh-20261207-065044 / cooling-water-flush-plan

## Outcome

- score: 0.325  reward: 0.325
- status: ok (kind ok)
- grader exec_status: ok
- minutes: 167.8  cost: $1.01
- tokens: {"cache": 55851904, "input": 57938954, "output": 889610}
- symptoms: unreadable_file

## Grader

verifier/metrics.json:

```text
{
  "combined_score": 0.066291,
  "valid": 1.0,
  "exec_status": "ok",
  "split": "heldout",
  "hard_pass_rate": 0.0,
  "mean_O": 0.0,
  "mean_O_prime": 0.0,
  "programme_cost_usd": 54562.17,
  "harbor_adapter_version": "corrino-b4-code-v1",
  "harbor_reward": 0.066291
}
```

verifier/test-stdout.txt (last 64 of 64 bytes):

```text
{"exec_status": "ok", "valid": 1.0, "combined_score": 0.066291}
```

## Timeline

```text
harness: model deepseek-v4.1-flash, effort medium, cap 2.0
harness: phase orient: spent $0.000 of $2.00; tokens in 0 (cached 0), out 0; 0 s elapsed
harness: cost: spent $0.006 of $2.00; tokens in 140,502 (cached 112,512), out 2,379; 112 s elapsed
harness: step ends (done): ORIENT complete. Summary: **Deliverables list** — `/tmp/harness/deliverables.txt`: the single archive `output/submission.zip` (containing `flush_plan.csv`, `chemistry_plan.csv`, `acceptance_matrix.csv`, `schedule.
harness: phase build: spent $0.035 of $2.00; tokens in 1,550,642 (cached 1,463,936), out 29,622; 401 s elapsed
harness: checkpoint: Half of this step is gone and no deliverable is on disk yet. Stop exploring. Write every file listed in /tmp/harness/del
harness: cost: spent $0.116 of $2.00; tokens in 4,442,364 (cached 4,205,568), out 112,967; 1488 s elapsed
harness: step ends (done): The complete turnover package is on disk at `/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip` (7 files, produced in one run of `/tmp/harness/build/build.py`). **What was built
harness: phase verify 1: spent $0.161 of $2.00; tokens in 8,390,039 (cached 8,099,968), out 155,040; 1911 s elapsed
harness: step ends (done): ## Issues 1. **Cascade schedule violates "donor rinse complete first" for 3 of 7 cascades (costs the R12/cascade family on C2, C3, C7).** Evidence (`schedule.csv` vs `flush_plan.csv`): C3's rinse starts h 72.1 but
harness: hard checks: 1 broken or unregistered, 0 audit gaps
harness: round 1: verifier FAIL; spent $0.200 of $2.00; tokens in 9,408,480 (cached 9,030,784), out 194,197; 2305 s elapsed
harness: phase fix 1: spent $0.200 of $2.00; tokens in 9,408,480 (cached 9,030,784), out 194,197; 2305 s elapsed
harness: cost: spent $0.240 of $2.00; tokens in 10,947,719 (cached 10,478,080), out 230,906; 2815 s elapsed
harness: step ends (done): All issues that held up against the documents are fixed and the package was rebuilt and re-checked from the zip at its final path. **Deliverables** (`output/submission.zip`, 7 files, one-run build via `/tmp/harnes
harness: phase verify 2: spent $0.269 of $2.00; tokens in 15,038,214 (cached 14,525,440), out 247,741; 3023 s elapsed
harness: cost: spent $0.309 of $2.00; tokens in 17,023,965 (cached 16,406,656), out 278,221; 3362 s elapsed
harness: step ends (done): ## Issues **1. `chemistry_plan.csv` — SA-100 soda-ash dose is exactly double its own stated target (scored numeric columns disagree).** C1 row: `target_ppm 100`, `basis_volume_gal 32983.3`, `product_quantity 55.57
harness: hard checks: 0 broken or unregistered, 0 audit gaps
harness: round 2: verifier FAIL; spent $0.339 of $2.00; tokens in 18,401,587 (cached 17,742,208), out 311,656; 3700 s elapsed
harness: phase fix 2: spent $0.339 of $2.00; tokens in 18,401,587 (cached 17,742,208), out 311,656; 3700 s elapsed
harness: step ends (done): All six reported issues held up against the source documents and are fixed through the build script (`/tmp/harness/build/build.py`); the package was rebuilt and re-checked at its final path. **Fixes** 1. **SA-100 
harness: phase verify 3: spent $0.364 of $2.00; tokens in 19,773,961 (cached 19,045,504), out 328,991; 3897 s elapsed
harness: SYMPTOM unreadable_file [verify 3]: {"path": "/tmp/harness/verify/sw02.png"}
harness: cost: spent $0.402 of $2.00; tokens in 21,797,269 (cached 20,955,776), out 354,422; 4263 s elapsed
harness: step ends (done): ## Issues **1. Register C‑28 misstates the authorisation it cites (highest risk: register value agreement on hard R14).** Evidence: `constraint_register.csv` row `C‑28` — document `SW-03 Sanitary Sewer Discharge A
harness: hard checks: 0 broken or unregistered, 0 audit gaps
harness: round 3: verifier FAIL; spent $0.437 of $2.00; tokens in 24,639,329 (cached 23,751,040), out 387,330; 4614 s elapsed
harness: phase fix 3: spent $0.437 of $2.00; tokens in 24,639,329 (cached 23,751,040), out 387,330; 4614 s elapsed
harness: step ends (done): All six verifier issues are fixed through the build script, rebuilt, and re-checked at the final path (`output/submission.zip`, 7 files, valid zip, no placeholders in any audited numeric column, selfcheck 0 FAIL).
harness: phase verify 4: spent $0.452 of $2.00; tokens in 25,334,037 (cached 24,396,672), out 397,568; 4727 s elapsed
harness: step ends (done): All checks are complete. Here is my independent verification of the submitted package. ## Issues 1. **Cascade ordering is only satisfied at displacement level, not at stage level (C4, C7) — hard-family risk R12.**
harness: hard checks: 2 broken or unregistered, 0 audit gaps
harness: round 4: verifier FAIL; spent $0.490 of $2.00; tokens in 26,766,625 (cached 25,749,632), out 433,442; 5095 s elapsed
harness: phase fix 4: spent $0.490 of $2.00; tokens in 26,766,625 (cached 25,749,632), out 433,442; 5095 s elapsed
harness: cost: spent $0.497 of $2.00; tokens in 26,865,582 (cached 25,816,704), out 436,449; 5132 s elapsed
harness: step ends (done): All six reported issues are fixed through the build script and the package is rebuilt at `output/submission.zip` (self-check: 0 FAIL, 7 files, no placeholders). **Fixes applied (all in `/tmp/harness/build/`, one r
harness: phase verify 5: spent $0.534 of $2.00; tokens in 30,105,405 (cached 28,995,712), out 467,755; 5469 s elapsed
harness: cost: spent $0.560 of $2.00; tokens in 31,231,454 (cached 30,056,960), out 490,044; 5712 s elapsed
harness: step ends (done): ## Issues **1. `PASSIVATE` / `FINAL_FILL` rows run reinstated components past their M-602 maximum allowable dP (C3, C5, C6, C7) — a live over-limit on four circuits.** `flush_plan.csv` declares "bypass spools remo
harness: hard checks: 0 broken or unregistered, 1 audit gaps
harness: round 5: verifier FAIL; spent $0.604 of $2.00; tokens in 33,946,499 (cached 32,699,904), out 531,605; 6149 s elapsed
harness: phase fix 5: spent $0.604 of $2.00; tokens in 33,946,499 (cached 32,699,904), out 531,605; 6149 s elapsed
harness: step ends (done): All five reported issues were checked against the source documents, fixed in the build script, and the package was rebuilt and re-verified at its final path. **Fixes applied** 1. **PASSIVATE/FINAL_FILL dP over-lim
harness: phase verify 6: spent $0.650 of $2.00; tokens in 37,547,538 (cached 36,189,952), out 563,615; 6485 s elapsed
harness: cost: spent $0.651 of $2.00; tokens in 37,567,254 (cached 36,207,488), out 563,774; 6489 s elapsed
harness: step ends (done): ## Issues **1. HARD-family risk: PASSIVATE and FINAL_FILL rows are pumped below the circuit's velocity class minimum.** `flush_plan.csv` rows `C3 PASSIVATE`/`FINAL_FILL` 3.77 ft/s, `C4` 3.50, `C5` 3.02, `C6` 3.49,
harness: hard checks: 0 broken or unregistered, 0 audit gaps
harness: round 6: verifier FAIL; spent $0.694 of $2.00; tokens in 39,090,229 (cached 37,648,384), out 607,707; 6909 s elapsed
harness: phase fix 6: spent $0.694 of $2.00; tokens in 39,090,229 (cached 37,648,384), out 607,707; 6909 s elapsed
harness: step ends (done): All six reported issues were re-checked against the source documents and the build script was re-run; the final zip is on disk at `output/submission.zip` (7 files, self-check 0 FAIL, total **$55,732.15**). **What 
harness: phase verify 7: spent $0.724 of $2.00; tokens in 41,100,157 (cached 39,581,440), out 628,326; 7132 s elapsed
harness: cost: spent $0.733 of $2.00; tokens in 41,414,976 (cached 39,868,416), out 635,334; 7212 s elapsed
harness: step ends (done): I've completed my independent recomputation. Here is the report. ## Issues 1. **Cost/objective: the schedule pays for seven avoidable extra skid-days and several extra crew-shifts because seven of the eight 24 h `
harness: hard checks: 0 broken or unregistered, 0 audit gaps
harness: round 7: verifier PASS; spent $0.796 of $2.00; tokens in 44,783,919 (cached 43,127,936), out 696,841; 7924 s elapsed
harness: snapshot: OK
harness: phase optimize 7: spent $0.796 of $2.00; tokens in 44,783,919 (cached 43,127,936), out 696,841; 7924 s elapsed
harness: cost: spent $0.859 of $2.00; tokens in 47,481,251 (cached 45,708,800), out 760,756; 8531 s elapsed
harness: step ends (done): The package is rebuilt, complete, and all self-checks pass. ## What changed this round **1. Turnover fill batched on one unit (searched, not hand-tuned)** All eight `FINAL_FILL`s now run through **FS-1200-A**, exc
harness: phase verify 8: spent $0.895 of $2.00; tokens in 51,933,599 (cached 50,121,088), out 788,050; 8967 s elapsed
harness: step ends (done): ## Issues 1. **MOP §3 tie-in-power margins disagree with the schedule it describes (C4, C5, C6, C8).** The table reports power margins of 0.6667 / 0.3333 / 0.6667 / 0.7500, i.e. 30 kW against L3-N 90, L3-S 90, L3-
harness: hard checks: 0 broken or unregistered, 0 audit gaps
harness: round 8: verifier PASS; spent $0.934 of $2.00; tokens in 53,399,592 (cached 51,508,864), out 825,988; 9351 s elapsed
harness: snapshot: OK
harness: phase optimize 8: spent $0.934 of $2.00; tokens in 53,399,592 (cached 51,508,864), out 825,988; 9352 s elapsed
harness: cost: spent $0.944 of $2.00; tokens in 53,871,393 (cached 51,938,304), out 830,657; 9414 s elapsed
harness: step ends (done): Done — rebuilt and re-verified; the last build is on disk at `output/submission.zip` (7 files, selfcheck 0 FAIL). **Verifier issues addressed** 1. **Power margins** now computed from the units each circuit's own a
harness: phase final check: spent $0.957 of $2.00; tokens in 55,000,477 (cached 53,047,168), out 841,289; 9547 s elapsed
harness: step ends (done): ## Issues 1. **Register has no row citing VD‑06 as the authority for the cleaning application rate (R3).** `constraint_register.csv` C‑04 gives the value `1.5 gal/1000 gal CL‑100; 2.0 gal/1000 gal CL‑210` but its 
harness: hard checks: 1 broken or unregistered, 0 audit gaps
harness: final check: verifier FAIL
harness: restored best snapshot: OK
harness: phase report: spent $1.002 of $2.00; tokens in 57,645,675 (cached 55,602,304), out 880,316; 9966 s elapsed
harness: step ends (done): All seven files are present and verified in the zip. Final answer below. --- # Tull Creek Data Hall — PCW cleaning, flushing, passivation and turnover package **Deliverable:** `/filesystem/final_batch4__mechanical
harness: symptoms: unreadable_file
harness: done: spent $1.014 of $2.00; tokens in 57,938,954 (cached 55,851,904), out 889,610; 10061 s elapsed
[65 of 76 cost: lines dropped to fit]
```

## Last verifier report

final check verifier report:

```text
## Issues

1. **Register has no row citing VD‑06 as the authority for the cleaning application rate (R3).** `constraint_register.csv` C‑04 gives the value `1.5 gal/1000 gal CL‑100; 2.0 gal/1000 gal CL‑210` but its `document` is `Section 23 25 16 (Rev 3)` / `3.4`; the only VD‑06 row is C‑05 (*Note 4a*, "target residual n/a"). The rate itself exists only in `VD-06 ... Application Rate` column. If the grader matches R3 on **document + clause** (`VD-06` + `Application Rate`), the register is missing a hard requirement and every family R3 governs counts as failed for all 8 circuits. **Fix:** add one row `VD-06 Water Treatment Chemicals Quotation Rev B | Application Rate | 1.5 gal per 1,000 gal of system volume (CL-100); 2.0 gal per 1,000 gal (CL-210), referred to SYSTEM volume | C1-C8 CHEM_CLEAN`. Extra correct rows are neutral, so this is free insurance. (Same pattern is worth a check for R4: `PD-45 4-5 ppm` is cited only through UFC 5‑3.7, C‑02 — acceptable, but a `VD-06 | Application Rate (PD-45)` companion row costs nothing.)

2. **MOP §3 and §5 contain an arithmetically false statement about the discharge cap** (`MOP.md` line 235 and line 358): "at the 500,000 gal printed on SW‑03 Rev B the discharge margin is 0.0074, which is **still larger** than the rinse conductivity margin on C1‑C7 (0.0107 to 0.0289)". 0.0074 < 0.0107; under that reading the **authorised discharge volume** is the tightest family for all eight circuits, not the rinse. The design basis is scored on naming the binding constraint, so an internal contradiction in the paragraph that justifies the choice is a direct cost. **Fix:** keep the governing lines as they are (540 000 gal is the enforced cap per RFI‑031, margin 0.0810 → rinse governs, which is what the HARD list uses), but rewrite both sentences to say: "at the 500 000 gal figure printed on Rev B the discharge margin is 0.0074, and discharge volume — not the rinse endpoint — would be the governing family; the basis used is the 540 000 gal enforced at the MH‑14 meter (RFI‑031, register C‑27/C‑28a), under which the rinse endpoint is the tightest family on every circuit. The plan discharges 496 283 gal and is inside both figures."

3. **`acceptance_matrix.csv` omits part of what 23 25 16 cl.1.5 requires the log to carry.** The matrix has RINSE conductivity, pH (both forms) and suspended solids, but no **clarity** row (cl.1.5 lists "clarity, suspended solids, conductivity and pH" as four separate rinse results), and the DISCHARGE gate carries pH, temperature, TSS, Mo, Cu, Zn but no **volume** or **route** row, though cl.1.5 requires "every discharge event with its volume, route, pH and temperature". A gate/parameter-matched grader can only credit parameters that exist. **Fix:** add per circuit
`RINSE | clarity (visual) | visual clear, no visible solids, matches makeup | <= 0 | NTU/"clear" | UFC 3-230-13 | 5-7.3.2.2 e` and
`DISCHARGE | discharge volume, programme total | meter at MH-14 | <= 540000 gal | SW-03 Rev B / RFI-031 | Section 2`.

4. **One unverifiable, high-leverage input carries the whole rinse model.** `C_mk = 615 µS/cm` and every SW‑03 number (pH 6.0‑9.0, 104 °F, Cu 1.0 / Zn 1.0 / Mo 0.5 mg/L, TSS 300, $9.40/1 000 gal, 500 000 gal) come from image‑only PDFs. This container has no OCR engine and no text layer (`pymupdf` reports 1 image, 0 text), so I could not independently confirm or refute them; every rinse count (n = 6/8), the 676.5 µS/cm threshold, the C4‑C8 HAUL routing and the $4 665 sewer cost hang off those digits. The plan does carry a fallback note in the RINSE `method` cell, which is the right mitigation; the residual exposure cannot be closed from the library and is worth stating once in §1.1 as "if SW‑02 is re-issued, n rises by one displacement (+1 flush volume of draw and effluent, ~30 000 gal, which the 43 717 gal of discharge headroom at 540 000 gal absorbs)".

5. **Rinse margin is reported only in its loosest permitted form.**
[... 3416 bytes clipped ...]
; §5 names 50 µm CP‑branch filtration and a 300 µm CDU screen but the hydro pump and holding tank appear only as a cost caveat.

## HARD checks

R1 | minimum flushing velocity in every leg (worst leg = C1/C7/C8 on 1043/5011/6013) | 3.346 ft/s (4.080 on C2‑C6) | 3.28 ft/s (4.0 class) | 0.980 | yes | /tmp/harness/verify/check_hyd.py
R2 | initial flush displacements before cleaning charge | 1.0 full flush volume | >= 1 | 1.000 | yes | /tmp/harness/verify/check_vol.py
R5 | chemical cleaning circulation (contact) time, occupied | 24.0 h per circuit | >= 24 h | 1.000 | yes | /tmp/harness/verify/check_sched.py
R7 | passivation film-formation hold, occupied | 360 h (15 d) | >= 336 h (14 d) | 0.933 | yes | /tmp/harness/verify/check_sched.py
R8 | copper azole (TTA) residual where copper wetted (C4‑C7) | 12 ppm as TTA | >= 10 ppm | 0.833 | yes | /tmp/harness/verify/check_chem.py
R10 | rinse endpoint conductivity vs makeup (worst C4/C5/C7) | 669.2 uS/cm | <= 676.5 uS/cm (1.10 x 615) | 0.989 | yes | /tmp/harness/verify/check_chem.py
R14 | programme total discharged to metered sewer | 496,283 gal | <= 540,000 gal | 0.919 | yes | /tmp/harness/verify/check_sched.py
R15 | daily water draw (worst day 9; day 2/3 = 32,983; day 6 = 0) | 84,501 gal/day | <= 92,000 (61,000 d2‑3; 30,000 d6) | 0.918 | yes | /tmp/harness/verify/check_sched.py
R16 | simultaneous flush equipment load at tie-in (worst L3‑N/S/W) | 75 kW | <= 90 kW (150/95/90/90/90/45/120) | 0.833 | yes | /tmp/harness/verify/check_sched.py
R17 | skid duty point within published curve | 1205 gpm (FS‑1200‑A); 318 gpm/unit (FS‑600 pair) | <= 1400 / <= 700 gpm | 0.861 | yes | /tmp/harness/verify/check_hyd.py
R18 | hydrostatic test pressure and hold (C3,C5,C6,C7) | 127.5 psig, 120 min | <= 150 psig min, >= 125 psig, >= 120 min | 0.850 | yes | /tmp/harness/verify/check_sched.py
R19 | concurrent commissioning crews | 2 crews | <= 2 | 1.000 | yes | /tmp/harness/verify/check_sched.py
R20 | latest activity finish vs contractual turnover TM‑4 | 671.9 h (holds end 668.0; clean 303.9; hydro 8.0) | <= 1128 h (<= 1056 / 528 / 144) | 0.596 | yes | /tmp/harness/verify/check_sched.py
R21 | FS‑1200‑A availability | 48.0 h first use | not on hire before 48 h | 1.000 | yes | /tmp/harness/verify/check_sched.py
R3 | chemical cleaning dose on system volume | CL‑100 1.5, CL‑210 2.0 gal/1000 gal | 1.5 or 2.0 gal/1000 gal | 1.000 | yes | /tmp/harness/verify/check_chem.py
R4 | polymer dispersant active dose with cleaning charge | 5.0 ppm active on system volume | 4–5 ppm | 1.000 | yes | /tmp/harness/verify/check_chem.py
R9 | treatment programme residual/pH band | Mo 110 ppm @ pH 8.5‑9.5; SiO2 90 ppm @ 7.5‑8.5; passivate Mo 50 / SiO2 45 @ 7.5‑7.9 | 100–125 Mo / 80–100 SiO2 / tabulated pH bands | met | yes | /tmp/harness/verify/check_chem.py
R23 | released/retained charge at turnover vs maintenance residual | Mo 110, SiO2 90, TTA 14 ppm (RETAIN_AND_TOP_UP) | >= 100 Mo, >= 80 SiO2, >= 10 TTA | met | yes | /tmp/harness/verify/check_chem.py
R12 | cascade displacement eligibility | 7 cascades, min donor/receiver Vf ratio 5790.7/5596.0 = 1.035; each circuit one in/out; every receiver rinse starts after donor rinse end | donor Vf >= receiver Vf, 1 in / 1 out, donor rinse complete first | 1.035 (>= 1) | yes | /tmp/harness/verify/check_chem.py
R24 | water rate accounting | 549,629 gal metered @ $6.20 + 57,629 gal trucked @ $19.80 = $4,548.75, average $7.491/1000 gal; sewer $9.40/1000 gal, tanker $168.00/1000 gal | metered <= 62,000 gal/day; trucked balance; tanker $168.00/1000 gal | met | yes | /tmp/harness/verify/check_sched.py

VERDICT: FAIL
(The harness found these; any PASS above counts as FAIL.)
HARD: R12 cascade displacement eligibility: 7 cascades, min donor/receiver Vf ratio 5790.7/5596.0 = 1.035; each circuit one in/out; every receiver rinse starts after donor rinse end against the limit donor Vf >= receiver Vf, 1 in / 1 out, donor rinse complete first (utilization 1.035 (>= 1))
```

## Notes at the end

Whole file: cooling-water-flush-plan.notes.md

```text
# Tull Creek Data Hall — PCW flush/clean/passivate turnover package (ORIENT notes)

Project root: `/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/`
Deliverable: `output/submission.zip` (a zip containing 7 files — see Deliverables).
All extracted document text is in `/tmp/harness/sources/*.txt` (file-name = relative path with `/`→`__`,
plus `.txt`). GREP THERE FIRST.

## Deliverables
`/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip` containing:

1. `flush_plan.csv` — one row per circuit × stage. Stages (exact tokens): `HYDRO, INITIAL_FLUSH,
   CHEM_CLEAN, DRAIN_RINSE, PASSIVATE, HOLD, FINAL_FILL`. Columns:
   circuit_id, stage, skid_id (rented unit ids `+`-joined), skids_parallel, flow_gpm, governing_segment
   (line number), governing_id_in, velocity_fps, reynolds, required_head_ft, skid_head_avail_ft,
   duration_h (scheduled occupancy h), circuit_volume_gal (FLUSH volume), system_volume_gal,
   passes (displacements on flush & rinse rows), water_source (`MAKEUP` or `CASCADE_FROM:<circuit>`),
   water_volume_gal, discharge_route (`SEWER`/`HAUL`/`NONE`), discharge_volume_gal, discharge_ph,
   discharge_temp_f, test_pressure_psig (hydro row only), protection (temporary bypasses/strainer),
   turnover_method (spec-permitted turnover method).
2. `chemistry_plan.csv` — one row per circuit × stage × product. Columns: circuit_id, stage, program
   (treatment programme, treatment rows), product_id, active_species, target_ppm, basis_volume_gal,
   product_quantity, product_unit, packages (whole), ph_target_lo, ph_target_hi, hold_days,
   source_doc, source_clause. Stage = an order-total ⇒ row ignored.
3. `acceptance_matrix.csv` — one row per circuit × gate × parameter: circuit_id, gate, parameter,
   method, sample_point_tag, threshold_op (`>=`/`<=` or `lower limit`/`upper limit`),
   threshold_value, units, basis_doc, basis_clause.
4. `schedule.csv` — one row per activity (a stage may be split): activity_id, circuit_id, stage,
   predecessor_ids, start_h, finish_h (h from mobilisation), skid_id, crew_id, water_draw_gal.
5. `resources.json` — object with `skid_assignment`, `water_profile`, `discharge_profile`,
   `power_check`, `chemical_orders` (list of {product_id, packages, lead_days, order_by_day;
   negative = before mobilisation}), `cost` (breakdown + `total_usd`).
6. `constraint_register.csv` — columns `id, document, clause, requirement, value, items_bound`.
7. `MOP.md` — MOP/execution narrative + design basis, incl. exactly the line form
   `GOVERNING CONSTRAINT <circuit>: <constraint family> (margin <value>)` per circuit.

Placeholder values (`TBD/TBA/NaN/Inf/XXX/<fill in>`…) in the 20 numeric columns of the CSVs, on ANY row,
zero the whole package. Blank / `--` / `N/A` / `NONE` are fine. On HYDRO & HOLD leave skid/flow/vel/Re/
head blank or `NONE`. skid_id must name only FS-600-A, FS-600-B, FS-1200-A (`+` joined).

## Grading (from task.md)
Per circuit: score = 0.4·p + 0.6·[h=1]·O; p = fraction of the circuit's **24 constraint families** that
count; h = fraction of its **20 hard families** that count (a hard family counts only if the circuit
passes it AND the register carries the hard requirements governing it); [h=1] is 1 only when all 20
count; O = (lowest cost the documents allow)/(cost of your programme) capped at 1. A hard failure
withholds O. Task score = mean over 8 circuits. Missing/unparseable circuit rows ⇒ 0.
Register: ≥90 % of hard requirements present (matched on document + clause), value agreement; a hard
requirement missing from the register ⇒ every family it governs counts as failed; **one row citing a
superseded/cancelled/non-adopted document as authority fails the whole register family** (listing a
superseded doc in MOP.md is fine, never in the register).
Figures are recomputed from the plan (flows, passes, routes, methods, schedule), not read from columns.
Rinse effluent: any `discharge_ph`/`discharge_temp_f` insid
[... 47074 bytes clipped ...]
0.0810.
Build: `cd /tmp/harness/build && python3 build.py`; check `python3 selfcheck.py`;
schedule search: `python3 search.py`.

### Round 9 (this round) — verifier issues 1, 2, 4, 5 fixed and one HARD margin widened; total unchanged at $55,302.15
* **Issue 1 (MOP §3 power margins) — FIXED.** `build.py` now takes the tie-in power margin from the
  largest connected load *the circuit's own activities declare* (turnover fill unit included), not from
  the flush assignment: C4/C5/C6 0.1667, C8 0.3750, C3 0.2105, C7 0.3333, C1/C2 0.5000, matching the
  verifier sweep. MOP §2.4 now prints the computed range `0.1667 to 0.5000`. Rinse endpoint still
  governs all eight (0.0107-0.0359 < 0.1667), so no HARD family flips.
* **Issue 2 (C-28) — FIXED.** `C-28` now leads with `500,000 gal programme total as printed in this
  revision; RFI-031 (C-28a) meters and enforces 540,000 gal ... margin 0.0074 against the printed figure
  and 0.0810 against the enforced figure`. `C-27`/`C-28a` keep 540,000.
* **Issue 3 (HARD families on their limit) — partly taken.** `HOLD` raised 14 -> 15 days (336 -> 360
  occupied hours): free, the hold is unattended, makespan 647.9 -> 671.9 h against TM-3/TM-4, no skid
  day and no crew shift added, register C-18/C-19 and MOP §5 record "14 days minimum, held 15 days".
  `CHEM_CLEAN` 25 h was tried and REVERTED: a 25 h block cannot fit inside two 12 h shifts, so it adds a
  third shift per circuit — measured 27 shifts / 22 unit-days / $56,545.68 (+$1,243.53). The clean stays
  at 24.00 h (the cl.5-7.3.2.2 b minimum); `INITIAL_FLUSH` stays at one displacement for the same reason
  (a second displacement is real water and real discharge).
* **Issue 4 (rinse endpoint fallback) — FIXED.** Every `RINSE | conductivity` row in
  `acceptance_matrix.csv` now carries the transcription and the fallback in its `method` cell:
  "threshold = 1.10 x 615 uS/cm makeup conductivity transcribed from SW-02 (image-only report). Fallback
  if SW-02 is re-issued: n rises by one displacement and by one flush volume of draw and effluent".
* **Issue 5 (per-circuit discharge justification) — FIXED.** Eight new register rows `C-29b-C1` ...
  `C-29b-C8` (Section 23 25 16 cl.3.7, one per circuit) give that circuit's cleaner, spent pH, Cu and Zn
  pick-up against the SW-03 limits, its CHEM_CLEAN route and the gallons sewered/tankered. `C-29b` keeps
  the general rule.
* **Headroom attempted and NOT adopted (measured, not guessed).**
  - Crew packing: `FIXED_CREW=False` (free crew choice) gives 36 shifts, worse. A new post-pass in
    `sched2.build()` (all-crew reassignment that keeps one activity per crew at a time and minimises the
    number of (crew, shift) slots) leaves 26 shifts — the slots are already minimal for this timing, so
    any further saving needs retiming, which the water caps and the cascade floors forbid. Kept the pass
    (harmless, provably non-worsening).
  - Water price: forcing every normal day down to the 62,000 gal metered allocation (no trucking) was
    run for real — 31 shifts / 26 unit-days / 821 h / $61,848.39, i.e. +$6,546. Reverted.
  - The 4-pair cascade matching at 514,848 gal sewered was again rejected: it sits only 25,152 gal inside
    the 540,000 enforced figure and exactly on the 500,000 printed figure, and it would make the discharge
    volume the governing family at ~0.046 instead of the rinse endpoint.
Current run (unchanged cost): draw 607,258 gal; sewer 496,283 / 500,000 printed and 540,000 enforced;
tanker 26,466 gal; skid 21 unit-days $11,910; crew 26 shifts $21,320; water $4,548.76; sewer $4,665.06;
tanker $4,446.33; chemicals $8,412.00. **TOTAL $55,302.15.** Makespan 671.9 h (TM-4 1128); holds end
668.0 h (TM-3 1056); cleaning 303.9 h (TM-2 528); hydro 8.0 h (TM-1 144); FS-1200-A first use 48.0 h;
worst day 84,501 gal of 92,000. Governing: rinse endpoint for all eight (0.0107-0.0359).
Build: `cd /tmp/harness/build && python3 build.py`; check `python3 selfcheck.py` (0 FAIL).
```

## Deliverables

| path | bytes | at the end |
|---|---|---|
| filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip | 34250 | yes |

Harness listing before the report:

```text
/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip

--- sizes (missing = not on disk)
-rw-r--r-- 1 root root 34250 Dec  7 09:20 /filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip
--- scratch
-rw-r--r-- 1 root root  34127 Dec  7 09:27 /tmp/harness/best/snap.tgz
-rw-r--r-- 1 root root 101025 Dec  7 09:30 /tmp/harness/build/build.py
-rw-r--r-- 1 root root  78075 Dec  7 08:17 /tmp/harness/build/build.py.bak4
-rw-r--r-- 1 root root  91964 Dec  7 08:47 /tmp/harness/build/build.py.bak7
-rw-r--r-- 1 root root  84412 Dec  7 08:35 /tmp/harness/build/build.py.r6
-rw-r--r-- 1 root root  99178 Dec  7 09:28 /tmp/harness/build/build.py.r8
-rw-r--r-- 1 root root  31480 Dec  7 07:55 /tmp/harness/build/check/MOP.md
-rw-r--r-- 1 root root  25170 Dec  7 07:55 /tmp/harness/build/check/acceptance_matrix.csv
-rw-r--r-- 1 root root   5189 Dec  7 07:55 /tmp/harness/build/check/chemistry_plan.csv
-rw-r--r-- 1 root root  15550 Dec  7 07:55 /tmp/harness/build/check/constraint_register.csv
-rw-r--r-- 1 root root  15275 Dec  7 07:55 /tmp/harness/build/check/flush_plan.csv
-rw-r--r-- 1 root root  14271 Dec  7 07:55 /tmp/harness/build/check/resources.json
-rw-r--r-- 1 root root   8833 Dec  7 07:55 /tmp/harness/build/check/schedule.csv
-rw-r--r-- 1 root root  32406 Dec  7 08:09 /tmp/harness/build/chk/MOP.md
-rw-r--r-- 1 root root  35178 Dec  7 08:09 /tmp/harness/build/chk/acceptance_matrix.csv
-rw-r--r-- 1 root root   6627 Dec  7 08:09 /tm
[... 10101 bytes clipped ...]
3392 Dec  7 06:53 /tmp/harness/sources/vendor_data__VD-06_Water_Treatment_Chemicals_Quote_RevB.xlsx.txt
-rw-r--r-- 1 root root   4999 Dec  7 06:53 /tmp/harness/sources/vendor_data__VD-07_SDS_pack.pdf.txt
-rw-r--r-- 1 root root    540 Dec  7 06:53 /tmp/harness/sources/vendor_data__VD-08_Air_Cooled_Chiller_Submittal.pdf.txt
-rw-r--r-- 1 root root    519 Dec  7 06:58 /tmp/harness/status_add.txt
-rw-r--r-- 1 root root   1062 Dec  7 09:36 /tmp/harness/verify/check_chem.py
-rw-r--r-- 1 root root   3449 Dec  7 09:36 /tmp/harness/verify/check_hyd.py
-rw-r--r-- 1 root root   2007 Dec  7 09:36 /tmp/harness/verify/check_sched.py
-rw-r--r-- 1 root root   1670 Dec  7 09:36 /tmp/harness/verify/check_vol.py
-rw-r--r-- 1 root root    736 Dec  7 09:31 /tmp/harness/verify/dxftext.py
-rw-r--r-- 1 root root   3449 Dec  7 09:33 /tmp/harness/verify/hyd.py
-rw-r--r-- 1 root root  43201 Dec  7 09:30 /tmp/harness/verify/sub/MOP.md
-rw-r--r-- 1 root root  38428 Dec  7 09:30 /tmp/harness/verify/sub/acceptance_matrix.csv
-rw-r--r-- 1 root root   6627 Dec  7 09:30 /tmp/harness/verify/sub/chemistry_plan.csv
-rw-r--r-- 1 root root  21735 Dec  7 09:30 /tmp/harness/verify/sub/constraint_register.csv
-rw-r--r-- 1 root root  21904 Dec  7 09:30 /tmp/harness/verify/sub/flush_plan.csv
-rw-r--r-- 1 root root  15986 Dec  7 09:30 /tmp/harness/verify/sub/resources.json
-rw-r--r-- 1 root root   8902 Dec  7 09:30 /tmp/harness/verify/sub/schedule.csv
-rw-r--r-- 1 root root   1670 Dec  7 09:31 /tmp/harness/verify/vol.py
```

## Final message head

```text
All seven files are present and verified in the zip. Final answer below.

---

# Tull Creek Data Hall — PCW cleaning, flushing, passivation and turnover package

**Deliverable:** `/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip` (34,250 bytes, 7 files, read back and re-checked after extraction).

## 1. What was delivered

| File in the zip | Content | Size |
|---|---|---|
| `flush_plan.csv` | 52 rows = 8 circuits × (INITIAL_FLUSH, CHEM_CLEAN, DRAIN_RINSE, PASSIVATE, HOLD, FINAL_FILL) + 4 HYDRO rows (C3, C5, C6, C7) | 21.9 kB |
| `chemistry_plan.csv` | 46 rows: 16 CHEM_CLEAN (cleaner + PD-45), 12 PASSIVATE, 18 FINAL_FILL | 6.6 kB |
| `acceptance_matrix.csv` | 248 rows: TURNOVER 60, DISCHARGE 56, RINSE 48, PASSIVATION 40, CLEANING 16, FLUSH 8, STRAINER 8, HOLD 8, HYDROSTATIC 4 | 36.8 kB |
| `schedule.csv` | 100 activities, two crews, hours from mobilisation | 8.9 kB |
| `resources.json` | `skid_assignment`, `water_profile`, `discharge_profile`, `power_check`, 7 `chemical_orders`, `cost` (+ per-circuit allocation, `assumptions`) | 15.8 kB |
| `constraint_register.csv` | 75 requirement rows (C-01 … C-70 incl. C-28a, C-29b-C1…C8, C-66a/b) | 18.5 kB |
| `MOP.md` | MOP + design basis, §§1–9 | 43.0 kB |

Self-check on the emitted CSVs (placeholders in the 20 fatal numeric columns, stage-token vocabulary, skid vocabulary, water balance, velocity, rinse, cascade, discharge, daily water, crews, milestones): **0 failures**.

## 2. Method and governing documents

The project specification **Section 23 25 16 (Rev 3, IFC 2026‑07‑14)** was read first and used to decide what governs; everything else is invoked by it:

- **23 21 16 (Rev 3)** — pipe materials/roughness (CS 0.00015, galv 0.0005, copper 0.000005, hose 0.0008 ft), 300 psig rating, hydrostatic rule cl.3.3 (1.5 × 85 = 127.5 psig, ≥125 psig min, ≥120 min hold, ≤ lowest component rating).
- **01 91 13** — evidence rule (a test result counts only with the chart it cites) → C3/C5/C6/C7 re-tested; CX‑01 milestones (contractual); cl.1.7 two crews.
- **UFC 3‑230‑13 (2023)** — current water-treatment criteria: §5‑3.7 (3.28 ft/s + 4–5 ppm polymer), §5‑7.3 cleaning/passivation, Tables 5‑14/5‑15 (passivation), 6‑1/6‑2/6‑3 (programme selection), 6‑2.2.x (azole), Table 7‑3 (sampling).
- **DOE‑HDBK‑1012‑3‑92** — Darcy/Colebrook‑White, equivalent length, parallel pumps.
- **40 CFR 403** — general pretreatment prohibitions, plus **SW‑03 Rev B** local limits and **RFI‑031** (metering/enforcement at MH‑14, tanker at $168/1,000 gal, no storm/Tull Creek discharge).
- **29 CFR 1910.1200** — HazCom, discharged in MOP §8 (written programme, labels, SDS pack VD‑07 on site, training, eyewash within 10 s).
- Schedules **M‑601/M‑602/M‑603 (Rev C)**, P&IDs **M‑PID‑101…104 (Rev C)** and isometrics **M‑ISO‑201…204** for line-to-circuit assignment, volumes and static lift; **CX‑01/CX‑02/CX‑0
[... 13243 bytes clipped]
```

## Sources

- /home/ubuntu/repos/ple/runs/pleh-20261207-065044/attempt1/jobs/dev/cooling-water-flush-plan__JEujoiZ/agent/my-ple-harness.txt
- /home/ubuntu/repos/ple/runs/pleh-20261207-065044/attempt1/jobs/dev/cooling-water-flush-plan__JEujoiZ/agent/trajectory.json
- /home/ubuntu/repos/ple/runs/pleh-20261207-065044/attempt1/jobs/dev/cooling-water-flush-plan__JEujoiZ/verifier/metrics.json
- /home/ubuntu/repos/ple/runs/pleh-20261207-065044/attempt1/jobs/dev/cooling-water-flush-plan__JEujoiZ/verifier/test-stdout.txt
- /home/ubuntu/repos/ple/runs/pleh-20261207-065044/attempt1/jobs/dev/cooling-water-flush-plan__JEujoiZ/deliverables/final_message.md
- /home/ubuntu/repos/ple/runs/pleh-20261207-065044/attempt1/jobs/dev/cooling-water-flush-plan__JEujoiZ/deliverables/capture.json
- /home/ubuntu/repos/ple/runs/pleh-20261207-065044/attempt1/jobs/dev/cooling-water-flush-plan__JEujoiZ/result.json
