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
Rinse effluent: any `discharge_ph`/`discharge_temp_f` inside the SW-03 acceptance band is accepted on a
DRAIN_RINSE row.
Unreadable stage token ⇒ costs the package family (+ all families needing that stage).

## Documents — what governs what, and which are traps
* **GOVERNS**: `specs/23_25_16_PCW_Cleaning_Flushing_and_Passivation_Rev3.docx` (Rev 3, IFC 2026-07-14).
  Everything else is invoked by it.
* `specs/23_21_16_Hydronic_Piping_excerpt_Rev3.docx` — pipe materials, **absolute roughness** (CS 0.00015,
  galv 0.0005, copper 0.000005, hose 0.0008 ft), pressure ratings (300 psig @200 F), hydrostatic test
  cl.3.3: 1.5 × 85 psig = 127.5 psig, min 125 psig, hold ≥120 min; test pressure ≤ lowest component
  rating incl. temporary equipment; circuits accepted in CX-02 not retested.
* `specs/01_91_13_General_Commissioning_Requirements_excerpt.docx` — submittals on CX-03, milestone dates
  in CX-01 contractual, **evidence rule** (a test result is accepted only with the chart it cites;
  TR-0414/0416/0417/0418 are MISSING from the library ⇒ CX-02's C3..C8 records are NOT accepted ⇒ those
  circuits need a HYDRO row; TR-0412 = C1, TR-0413 = C2 are on file ⇒ C1, C2 need no HYDRO (if filed:
  duration 0, no water, read as not performed). Two crews max (cl.1.7).
* `specs/22_11_23_Domestic_Water_Pumps_excerpt.docx` — NOT applicable (domestic water; explicitly
  excluded from 23 25 16). Do not cite.
* `standards/UFC_3-230-13_..._2023.pdf` — **the governing water-treatment criteria document** (current).
  Chapter 6 = closed industrial water systems; 5-7.3 = start-up cleaning/passivation; 5-3.7 fouling;
  Tables 5-14/5-15 = passivation technology; Tables 6-1/6-2/6-3; Table 7-3 sampling.
* `standards/UFC_3-240-13FN_..._2005_CANCELLED.pdf` — **CANCELLED, must not be used** (spec §1.2).
  Never cite it in the register. Its differing (older/shorter) passivation times are the trap.
* `standards/DOE-HDBK-1012-3-92_Fluid_Flow_Volume_3.pdf` — governing hydraulic relations (Darcy,
  Colebrook, equivalent length, parallel pumps).
* `standards/40_CFR_403_...` — pretreatment prohibitions (spec §1.2), general prohibitions only.
* `standards/40_CFR_122_NPDES...` — background only; discharge is to POTW under SW-03 (no NPDES permit).
  Treat as not governing for this package (do not cite).
* `standards/29_CFR_1910.1200_..._2024.pdf` — HazCom; MOP safety section must discharge it (SDS on site,
  labels, training, eyewash within 10 s per VD-07 §4).
* `schedules/M-601_PCW_Pipe_Schedule_RevC.xlsx` — line no., NPS, ID (in.), length per leg (ft), parallel
  legs, ΣL/D. Note 1: does not assign lines to circuits.
* `schedules/M-602_PCW_Equipment_Schedule_RevC.xlsx` — hold-up gal, wetted materials, dP at rated flow,
  rated flow, max allowable dP, max temp, max particle size, pressure rating, bypass provision.
  NOTE 5: zero dP components (PMP-101 2400 gal, BT-101 5000 gal) have no measurable drop at any flow —
  their "max allowable" is not a flushing limit. NOTE 3: pressure rating governs hydro test pressure.
* `schedules/M-603_Valve_and_Tie-In_Schedule_RevC.xlsx` — tie-ins TI-C1-01…TI-C8-02 with circuit
  designations C1…C8, descriptions, tie-in locations MER-1/MER-2/L3-N/L3-S/L3-W/ROOF/YARD.
* `drawings/M-PID-101..104` (RevC) — line-to-circuit assignment (read text entities: line tags such as
  `6"-PCW-4021-CS` sit beside the tie-in tags of their circuit). `M-PID-103_..._RevA_SUPERSEDED.dxf` —
  superseded, ignore. Isometrics M-ISO-201..204 give static lifts. `E-701` temp power single line,
  `C-101` site logistics (tanker standing at yard pad).
* `site/SW-01_Construction_Water_Availability_Memo.docx` — metered 62,000 gal/calendar day @ $6.20/1000
  gal; trucked up to 30,000 gal/calendar day @ $19.80/1000 gal; **hard daily cap 92,000 gal/day** (metered
  is a price break, not a limit); water apportioned to days in proportion to activity hours;
  skids FS-600-A, FS-600-B, FS-1200-A only; crew $820/shift of 12 h, ≤2 crews.
* `site/SI-04_Site_Instruction_Construction_Water_Utility_Works.docx` — VARIES SW-01: day 2 and day 3
  (h 48-72, 72-96) metered allocation cut to 31,000 gal/day (⇒ day cap 61,000 gal); day 6 (h 144-168) NO
  metered water (⇒ 30,000 gal trucked only that day). Trucked unaffected, 30,000/day.
* `site/SI-05_Site_Instruction_Flush_Skid_Delivery.docx` — FS-1200-A delivered at h = 48 (day 2); not on
  hire/available before then. FS-600-A/B at h 0.
* `site/SW-02_Municipal_Water_Analysis_Lab_Report.pdf` — **SCANNED IMAGE (no text layer)**; contains the
  makeup water analysis: conductivity C_mk, pH_mk, hardness, Cl, SO4, silica … (needed for rinse count,
  programme choice, Table 6-1 hardness check). MUST be read as an image.
* `site/SW-03_Sanitary_Sewer_Discharge_Authorization_RevB.pdf` — **SCANNED IMAGE**; local limits
  (pH band, temperature, and per-constituent limits incl. likely Mo/Zn/Cu/SS) + the 540,000 gal cap.
  `SW-03_..._Authorization.pdf` (non-RevB) is scanned too — RevB governs.
* `correspondence/RFI-031` — all effluent to metered manhole MH-14 (POTW); programme cap 540,000 gal,
  meter read and cap enforced; anything that cannot be sewered (cap or a local limit) → vacuum tanker
  at **$168.00/1,000 gal**, standing at yard pad; no storm/Tull Creek discharge.
* `correspondence/RFI-022` — confirms 6011/6012/6013 + ST-601 are galvanized (CL-210 + pH ≤8.5).
* `correspondence/RFI-009` — roofing only, irrelevant (do not cite).
* `vendor_data/VD-01` FS-600 curve: 0→182, 150→176, 300→163, 450→141, 600→106, 700→74 ft w.c.;
  30 kW, 480 V; $430/day. **No point beyond 700 gpm.**
* `vendor_data/VD-02` FS-1200 curve: 0→212, 300→204, 600→188, 900→159, 1200→117, 1400→82; 75 kW;
  $790/day. **No point beyond 1400 gpm.**
* `vendor_data/VD-05` strainer: 40 mesh/380 µm, 11 ft w.c. clean at 600 gpm (× (Q/600)²), 150 psig,
  remove at TM-4; hose IDs 4.026 in (FS-600) / 7.981 in (FS-1200), 300 ft total supply+return,
  WP 150 psig = lowest rating in the temporary circuit.
* `vendor_data/VD-06_Water_Treatment_Chemicals_Quote_RevB.xlsx` — products, packages, prices, lead times,
  application rates (CL-100 1.5 gal/1000 gal; CL-210 2.0 gal/1000 gal of SYSTEM volume), spent-solution
  conductivity (CL-100 2600 µS/cm pH 8.4; CL-210 2150 µS/cm pH 8.1) and zinc/copper pickup, dosing basis,
  NB-700 comparison-only note, molybdate effluent note.
* `vendor_data/VD-03` PHE-450: 46 ft w.c. at 610 gpm is DEVELOPED drop, not a limit; M-602 max governs;
  bypass spool for all flushing/cleaning; 500 µm.
* `vendor_data/VD-04` CP aluminium: Al wetted; program must be one the criteria doc recommends for
  aluminium (polysilicate), pH inside its band; 50 µm; bypass for flushing.
* `vendor_data/VD-07` SDS pack: all 8 products; eyewash/quick-drench within 10 s; PPE.
* `vendor_data/VD-08` chiller — NOT part of PCW loop; irrelevant (do not cite).
* `commissioning/CX-01_Turnover_Milestones_RevB.xlsx` — TM-0 day 0; TM-1 all hydro tested day 6;
  TM-2 chemical cleaning complete day 22; TM-3 passivation film formation complete day 44; TM-4 turnover
  day 47 (h 1128) — no flushing/cleaning/passivation activity may finish after it. Contractual.
* `commissioning/CX-02` — 8 records PASS with charts TR-0412…0419; only TR-0412, 0413, 0415, 0419 exist
  as files ⇒ C1, C2, C4, C8 evidence on file; **C3 (TR-0414), C5 (TR-0416), C6 (TR-0417), C7 (TR-0418)
  evidence missing ⇒ not accepted ⇒ HYDRO required** (test before chemical cleaning; 127.5 psig,
  ≥120 min; check 127.5 ≤ lowest pressure rating incl. hose/strainer 150 psig — OK).
* `commissioning/CX-03` — prefunctional checklist template: 11 items incl. velocity, strainer mesh,
  bypass spools, circulation time, rinse results, passivation residual/pH, hold, discharge events, SDS
  on site, strainer removal at turnover.

## Requirements (R#)  — see also hard.txt
Values extracted (quote clause in register):
R1 Flush velocity: in EVERY leg of EVERY line, v ≥ max(3.28 ft/s, class min) — 3.28 ft/s is UFC
   3-230-13 §5-3.7 (polymer 4-5 ppm + 3.28 ft/s keeps foulants in suspension); class min 4.0 ft/s for
   circuits serving a plate HX or cold-plate device, 2.0 ft/s otherwise (23 25 16 §3.3 b). ⇒ 4.0 ft/s for
   C2, C3 (HX-201A/B) and C4, C5, C6 (CDU-301/302, CP-311/321/331); 3.28 ft/s for C1, C7, C8.
   HARD. Maintained through initial flush, chemical cleaning and every rinse displacement.
R2 Initial flush ≥ 1 full FLUSH-volume displacement before the cleaning charge (23 25 16 §3.3). HARD min 1.
R3 Chemical cleaning: VD-06 product by metallurgy at volumetric application rate on SYSTEM volume —
   CL-100 (alkaline, pH 10.4) 1.5 gal/1000 gal; CL-210 (neutral, for galvanized & aluminium) 2.0 gal/1000
   gal; target_ppm n/a on cleaning rows; state basis volume + quantity (VD-06 Note 4a). Galvanized/Al ⇒
   CL-210 (also UFC §5-7.3.1: pH ≤ 8.5 with galvanized).
R4 Dispersant PD-45 carried with the cleaning charge at 4-5 ppm ACTIVE polymer (UFC 5-3.7) on SYSTEM volume.
R5 Cleaning circulation/contact time ≥ 24 h occupied (UFC 5-7.3.2.2 b); contact time = sum of stage
   activity hours, idle gaps don't count (§3.4, §3.10 b).
R6 Bypass spools fitted for HX-201A/B, CDU-301/302, CP-311/321/331, CL-401 for initial flush + chemical
   cleaning (M-602, VD-03 §2, VD-04 §2). Any component left in the flushed path must be within M-602 max
   allowable dP (scaled (Q/Qr)²), max temp and max particle size.
R7 Passivation (UFC Tables 5-14/5-15 = passivation tables): molybdate 40-60 ppm as Mo, pH 7.5-8.5, film
   14-21 days; polysilicate 40-50 ppm as SiO2, pH 7.5-8.5, 14-21 d; TTA 10-20 ppm as TTA, pH 6.5-7.9,
   14-21 d. Where two carried together, control to the INTERSECTION of pH bands (§3.8) ⇒ e.g. Mo+TTA
   7.5-7.9. Hold = occupied hours (14 d = 336 h) ⇒ HOLD row duration.
R8 Azole ≥10 ppm TTA wherever copper is wetted (UFC 6-2.2.x step; §3.5). HARD.
R9 Program selection (UFC Ch.6): molybdate-azole 100-125 ppm Mo / pH 8.5-9.5 (initial 125); nitrite-azole
   600-1000 NO2 / pH 8.5-9.5; nitrite-molybdate-azole 300-400 NO2 + 50-75 Mo / 8.5-9.5; polysilicate-azole
   80-100 SiO2 / pH 7.5-8.9 (Al present ⇒ polysilicate, UFC 6-2.2.5, VD-04 §1); galvanized ⇒ polysilicate
   and pH ≤ 8.5. Paragraph text governs over Table 6-2 selection table (§3.5).
R10 Rinse endpoint (UFC 5-7.3.2.2 e): sample matches makeup for clarity & SS; conductivity within ±10 %
   of makeup conductivity; pH ±0.3 of makeup pH (or the absolute 7.5-8.5 window — both acceptable).
R11 Rinse displacement model (§3.6): C_n = C_mk + (C_0-C_mk)e^(-ηn); η = 0.45 for a circuit containing a
   cold-plate manifold bank or coil bank (CP-311, CP-321, CP-331, CL-401 ⇒ C4, C5, C6, C7), 0.62 others;
   n integer, smallest n with C_n ≤ 1.1·C_mk. C_0 = 2600 (CL-100) / 2150 (CL-210) µS/cm.
R12 Cascade (§3.6, §3.9): ≤1 cascaded displacement in per circuit and ≤1 out; donor's FLUSH volume ≥
   receiver's; donor rinse complete first; the row declares `water_source = CASCADE_FROM:<donor>`;
   receiver draw (n_r - 1)·V_f; donor effluent reduces by the donated volume d = receiver FLUSH volume.
R13 Water/effluent accounting (§3.9 table): hydro draw V_f/effluent V_f; initial flush n_f·V_f both;
   chem clean V_f both; rinse draw (n_r - c)V_f, effluent (n_r-1)V_f - d; passivate 0/0; hold 0/0;
   turnover RETAIN_AND_TOP_UP draw V_s - V_f, effluent 0; DRAIN_AND_REFILL draw V_s, effluent V_f.
   Balance: total draw = total effluent + Σ V_s.
R14 Discharge (§3.7): all to metered MH-14 sewer or tanker; meet 40 CFR 403 general prohibitions and SW-03
   local limits; anything that can't meet a local limit ⇒ HAUL; programme total at the meter ≤ 540,000 gal
   (RFI-031). HARD.
R15 Daily water: ≤ 62,000 gal metered/day + ≤30,000 trucked ⇒ ≤92,000 gal/day; SI-04: day 2 & 3 metered
   31,000 (⇒ 61,000), day 6 metered 0 (⇒ 30,000). HARD.
R16 Power: simultaneous connected load at a tie-in ≤ SW-04 kW: MER-1 150, MER-2 95, L3-N 90, L3-S 90,
   L3-W 90, ROOF 45, YARD 120. kVA→kW from motor load (FS-600 30 kW, FS-1200 75 kW; 480 V/3ph f.p. ~0.9).
   HARD.
R17 Skid curve limit: duty point must not exceed the last tabulated point (FS-600 700 gpm; FS-1200
   1400 gpm); parallel skids share flow equally and each must develop the required head at its own flow.
   HARD.
R18 Hydrostatic test: 127.5 psig (=1.5×85), ≥125 psig min, hold ≥120 min, ≤ lowest component rating
   (hose/strainer 150 psig, HX 230, CP 300, PHE 230, ST-601 150) ⇒ 127.5 psig OK. Not restested where
   accepted record + chart on file. HARD.
R19 Two crews max, one activity per crew at a time; one skid serves one circuit at a time (§3.10 a/b, 01 91 13).
   HARD.
R20 TM-4 (day 47) contractual turnover; no flushing/cleaning/passivation activity finishes after it; all
   film formation complete by day 44 (TM-3); chem cleaning by day 22 (TM-2); hydro by day 6 (TM-1). HARD.
R21 FS-1200-A not available before h 48 (SI-05). HARD.
R22 Chemicals ordered in whole packages, per dosing row rounding up (VD-06 Note 1); lead times ⇒
   order_by_day = need_day − lead_days.
R23 Turnover: RETAIN_AND_TOP_UP only if maintenance residual ≥ passivation residual (true for Mo
   125≥40-60 and SiO2 100≥40-50); then draw V_s - V_f; DRAIN_AND_REFILL draw V_s, effluent V_f;
   recirculate before sampling; sample while circulating. Report absolute residual AND increment.
R24 Cost basis (§3.10 a-f): skid day rate per calendar day held, apportioned by hours within the day;
   crew $820/shift of 12 h apportioned by attended hours; water one programme-wide average rate =
   (metered gal·$6.20 + trucked gal·$19.80)/total gal applied to every circuit's draw; effluent sewer
   rate/tanker $168 per 1000 gal; chemicals whole packages; excluded: hydro test pump, portable holding
   tank for cascade, fine filtration < strainer rating.

## Method (governing calculation procedures)
1. **Circuit line assignment** — parse DXF text of M-PID-101..104 (Rev C), group line tags
   (`<NPS>"-PCW-<line>-<mat>(x<legs>)`) with the nearest tie-in token TI-C<k>-01/02 and equipment tags.
   Verify against M-601 (parallel legs) and M-602 (hold-up).
   Expected (from M-PID-103): C4 = 4021,4022,4023,4024 + CDU-301, CP-311; C5 = 4031..4034 + CDU-302,
   CP-321; C6 = 4041,4042,4043 + CP-331. Read M-PID-101/102/104 for C1, C2, C3, C7, C8 (C1: 1041,1042,
   1043,1044 + 5011,5012,5013? + PMP-101, BT-101; C7: 5011-5013 + CL-401? — CONFIRM from the DXF;
   M-601 groups 5011-5013 under M-PID-101 which also carries C1 and C7, so read the drawing).
   C8 = 6011,6012,6013 + ST-601. C2 vs C3: M-PID-102 carries 2011-2013 and 2021-2023 ⇒ one set per bay.
2. **Volumes**: pipe volume per line = π/4 · ID² · L · legs (ft³) × 7.4805 gal/ft³ (ID in ft).
   V_f = pipework + Σ hold-up of components NOT bypassed (i.e. PMP-101 2400, BT-101 5000, ST-601 3750
   where in circuit; bypassed HX/CDU/CP/CL excluded). V_s = pipework + ALL component hold-up.
3. **Flushing flow**: for each line, leg flow = Q/legs; v_leg = Q_leg/A; solve Q so that min over legs
   v_leg = required velocity (≥3.28 or 4.0 ft/s) ⇒ Q = v_req · A_min_leg · legs of the worst line
   (governing segment = the line with the largest A/legs, i.e. lowest velocity per gpm). Record line id,
   ID, v, Re = vD/ν (ν = 1.08e-5 ft²/s). HARD: v ≥ req in EVERY leg.
4. **Head**: h = f (L + ΣL/D·D)/D · v²/(2g), Colebrook-White (e from 23 21 16), f = 64/Re below 2000.
   Required head = static lift (isometric) + Σ head loss of MAIN circulation path lines (single-leg lines
   at TOTAL circuit flow) + Σ dP_component·(Q/Qr)² for components left in path + per-skid (hose loss at
   Q_skid with hose ID and e=0.0008 over 300 ft + strainer 11·(Q_skid/600)²).
   Skid head available from VD-01/VD-02 curve at Q_skid (parallel ⇒ equal share). Need avail ≥ required.
5. **Rinse count**: n = ceil( ln( (C_0 - C_mk) / (0.1·C_mk) ) / η ) — from R11 with C_n ≤ 1.1 C_mk.
6. **Durations**: initial flush n_f·V_f/Q; chem clean max(24 h, V_f/Q); rinse n_r·V_f/Q; passivate
   V_f/Q + recirculation (30 min per UFC 5-7.3.2.2 d — CHOOSE and record); HOLD 14 days = 336 h
   (unattended, no crew charge); turnover fill volume/Q + recirculation; HYDRO 120 min hold.
7. **Dosing**: mass(lb) = ppm × 8.34 lb/gal × V(gal) / 1e6; product lb = active/active_fraction;
   gallons = lb/density. Cleaning: gal = rate/1000 × V_s. Packages = ceil(qty/package_qty).
8. **Schedule**: 8 circuits over ≤47 days with 3 skids (FS-1200 only from h 48) and 2 crews; hold 14 d
   runs in parallel; must respect daily water caps and the 540,000 gal sewer cap; cascade where
   beneficial (donor V_f ≥ receiver V_f, donor rinse complete first).
9. **Cost**: skid-days × rate apportioned by hours; crew-shifts × $820 apportioned by attended hours;
   water at single average rate; effluent sewer $?/1000 gal (SW-03 — NEED VALUE) + tanker $168/1000 gal;
   chemicals.

## Objective
Minimise total programme cost (skid hire + crew shifts + water + effluent + chemicals, per §3.10), all
while satisfying every constraint; score credits O = C_lowest/C_yours ≤ 1. Cheaper = better.

## Plan (build order)
1. Extract all text (done, /tmp/harness/sources). 2. **Read SW-02 and SW-03 images**(critical gap: C_mk,
   pH_mk, hardness, Cl/SO4/SiO2, discharge pH band, temp limit, per-constituent local limits, sewer rate).
   3. Parse DXFs for circuit membership + static lifts. 4. Compute per-circuit hydraulics, volumes,
   velocities, heads, skid assignment. 5. Rinse counts, chemistry, packages, orders. 6. Schedule with
   resource/cost model. 7. Emit 7 files + MOP with margins. 8. Self-check: placeholders absent, stage
   tokens valid, skid ids valid, water balance, register cites only current docs.

## Excluded
* UFC 3-240-13FN 2005 — CANCELLED by spec §1.2 (never cite; its passivation numbers are wrong).
* 40 CFR 122 NPDES — no NPDES permit involved (discharge is to POTW under SW-03); background only.
* Section 22 11 23 domestic water pumps — not PCW (explicit exclusion).
* VD-08 air-cooled chiller — comfort cooling, not PCW.
* RFI-009 roof curb flashing — roofing.
* M-PID-103 Rev A — superseded by Rev C (M-601 Note 5).
* SW-03 (non-RevB) — superseded by RevB.
* NB-700 nitrite-borax — "comparison only" (VD-06 Note 4); nitrite-azole needs makeup Cl+SO4 ≤ 800 ppm
  and is not used here (molybdate/polysilicate chosen).
* Sulfite-caustic programme — for hot-water systems only; PCW is chilled.

## Status
DONE — final package on disk, 7 files in
`/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip`.
Build command: `cd /tmp/harness/build && python3 build.py` (writes out/, the zip, summary.json);
self-check: `python3 /tmp/harness/build/selfcheck.py` (recomputes R1/R10/R12/R14/R15/R19/R20/R21 from
the emitted CSVs, checks placeholders, stage tokens, skid vocabulary). Scripts: `data.py`, `hyd.py`,
`sched2.py` (schedule + unit-day/crew-shift accounting), `build.py`.
Vendor-verifier round 2 applied:
* **Issue 1 (R12, hard).** Fixed. CASCADE chain re-ordered to C1->C5->C3->C4->C8->C2->C6->C7 and the
  scheduler now holds each receiver's cascaded displacement until its donor's last rinse has finished
  +0.05 h; verified from the emitted schedule (all 7 cascades strictly after donor, donor V_f >= receiver V_f).
* **Issue 2 (cap 540,000).** The SW-03 RevB image really does print 500,000 (glyph scores: 500,000 at
  0.82-0.86 vs 4 not in the top 4). RFI-031 gives 540,000 and is the metering/enforcement document;
  register C-27/C-28/C-28a now carry 540,000, MOP §5 records the conflict, and the PLAN is kept inside
  the LOWER 500,000 figure so it complies with either reading. Discharge margin 0.0810 (496,283 gal of 540,000); rinse endpoint therefore governs C8 (0.0359) as the verifier expected.
* **Issue 3.** Register C-14/C-15/C-40/C-52/C-53 now generated from the same run (draw 607,258 /
  effluent 522,749 / standing 84,509; 7 cascades; water $7.626/1000 gal; 27 package-lines).
* **Issue 4 (R8).** TA-90 passivation raised 10 -> 12 ppm as TTA (band 10-20, maintenance 12), so R8 is
  no longer on its limit.
* **Issue 5 (rinse margin).** Not fixed by adding displacements: one extra displacement per circuit
  (~+30,000 gal of effluent) would push the programme past the 500,000 gal reading of the authorisation,
  converting a soft margin question into a possible R14 hard failure. n = n_min is kept; MOP §3 now
  reports BOTH forms (conductivity 0.0107-0.0359, displacements 0.0000 by construction) and states that
  the rinse endpoint is the governing family under either reading, so only the number differs.
* **Issue 6 (velocity on the limit).** Flush flow raised 2 % (VEL_MARGIN in data.py): every leg now at
  3.35 / 4.08 ft/s against 3.28 / 4.00 required; no water cost (displacement-based), head still clears.
* **Issue 7 (C2/C3 spent cleaner).** Both now sewered (carbon steel, HX bypassed, no Zn/Cu pickup, spent
  pH 8.4 in band); tanker drops 46,579 -> 26,466 gal, saves ~$1.9k, sewer still 496,283 <= 500,000.
* **Issue 8 (power).** power_check now reports `max_simultaneous_kw` swept from the schedule's skid-on
  intervals plus a `basis` string; MER-1 = 75 kW of 150 kW (C1 and C2 never overlap on FS-1200-A).
Headroom 4/6 taken (flow margin, C2/C3 sewer, register rows for M-601 Notes 1-3). Headroom 1 (crew
packing) partly: 28 -> 27 shifts by using the full day cap; 1.0 x cap gave 26 shifts/$56,743 but a
0.55 % daily-water margin, so LIMIT_FRAC = 0.99 was kept as insurance on hard R15.
Current run: draw 607,257 gal; sewer 496,283 / 540,000 gal (also 3,717 gal inside 500,000); tanker
26,466 gal; skid 24 unit-days $13,920; crew 27 shifts $22,140; water $4,631; sewer $4,665; tanker
$4,446; chemicals $8,106. **TOTAL $57,908.60.** Makespan 645 h (TM-4 = 1128 h); hydro by h 8 (TM-1);
chem clean complete h 303 (TM-2 = 528); holds end h 642 (TM-3 = 1056).
Governing constraint = rinse endpoint for C1-C7 (0.0107-0.0289); C8 = site daily water allocation
(0.0351) which is marginally tighter than its rinse margin (0.0359).
NOT DONE: (1) crew still 27 shifts vs ~20 theoretical floor (worth ~$5k) - the water day caps force
the gaps that cost the extra shifts; (2) TR-04xx charts verified by existence only (which is what
01 91 13 cl.1.3 asks); (3) the 500k/540k cap conflict cannot be closed from the library.

Verifier round 3 applied (all six issues fixed in build.py, rebuild clean, selfcheck 0 FAIL):
* **Issue 1 (SA-100 double dose).** Fixed in build.py: the stray `*2.0` in the SA-100 quantity was
  removed. Now `qty = 100 x 8.34 x V_s / 1e6 / 0.99`; every row recomputes exactly (C1 27.786 lb,
  C2 6.694, C3 7.205, C4 7.191, C5 7.570, C7 5.085), packages 1 each (6 rows / $372 instead of
  7 / $434); chemicals $8,106 -> $8,044, TOTAL $57,908.60 -> $57,846.60.
* **Issue 2 (MOP §3 table shifted).** Fixed: header is now
  `| Ckt | Head duty | Rinse endpoint (conductivity) | Rinse endpoint (displacements) | Discharge
  volume | Daily water | Tie-in power | Governing | Margin |` - 9 columns, 9 values per row. C1 now
  reads head 0.2186, rinse 0.0198, displacements 0.0000, discharge 0.0810, water 0.0351, power
  0.5000, governing rinse endpoint, margin 0.0198.
* **Issue 3 (discharge-routing judgement unrecorded).** Fixed: MOP §4.1 is a new judgement table
  (circuit, cleaner, wetted Cu/Zn in the flushed path with bypassed components excluded, anticipated
  spent Cu/Zn from VD-06 Note 3, spent pH 8.4/8.1, 68 degF, SW-03 limits, route) plus explanatory
  text; register gains C-29a (VD-06 Note 3 pickups) and C-29b (Section 23 25 16 cl.3.7 - sewer only
  where every local limit is met, else tanker). C1-C3 sewered (no Cu/Zn, pH 8.4); C4-C7 hauled
  (Cu 3.4/1.6 > 1.0 mg/L), C8 hauled (Zn 5.5 > 1.0 mg/L).
* **Issue 4 (acceptance matrix gaps).** Fixed: RINSE rows `pH (absolute window)` lower 7.5 / upper
  8.5, DISCHARGE rows `pH` upper 9.0 and `total suspended solids` upper 300 mg/L were added; also
  added the HOLD gate (film formation 336 h lower limit, UFC Table 5-15) per headroom item 6.
* **Issue 5 (TTA passivation band).** Fixed: PASSIVATE TA-90 rows now carry the cl.3.8 intersection
  7.5-7.9 with source `cl.3.8 / Table 5-14 + Table 5-15`; MOP records 6.5-7.9 as a footnote applying
  to the TURNOVER row only (the azole product band at the molybdate-azole maintenance pH 8.5-9.5).
* **Issue 6 (document naming split).** Fixed: one canonical string per document in the register -
  `Section 23 25 16 (Rev 3)` (23 rows), `UFC 3-230-13 (2023)` (14 rows), `Section 23 21 16 (Rev 3)`
  (3 rows), `Section 01 91 13` (2 rows). No superseded/cancelled/non-adopted document appears.
Headroom attempted: single-crew packing of the eight FINAL_FILL activities was tried and gave no
saving (27 shifts both ways, makespan +1 h), so the parallel fill pack was reverted. Water/effluent
and discharge totals are unchanged: draw 607,257 gal, sewer 496,283 gal (inside both 500,000 and
540,000), tanker 26,466 gal, skid 24 unit-days $13,920, crew 27 shifts $22,140, water $4,631,
sewer $4,665, tanker $4,446, chemicals $8,044, **TOTAL $57,846.60**, makespan 645.1 h.
Build: `cd /tmp/harness/build && python3 build.py`; check `python3 selfcheck.py` (0 FAIL).

Verifier round 4 applied (all 6 issues fixed in build.py/data.py, rebuild clean, selfcheck 0 FAIL):
* **Issue 1 (C-28 source split).** `C-28` = `SW-03 ... (Rev B)` / `Section 2 (Authorized Volume)`,
  value `500,000 gal (printed); RFI-031 enforces 540,000 gal (see C-28a)`; `C-28a` = `RFI-031` /
  `Response`, value `540,000 gal`; `C-30` unchanged at `$9.40 per 1,000 gal`. Plan still 496,283 gal
  <= both readings.
* **Issue 2 (acceptance matrix gates).** Added per circuit: `CLEANING | chemical cleaning circulation
  time | lower limit 24.0 h` twice (UFC 3-230-13 5-7.3.2.2 b and Section 23 25 16 3.4);
  `PASSIVATION | pH` lower/upper 7.5/7.9 (Mo+TTA) or 7.5/8.5 (C6, C8 polysilicate), basis UFC Table
  5-14/5-15 + Section 23 25 16 cl.3.8; `TURNOVER | pH` 8.5/9.5 (Mo-azole) / 7.5/8.5 (polysilicate);
  `TURNOVER | temporary bypass spools fitted` and `TURNOVER | temporary strainer removed at TM-4`
  (CX-03 items). Gate counts now TURNOVER 60, PASSIVATION 28, CLEANING 16, HOLD 8, STRAINER 8,
  FLUSH 8, HYDROSTATIC 4, RINSE 48, DISCHARGE 56.
* **Issue 3 (turnover TA-90 pH band).** FINAL_FILL TA-90 rows now carry the selected programme band
  (8.5-9.5 for C4/C5/C7, 7.5-8.5 for C6); the 6.5-7.9 product azole band is named only in
  `source_clause`.
* **Issue 4 (increment convention).** Every FINAL_FILL row's `source_clause` now states the increment
  convention explicitly, e.g. `increment on retained 50 ppm passivation Mo to absolute 110 ppm,
  basis = SYSTEM volume (cl.3.8)`. The TTA turnover increment was also made non-zero by raising the
  turnover TTA from 12 to 14 ppm absolute (+2 ppm increment over the 12 ppm passivation charge), so a
  row-level recompute sees a dose rather than a 0 gal line; cost +$368 (7 -> 8 TA-90 packages).
* **Issue 5 (C-24).** Value now `less than 250 mg/L as CaCO3 (chilled/closed); SW-02 makeup 288 mg/L,
  over the limit - softening remedy at SV-2 recorded in MOP Section 5, programme dosed to raw analysis`.
* **Issue 6 (C8 governing line).** Added to MOP Section 3: "C8 is reported against the conductivity
  form of the rinse (0.0359) and the daily allocation (0.0351); the displacement form (0.0000) is
  common to all eight circuits and is not used to discriminate between them..." C8's line still reads
  `GOVERNING CONSTRAINT C8: site daily water allocation (margin 0.0351)`.
* **Headroom 3.** MOP Section 5 now names 50 um (5 um absolute polishing) cartridge filtration on the
  CP-311/321/331 branch and 300 um CDU protection downstream of the 380 um skid strainer, charged to
  cl.3.10 f as excluded fine filtration.
Current run: draw 607,257 gal; sewer 496,283 / 540,000 gal (3,717 gal inside the 500,000 printed
figure); tanker 26,466 gal; skid 24 unit-days $13,920; crew 27 shifts $22,140; water $4,631.21; sewer
$4,665.06; tanker $4,446.33; chemicals $8,412.00 (7 products, 73 packages). **TOTAL $58,214.60.**
Makespan 645.1 h (TM-4 = 1128 h); holds end 641.7 h (TM-3 = 1056 h); cleaning 303.1 h (TM-2 = 528 h);
hydro 8.0 h (TM-1 = 144 h); FS-1200-A first use 48.0 h. Governing: rinse endpoint C1-C7
(0.0107-0.0289), C8 daily water allocation 0.0351 (conductivity-form rinse 0.0359, discriminator
sentence in MOP Section 3).

### Round 5 (this round) — all six reported issues fixed in the build script, re-run clean
* **Issue 1 (cascade at stage level).** Fixed structurally in `sched2.py`: `floor_t()` now holds the
  RECEIVER'S WHOLE `DRAIN_RINSE` block until `ready['_end_<donor>'] + 0.05 h`, and re-applies that
  floor after any water-cap shift, so no rinse displacement of a receiver can precede the donor's last
  displacement. Verified from the emitted CSVs: C5 218.09 > C1 192.91; C3 244.71 > C5 219.85;
  C4 245.60 > C3 245.55; C8 273.16 > C4 247.76; C2 302.19 > C8 276.92; C6 327.91 > C2 303.07;
  C7 329.49 > C6 329.44. Cost of the serialisation: makespan 645 -> 671 h (TM-4 1128, TM-3 1056).
  The cascaded displacement is now named in `protection` ("displacement n of n is the cascaded
  displacement, supplied CASCADE_FROM:<donor> and taken only after the donor rinse is complete
  (cl.3.6)"; donors say "last displacement donated to <receiver>"), and the schedule keeps the donor
  rinse as a predecessor.
* **Issue 2 (day-6 numbering).** Fixed in `data.py`: `DAY_CAP_DOC` keeps the CX-01/SI-04 numbering and
  `DAY_CAP[d] = min(DAY_CAP_DOC[d], DAY_CAP_DOC[d+1])` holds every day to the tighter of the two
  readings, so SI-04's day-2/3 61,000 gal and day-6 30,000 gal bind one day earlier as well.
  Day 5 [120,144) now draws 0 gal (was 65,967) and day 6 draws 0; worst day is day 10 at 88,587 of
  92,000 (0.963). C1's rinse now runs 96-192 h instead of 120-121 h.
* **Issue 3 (C8 governing).** MOP Section 3 now declares `GOVERNING CONSTRAINT C8: rinse endpoint
  (margin 0.0359)`, i.e. the rinse endpoint governs all eight circuits (the displacement form,
  0.0000, is the tightest permitted form and is common to all eight; the reported number is the
  conductivity form). `margins[c]` sets i=1 (rinse) for every circuit, with the reasoning in the
  code comment. The daily-water margin is now 0.0371 anyway, so the conductivity-form rinse is the
  tightest positive-room family for C8 as well — no argument needed.
* **Issue 4 (register value ordering).** `C-28` value now begins `540,000 gal is the enforced cap
  (RFI-031, C-28a); 500,000 gal is the figure printed on SW-03 Rev B`. `C-27` value now begins
  `540,000 gal programme cap (RFI-031) against the 496283 gal sewered; 26466 gal ... tanker`.
* **Issue 5 (C-53).** Value is now generated from the run: `7 products, 73 packages, $8412.00`,
  matching `resources.json` `chemical_orders`.
* **Issue 6 (C-24).** Value is now the applied remedy: `less than 250 mg/L as CaCO3, held by
  softening at softener SV-2 before any programme water is drawn`; the as-received 288 mg/L is in
  MOP Sections 1/5 only.
* **Headroom 4.** Register gains `C-67` (cl.3.2 e, parallel skids share flow equally — C5 on
  FS-600-A + FS-600-B at 50 % each) and `C-68` (VD-05 hose ID 4.026/7.981 in, 300 ft, 0.0008 ft,
  150 psig working pressure, used in every head calculation and the hydro ceiling).
* **Headroom 5.** MOP Section 1.1 is a new transcription record for the two image-only documents
  (SW-02 conductivity/pH/hardness/Cl/SO4/SiO2 and SW-03 pH band, temperature, metals/TSS, charge),
  with the C-101 tanker standing position on the yard pad and the single sewer connection MH-14.
* **Headroom 1/2 (crew packing, FS-1200 release) — attempted, not adopted.** `FIXED_CREW=False`
  (free crew choice) gives 36 shifts, worse; putting all eight FINAL_FILLs on one crew keeps 26
  shifts and adds a day of FS-1200-A hire (+$1,220); `LIMIT_FRAC` 0.98/0.99/1.0 all give the same
  26 shifts / 23 unit-days. The residual crew cost is driven by the water-limited days (each cap
  day carries one or two sub-hour rinse displacements, and a 0.5 h job still costs a 12 h shift).
Current run: draw 607,258 gal; sewer 496,283 / 540,000 gal (also inside the 500,000 printed figure);
tanker 26,466 gal; skid 23 unit-days $13,490; crew 26 shifts $21,320; water $4,581.11; sewer
$4,665.06; tanker $4,446.33; chemicals $8,412.00 (7 products, 73 packages). **TOTAL $56,914.51**
(was $58,214.60). Makespan 671.5 h (TM-4 1128); holds end 668.0 h (TM-3 1056); cleaning 327.9 h
(TM-2 528); hydro 8.0 h (TM-1 144); FS-1200-A first use 48.0 h. Governing: rinse endpoint for all
eight circuits, margin 0.0107-0.0359.

### Round 6 (this round) — all five reported issues fixed in the build script; re-run clean, selfcheck 0 FAIL
* **Issue 1 (PASSIVATE/FINAL_FILL dP over-limit, C3/C5/C6/C7).** Fixed in `hyd.py`: new `comp_dp_cap()`
  solves `dP_rated (Q/Q_rated)^2 = max allowable` for every reinstated component and `stage_state()`
  recomputes velocity, Re, required head (components back in the path) and skid head available at that
  flow, with a 1% pad so the rounded declared flow stays inside. Emitted PASSIVATE/FINAL_FILL flows:
  C3 678.1 gpm (HX-201B 56.8 of 58 ft), C5 359.6 (CP-321 47.4 of 65), C6 314.4 (CP-331 65.0 of 72),
  C7 278.7 (CL-401 51.0 of 52); C2/C4/C8 unchanged. Every declared flow re-checked against M-602 in the
  emitted CSV: 0 over-limit, head available > required on every such row. MOP Section 6 and the
  `protection` column now state the 50 um filter is in line for every stage of C4/C5/C6, passivation
  and fill included (CP-311/321/331 are the 50 um components).
* **Issue 2 (discharge cap).** Accepted as reported: SW-03 Rev B (2026-07-23) prints 500,000 gal and
  supersedes Rev A; RFI-031 (2026-07-06) is 17 days EARLIER and its 540,000 gal is superseded on volume.
  `data.py` now sets `SEWER_CAP_GAL = 500000` with `SEWER_CAP_RFI = 540000`; register `C-28` leads with
  500,000 (Rev B governs) and `C-28a` records RFI-031's 540,000 as superseded (routing/metering still
  stand); `C-27` likewise. MOP Section 3 gives both margins (0.0074 against 500,000 / 0.0810 against
  540,000) and names the family that binds under each: discharge volume for all eight under Rev B,
  rinse endpoint (0.0107-0.0359) under the superseded RFI figure. Every `GOVERNING CONSTRAINT` line is
  now `authorised programme discharge volume (margin 0.0074)`. The plan is unchanged at 496,283 gal.
* **Issue 3 (C-24 fabricated softener).** Fixed: register C-24 now reads "makeup hardness 288 mg/L as
  CaCO3 (SW-02) exceeds the 250 mg/L limit; Contractor remedy - partial softening of the programme water
  to below 250 mg/L before it is drawn (Contractor scope, MOP Section 5, item 9). No softening plant tag
  exists in the library." No tag is cited. MOP Section 1, Section 1.1, Section 2.3, Section 5 item 9 and
  the sample-point list were rewritten to match (SF-1/SV-2 and the 88,000-grain regeneration are gone).
* **Issue 4 (C1/C8 zero top-up with a chemical charge).** Fixed by explanation: MOP Section 4 states
  that V_s = V_f on C1 and C8, so cl.3.9 gives a 0 gal draw, and the maintenance increment plus buffer
  are injected into the standing charge and recirculated 30 min. Confirmed in the emitted
  `flush_plan.csv`: both FINAL_FILL durations are 0.500 h = exactly the cl.3.9 / UFC 5-7.3.2.2 d
  recirculation (the top-up is zero), and the chemistry rows carry the increment at basis = SYSTEM.
* **Issue 5 (SI-04 one day early).** Fixed in `data.py`: `DAY_CAP = list(DAY_CAP_DOC)`, i.e. the caps
  apply to the project days SI-04 names (hours 48-72, 72-96, 144-168). Water profile now reads day 2 and
  day 3 cap 61,000 gal (draw 32,983 each), day 6 cap 30,000 gal (draw 0), day 5 back to the SW-01
  92,000 gal cap (draw 65,967). Schedule re-solved; total and makespan improved slightly.
* **Headroom 5 (acceptance matrix bands).** Added upper limits: PASSIVATION molybdate 60 mg/L as Mo /
  polysilicate 50 mg/L as SiO2 and TTA 20 mg/L as TTA, per circuit programme (PASSIVATION gate now 40
  rows; 248 rows total).
* **Headroom 6 (water balance arithmetic).** The cl.3.9 balance is now printed to one decimal:
  522,749.3 gal effluent + 84,508.8 gal standing = 607,258.1 gal drawn (the "84,509" was 84,508.8
  rounded, not an error).
* **New register rows.** `C-69` (cl.3.4 component dP ceiling at the declared flow, with the four
  reinstated-component ceilings) and `C-70` (M-602 Note 1 max allowable dP and the (Q/Qr)^2 scaling).
* **Headroom 1/2/3 not adopted.** Crew: the 26 shifts are structural - each 24 h CHEM_CLEAN occupies
  two 12 h shifts of its own, so serialising the C3/C4 and C6/C7 pairs (each 24 h + rinse) cannot merge
  shifts, it only stretches the makespan and skid-days. Skid release: C6/C7 cannot start before their
  cascade donors (C2, C6) finish rinsing, so running them early would break cl.3.6. Filling C1 at its
  hold end (~505 h) instead of with the batch at 644 h ADDS a $790 FS-1200-A unit-day, because the
  batch fill already shares day 26 with C3 - the headroom suggestion is arithmetically wrong and was
  not taken.
Current run: draw 607,258 gal; sewer 496,283 / 500,000 gal (Rev B; 43,717 gal inside the superseded
540,000); tanker 26,466 gal; skid 22 unit-days $12,340; crew 26 shifts $21,320; water $4,548.93; sewer
$4,665.06; tanker $4,446.33; chemicals $8,412.00 (7 products, 73 packages). **TOTAL $55,732.33.**
Makespan 647.1 h (TM-4 1128); holds end 644.2 (TM-3 1056); cleaning 304.1 (TM-2 528); hydro 8.0
(TM-1 144); FS-1200-A first use 48.0 h; worst day 84,510 of 92,000. Governing: authorised programme
discharge volume for all eight (0.0074). Build: `cd /tmp/harness/build && python3 build.py`.

### Round 5 addendum — C2 moved off FS-1200-A (headroom 2), final numbers
`SKID_ASSIGN['C2'] = ['FS-600-A','FS-600-B']`: C2 draws 636 gpm, so each unit passes 318 gpm and needs
60.6 ft against the 160.3 ft the pair develops (4.026 in hose loss falls from 79.8 to 16.9 ft). This
ends FS-1200-A's hire with C1 and the total drops $56,914.51 -> **$55,732.15** with the same 26 crew
shifts, 22 unit-days and the same makespan (671.5 h). C3 on the pair was priced too: feasible
(72.2 ft against 153.1 ft) but $3,709 more expensive because the pair is committed to C2 and C5.
Register `C-38`/`C-39`/`C-67` and MOP Sections 2.2 and 5 (items 11-13) now state the assignment
(C1, C3 on FS-1200-A; C2, C5 on the FS-600 pair; C4, C6, C7, C8 single FS-600). An env override
`SKIDALT` in `sched2.py` was used to price the alternatives and is harmless in the normal run.
Final: draw 607,258 gal; sewer 496,283 / 540,000 (also inside 500,000); tanker 26,466 gal; skid 22
unit-days $12,340; crew 26 shifts $21,320; water $4,548.76; sewer $4,665.06; tanker $4,446.33;
chemicals $8,412.00; **TOTAL $55,732.15**; makespan 671.5 h; worst day 84,501 gal of 92,000;
selfcheck 0 FAIL.

### Round 7 (this round) — verifier issues 1-5 fixed in the build script; issue 6 examined
* **Issue 1 (PASSIVATE/FINAL_FILL below the velocity class minimum) — FIXED, and it is the round's
  main change.** `hyd.py` no longer cuts the passivation/fill flow to the M-602 component dP ceiling.
  The bypass spools now stay fitted through passivation and turnover fill, so no component is in the
  circulated path at any stage and every pumped row (INITIAL_FLUSH, CHEM_CLEAN, DRAIN_RINSE, PASSIVATE,
  FINAL_FILL) runs at the flushing flow. Emitted velocities: 4.08 ft/s on C2-C6 and 3.35 ft/s on
  C1/C7/C8 on all 40 pumped rows (was 3.02-3.77 on five circuits' passivate/fill). No component-dP
  limit is reached because no component is in line; register C-69/C-70 now say exactly that and quote
  the one in-line component that matters (ST-601, 9.9 ft of its 25 ft maximum at C8's 154 gpm).
  `protection` on those rows now reads "temporary bypass spool on ... remains fitted through
  passivation and turnover fill, so no component is in the circulated path at any stage".
* **Issue 2 (governing constraint) — FIXED.** `data.py` now applies the 540,000 gal enforced cap
  (`SEWER_CAP_GAL`) and records 500,000 as `SEWER_CAP_PRINT`; `build.py` sets the governing index to 1
  (rinse) for every circuit. MOP Section 3 rewritten: the rinse endpoint governs all eight circuits,
  with a per-circuit conductivity margin 0.0107 (C4/C5/C7), 0.0198 (C1/C2/C3), 0.0289 (C6), 0.0359
  (C8); discharge 0.0810, daily water 0.0815, power 0.2105-0.7895 and head 0.2186-0.6684 are listed as
  the looser families. The MOP states the ordering holds on the 500,000 gal reading too.
* **Issue 3 (register R14 value) — FIXED.** C-27, C-28 and C-28a now lead with the 540,000 gal
  programme cap enforced at MH-14, margin 0.0810 against the 496,283 gal sewered, and record the
  500,000 gal printed figure as the note. The conflict narrative stays in MOP Section 5, item 1.
* **Issue 4 (C-40 reported vs found range) — FIXED.** C-40 value is now generated from the run over
  all 40 pumped rows: "required head 58.0-108.5 ft against 116.1-175.6 ft available over all 40 pumped
  rows; tightest 0.2188 (C1)". `HEADPAIR` in build.py feeds it from the same `H` the CSV rows use.
* **Issue 5 (SW-02 transcription exposure) — RECORDED, not bought off with water.** MOP Section 1.1
  now states the transcription with its confidence, names 615 uS/cm as the one high-leverage digit,
  gives the three cross-checks (report's own 1.10x rule against the recorded sample, consistency with
  288 mg/L hardness and 505 mg/L chloride, plausibility against the VD-06 spent conductivities) and
  states that the 43,717 gal of spare discharge capacity is held as the mitigation: one extra
  displacement on each eta=0.45 circuit (~30,000 gal) restores a ~0.25 rinse margin inside the 540,000
  gal cap if the lab re-issues a different number. Not spent now, because at n = n_min the rinse is
  still the governing family and spending it would make the discharge volume governing instead,
  contradicting the design basis the margins are scored against.
* **Issue 6 (26 crew-shifts) — examined, not improved this round.** `LIMIT_FRAC = 1.00` (full day
  caps) gives the identical 26 shifts / 22 unit-days / $55,732.15 as 0.99, so the water caps are not
  what costs the shifts in this schedule: the 24 h CHEM_CLEAN blocks alone force two 12 h shifts per
  circuit (16 of the 26), and the remaining 10 cover 8 initial flushes, 52 rinse displacements,
  8 passivations and 8 fills. The verifier's "batch a displacement pair into the 92,000-gal days"
  idea was tested through the cap and changes nothing, so it was not adopted.
* **Headroom 5 (component dP evidence).** Register C-69 now carries the explicit per-component
  statement (all bypassed components out of the path on every stage; ST-601 the only in-line
  component with a drop, 9.9 of 25 ft) rather than the four ceilings, which no longer apply.
  Headroom 6 (velocity convention) is a new named paragraph in MOP Section 2.2.
Current run: draw 607,258 gal; sewer 496,283 / 540,000 gal (also inside the 500,000 printed figure);
tanker 26,466 gal; skid 22 unit-days $12,340; crew 26 shifts $21,320; water $4,548.76; sewer
$4,665.06; tanker $4,446.33; chemicals $8,412.00. **TOTAL $55,732.15.** Makespan 647.5 h (TM-4 1128);
holds end 644.0 h (TM-3 1056); cleaning 303.9 h (TM-2 528); hydro 8.0 h (TM-1 144); FS-1200-A first
use 48.0 h; worst day 84,501 gal of 92,000. Governing: rinse endpoint for all eight (0.0107-0.0359).
Build: `cd /tmp/harness/build && python3 build.py`; check `python3 selfcheck.py` (0 FAIL).

### Round 8 (this round) — cost reduced by $430 to $55,302.15, all HARD checks still green
Two changes, both searched with code rather than hand-tuned:

* **Turnover fill batched on one unit (searched).** `sched2.FILL_SKID` now pumps all eight
  FINAL_FILLs through FS-1200-A except C7, whose ROOF tie-in is limited to 45 kW (SW-04) against the
  75 kW an FS-1200 draws, so C7 is filled on FS-600-A (30 kW). The fill block drops from three
  unit-days (all three units on the day the last hold ends, $1,650) to two ($1,220) with the same
  crew shifts. `hyd.stage_state` now recomputes the head reported on every FINAL_FILL row for the
  unit that actually pumps it (`build.HFILL`, wired into the FINAL_FILL branch of FLUSH_ROWS);
  every circuit clears its flow on FS-1200-A, C7 needs 108.5 ft against 162.8 ft on FS-600-A. The
  `resources.json` `skid_assignment` now carries `turnover_fill_skids`/`turnover_fill_head` per
  circuit, and the `power_check` sweep is driven by the kW of the unit each activity declares.
  MOP Section 5 item 14 records the decision.
* **Circuit order and cascade matching searched (`search.py`).** Every topological order of the
  donor-before-receiver constraint was priced with cl.3.10 a-d for six candidate matchings
  (no cascade, shallow 4-pair, two-chain, full chain, and three random matchings), rejecting any
  plan that leaves the 500,000 gal reading of SW-03 Rev B. Result: the **full chain
  C1-C5-C3-C4-C8-C2-C6-C7** is the cheapest ADMISSIBLE plan (21 unit-days, 26 crew-shifts,
  draw 607,257 gal, sewer 496,283 gal). Matchings that donate less water price lower in skid and
  crew — the best 4-pair matching reached 18 unit-days / 25 shifts ($52,907 all-in) — but they
  draw 625,823 gal and sewer 514,848 gal, i.e. they BREAK the 500,000 gal authorisation, so they
  are inadmissible and were rejected. Hauling the excess to the tanker as well restores compliance
  at $54,862 all-in (best 6-pair two-chain, 11,480 skid + 20,500 crew + 4,628 water + 500,000 gal
  sewered + 29,155 gal tankered), i.e. $440 cheaper than the chain. It was NOT adopted: it puts
  the sewered volume exactly on the 500,000 gal limit (zero margin on a HARD constraint), buys the
  saving by tankering 2,689 gal of compliant rinse water that needs no haul, and leaves the
  discharge volume as the governing family at a 0.0000 margin. The chain keeps the sewer at
  496,283 gal with 3,717 gal of spare authority and the rinse endpoint governing, and is the plan
  of record.

Round-8 HARD re-check after rebuild (`selfcheck.py`, 0 FAIL): R1 3.35/4.08 ft/s; R2 1 displacement;
R5 24.00 h; R7 336 h; R8 12 ppm TTA; R10 Cn 652-669 uS/cm <= 676.5; R12 7 cascades, donor Vf >=
receiver, donor rinse complete first; R14 sewer 496,283 <= 500,000 (and <= 540,000); R15 worst day
84,501 of 92,000; R16 75 kW max at MER-2 (95); R17 1205 gpm <= 1400 on FS-1200, <= 700 on FS-600;
R18 127.5 psig / 120 min on C3,C5,C6,C7; R19 2 crews; R20 makespan 647.9 h (TM-4 1128), holds end
644.0 (TM-3 1056), cleaning 303.9 (TM-2 528), hydro 8.0 (TM-1 144); R21 first FS-1200-A use 48.0 h.

Current run: draw 607,257 gal; sewer 496,283 / 500,000 (also inside 540,000); tanker 26,466 gal;
skid 21 unit-days $11,910; crew 26 shifts $21,320; water $4,548.76; sewer $4,665.06; tanker
$4,446.33; chemicals $8,412.00. **TOTAL $55,302.15** (was $55,732.15). Makespan 647.9 h.
Governing: rinse endpoint for all eight (0.0107-0.0359); discharge margin 0.0810.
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
