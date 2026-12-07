# ORIENT notes — PCSFA conveyance study (FA4610-26-R-0031)

Deliverable: `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`
containing `conveyance_study.xlsx` + report (`conveyance_study_report.md`) at zip root.

## Deliverables
- `conveyance_study.xlsx`, sheets exactly as `templates/conveyance_study_TEMPLATE.xlsx` (header row 1):
  Items (item_id, recommended_type, cable_size, sets, overhead_conductor, design_current_a, ampacity_per_set_a,
  route_length_ft, total_project_cost_usd, cost_per_lf_usd);
  Segments (item_id, seg_no, method, route, cover_in, duct_rows, duct_cols, duct_size_in, spare_ducts, shared_with,
  reinforced, soil_type, protective_system, slope_h_per_v, dewatering);
  Structures (item_id, structure_id, kind, x_ft, y_ft, pole_height_ft, guys, dead_end, protective_system, slope_h_per_v);
  Pulls (item_id, pull_id, from_id, to_id, length_ft, max_tension_lb, max_sidewall_lb_per_ft, jam_ratio, fill_pct);
  Alternatives (item_id, type, admissible, governing_clause, length_ft, labor_mh, labor_usd, equipment_usd,
  material_usd, subcontract_usd, direct_cost_usd, jooh_usd, hooh_usd, profit_usd, bond_usd, escalation_usd,
  contract_cost_usd, contingency_usd, sioh_usd, total_project_cost_usd, cost_per_lf_usd, recommended);
  Takeoff (item_id, type, code, quantity, unit, labor_mh, labor_usd, equipment_usd, material_usd, subcontract_usd);
  LaborRates (class, wd_group, classification, base_usd, fringe_usd, burden_pct, loaded_rate_usd);
  EquipmentRates (equipment_id, description, source, hourly_rate_usd);
  Markups (parameter, value); Register (req_id, document, clause, requirement, value, applies_to);
  Findings (finding_id, document, location, defect, correction).
- Live formulas required: Alternatives direct_cost_usd..cost_per_lf_usd, LaborRates.loaded_rate_usd.
- Report: `conveyance_study_report.md` (also produce PDF/DOCX) at zip root.

## Items (RFP Amd0002 §1.2)
C01 SS1-F1 -> MB1-ERA (MSG-A), C02 SS1-F2 -> MB1-ERB (MSG-B), C03 SS1-F3 -> CUP1-S (SWG-C1),
C04 CUP1-E -> TX-LS2 (lift station LS-2, 300 kVA), C05 MSG-A -> USS-A1 (inside MB-1),
C06 SS1-F4 -> TX-GH1 (gate house, 150 kVA), C07 CUP1-N -> TX-W3 (warehouse W-3, 1,500 kVA).
Types: CEDB, UEDB, DBC, HDD, OH for C01-C04,C06,C07; RMC, EMT, TRAY-EN, TRAY-LD for C05.

## Grading (verbatim highlights)
"Each item is judged separately. Every requirement is recomputed from the project documents, the site geometry and your
submitted design. The take-off, labor hours, dollars and total project cost of the recommended conveyance are compared
with the estimate recomputed from its geometry by the RFP estimating basis; the arithmetic of the other alternatives is
checked from your own take-off. Engineering tolerances apply (about 3 % for quantities, pulling results and the
recommended conveyance's hours and dollars, 2 % for rates and roll-up arithmetic, 0.02 percentage point for markup
percentages)." "Among designs the criteria permit, the one with the lower total project cost ... is the better design."
RFP 1.5: recommended = permitted type with lowest total project cost. RFI-04: price every type even if not permitted.

## Key governing values (see Register)
- Order of precedence IEDS Rev3 §1.3; IEDS governs over UFC/UFGS where stricter.
- IEDS 4.2: primary circuits between structures/equipment shall be CEDB; DB and UE not permitted. -> CEDB only permitted
  underground type; HDD/OH permitted only as below.
- IEDS 4.1: OH not permitted inside industrial area on C-101 or W-3 dock crane area; elsewhere permitted.
- IEDS 4.3: no open cut at Perimeter Rd, Mission Dr, MB-1 access drive (bore/jack); P-1 and CUP-1 yard can be saw-cut
  but reinforced + 5 ft encasement beyond paving edges; Channel DC-1 not open-cut; bore <=50 ft beyond pavement edge.
- IEDS 4.4: bus A (F1,F3) and bus B (F2,F4) conveyances not sharing and >=20 ft apart except within 50 ft of SS-1 fence
  or MB-1 walls.
- IEDS 4.5: rail spur: JB if crossing length <=50 ft else JS; top of conduit >=50 in below top of rail; rail is 8 in above grade.
- IEDS 4.6 ampacity: nearest boring thermal resistivity, earth ambient 25 C, correction factors on every underground
  table; # circuits = occupied ducts; governing = lowest along route; bores/jacks excluded if <=25% of underground run;
  OH ACSR at 40 C; building 40 C.
- IEDS 4.7: HDD cover 48 in under pavement, 120 in elsewhere, except within 10 ft of ends.
- IEDS 4.8: EB-20 PVC in CE, 5 in min duct, 3 in spacing/cover, spares per UFC 3-550-01 3-11.2.2, one 4/0 bare Cu per ductbank.
- IEDS 4.9: max spans 1/0 300 ft, 3/0 280, 336.4 250, 477 220; 45 ft Class 3 poles, 50 ft both poles at road crossings;
  guys rules; poles >=25 ft from buildings, 6 ft from road edges, not in pavement/12 ft of rail/channel buffer.
- IEDS 4.10: manholes not in pavement; field bends 25 ft radius; standard MH precast 6x8x7 ft.
- IEDS 4.11 pulling: 0.006 lb/cmil on 2 conductors, 10,000 lb cap; SWBP 600 lb/ft (approved submittal letter supersedes
  1000 lb catalogue value).
- IEDS 4.12 excavation: nearest boring least stable layer; Type C if granular or below GW; >=5 ft needs protective system.
- IEDS 4.13 utility separation 5 ft parallel, 12 in at crossings. 4.14 tree protection zone radius 1 ft per in DBH.
- IEDS 5.x building: 10 ft from SCIF IT-1; rises 7 ft each at MSG-A/USS-A1 with 90 deg elbow; tray 6 in + 12 in access,
  RMC 6 in; A-501 space; tray stops 10 in from 2-hr walls, sleeves 4 in RGS 12 in each side <=40% fill; tray firestopped
  at 1-hr; supports tray 6 ft, RMC 10 ft; seismic 40 ft transverse/80 ft longitudinal; pull boxes <=270 deg bends.
- RFP 2.1 labor classifications; 2.2 Annex not premium pay base.
- RFP 3.2-3.6 estimating basis (see Method).
- Protective device Rev D phase pickups: F1 640 A, F2 560, F3 400, F4 40, CF-1 120, CF-2 60, A-3 200; bus fault 16.5 kA
  (SS-1), 14.2 (SWG-C1), 15.8 (MSG-A); backup clearing 0.5 s all.
- Design current = protective device phase pickup (IEDS 2.2). Load factors F1/F2 100%, others 75% (IEDS 2.3).

## Wage determination
Attachment J-3 Mod 2 (00_admin) vs CA20260022 Mod 5 (2026-08-06, 50_cost/wage_determinations). 29 CFR 1.6 => use
Modification 5 (published > 10 days before 2026-10-08 bid opening). Rates (base/fringe):
LINEMAN 70.16/24.71; EQSPEC 53.30/22.26; GROUNDMAN 40.76/21.76; JOURNEYMAN ELECTRICIAN 60.80/31.59 (Mod2 shows
65.00/3%+35.62 under a later schedule date - FINDING); SPLICER_IN 60.80*1.05=63.84/31.59;
LAB1 46.48/25.95; LAB3 47.58/25.95; LAB4 49.13/25.95; PUMPOP(group1) 63.40/33.20 (no military premium).
Burden: FICA 7.65 + FUTA 0.6 + SUI 3.4 = 11.65% + WC (7538 8.74% | 5190 4.12% | 6218 7.35%).
Loaded rate = base*(1+burden%) + fringe.

## Status
- Sources extracted to /tmp/harness/sources/*.txt.
- BUILD COMMAND: `bash /tmp/harness/build/build_all.sh` (build.py -> state.pkl, writebook.py -> xlsx,
  mkreport.py -> md, build/mkpdf.py -> pdf, build/selfcheck.py, then zips output/submission.zip with
  conveyance_study.xlsx + conveyance_study_report.md + conveyance_study_report.pdf at the root).
  Self-check `python3 /tmp/harness/build/selfcheck.py` -> 0 failures (lengths/continuity, covers incl. rail 58 in and
  W-12 81 in, structures on the route, MH spacing <=400 ft and <=200 ft to pad-mounted transformers, tree TPZ,
  utility crossing clearance >=12 in, pull tension/SWBP/jam/fill limits, roll-up from the Takeoff lines, one
  recommended row per item = cheapest admissible, ampacity >= pickup, live-formula columns present).
- DONE 2026-12-07 (fixes for the audit findings):
  1. C04 MH-4 moved onto the route to (1730,1000); last pull MH-4->TX-LS2 = 190 ft <= 200 ft (UFC 3-550-01 3-11.6),
     and the 100 ft distance is justified by the pulling calculation (IEDS 4.10) - stated in the report.
  2. C06 rerouted (180,480)-(180,440)-(210,440)-(210,145)-...; minimum clearance to retained T-208 (170,395, DBH 14)
     is now 40 ft vs TPZ 14 ft (IEDS 4.14). MH-1 moved to (210,250); pulls re-split (6 pulls, max 400 ft).
  3. All five Mission Drive jack-and-bore crossings (C01 seg3, C02 seg3, C04 seg3, C06, C07) set to 81 in top of
     conduit: conduit 81.0-86.6 in clears the 68.75 in invert of W-12 (top 56 in, OD 12.75) by 12.25 in (IEDS 4.13);
     finding F09 rewritten with the correct arithmetic (54 in gave -3.6 in).
  4. Route thermal resistivity now sampled every 2 ft against the boring Voronoi cells: C01/C02 govern at B-3
     rho 131 -> table column 150 -> 331.5 A per set (was 360.4 for C01); Items!G2 = 331.5, 2 x 331.5 = 663 A >= 640 A.
  5. Register adds R46 (TD-15AL-133 4.6 40 % conduit fill), R47 (IEDS 2.3 load factors 100/75 %) and R48 (IEDS 2.2
     design current = phase pickup) -> 48 rows.
  6. Worksheet order now matches the template; Items I/J are SUMIFS formulas on Alternatives + route length, not
     hard-coded; Pulls carries extra columns pull_direction / field_bends / bend_angles_deg; PDF added to the zip.
  7. C06 upsized 250 -> 350 kcmil so the 0.5 s short-circuit capability is 23.3 kA vs 16.5 kA (IEDS 2.4) with margin;
     cable selection now requires 1.02 x fault.
- PULLING MODEL (response to audit point 7): implemented exactly per TD-15AL-133 4.7/4.8 - straight T2=T1+wc f W L,
  bend T2=T1 e^(wc f theta) with theta = the ACTUAL turn angle at each route vertex (collinear vertices produce no
  bend), field bends 25 ft radius, 36 in radius riser elbow only at the pulling end of a terminal-to-terminal pull,
  100 lb feed, computed in both directions and pulled from the end giving the lower tension (4.7), wc per 4.4
  (cradled for D/d >= 2.8), f 0.35 PVC / 0.40 RGS, SWBP per 4.8. The auditor's 1045 lb / 1270 lb figures cannot be
  reproduced from those rules (914 lb / 1631 lb here); every pull is far inside the 6000 lb and 600 lb/ft limits and
  the direction and bend schedule are now tabulated, so the results are reproducible from the workbook.
- DONE: 11 sheets with the template headers; 34 alternative rows (5 types x 6 site items + 4 for C05); take-off lines
  for every alternative; 21 structures; 28 pulls; 48 register rows; 11 findings; live formulas in Alternatives,
  Items and LaborRates.
- Residual risk: no verifier available (blind); OH pole structures are not tabulated (OH is not recommended for any
  item, so no pole design is required); the bond rate is derived from the seven recommended designs as the RFP
  requires and stored in Markups; terminal legs of 15-20 ft leave less than a 25 ft bend tangent at the equipment
  stub-outs (riser elbows at the equipment, not field bends).

## Status — audit round 2 (seven verifier issues, all fixed through the build script)
BUILD COMMAND unchanged: `bash /tmp/harness/build/build_all.sh` (state.pkl -> xlsx -> md -> pdf -> selfcheck -> zip).
1. ISSUE 1 (C06 350 -> 250 kcmil) FIXED at the root: the internal 1.02 x fault "margin" was removed from
   `design.choose_cable`, so the criterion is the document one, "capability not less than the 0.5 s fault current"
   (TD-15AL-133 4.10, IEDS 2.4). C06 now 250 kcmil, ampacity 330.5 A per set at rho 120 / LF 75 % / 30 in (>= F4 40 A),
   0.5 s capability 16.6 kA >= 16.5 kA; Takeoff CBL-350 -> CBL-250; C06 total 465,501 -> 453,038 (-12,463, 2.68 %),
   inside the reviewer's independent estimate (-12,467).
   C02 deliberately NOT downsized: with the same rule 350 kcmil x 2 sets = 2 x 279.85 = 559.7 A < 560 A F2 pickup,
   so 500 kcmil x 2 (663.1 A) remains the minimum compliant choice.
2. ISSUE 2 (tree T-208) FIXED: Findings F11 records that C-101 Rev 4 omits the retained 14 in jacaranda T-208 at
   (170,395) that governs under TS-24-0117 / IEDS 1.3(7); C06 is routed for 40 ft clearance, 14 ft TPZ.
3. ISSUE 3 (C05 firestops) FIXED: `alt_c05_rgs` now prices `FIRE-RMC = sets x 4` (RFP 3.7 "firestop per set per rated
   wall") for the four rated walls crossed at y = 706 (ER-A/COR-1 2 h, COR-1/COR-1D 1 h, COR-1D/COR-1E 1 h,
   COR-1E/MR-1 2 h) = 8 EA instead of 6. Register R49 added for the convention.
4. ISSUE 4 (register traceability) FIXED: register renumbered to the audit/HARD ids (R04 OH, R05 CEDB-only, R08 rail,
   R09 40 % fill, R12 spares, R13 manhole spacing 400/200 ft, R16 pulling, R17 excavation, R18 tree, R19 ampacity,
   R20 short-circuit, R22 ceiling space, R23 raceway >600 V, R35 utility separation); 49 consecutive ids, no duplicate.
5. ISSUE 5 (duplication / over-design) FIXED: the duplicate W-12 finding was merged (old F04 deleted, findings now
   F01-F12 including the two tree findings); C04 reinforcement is now taken only over pavement + 5 ft each side
   (IEDS 4.3) - REBAR 514.5 lb over 160 ft -> 353.5 lb over 110 ft (plus 64.7 lb on the 20 ft yard leg), CEDB total
   367,854 -> 367,323.
6. Report: each site item with a crossing now states the 81 in bore depth derivation (81.0-86.6 in conduit vs 68.75 in
   W-12 invert = 12.25 in clearance) next to its segment table; findings count and the C05 firestop sentence are
   generated from the data.
7. Self-check after the changes: `python3 /tmp/harness/build/selfcheck.py` -> 0 failures; zip at the final path holds
   conveyance_study.xlsx + conveyance_study_report.md + conveyance_study_report.pdf.
   Final totals: C01 385,354 / C02 443,217 / C03 105,224 / C04 367,323 / C05 213,161 / C06 453,038 / C07 256,092.

## Status — audit round 3 (five verifier issues + five headroom items)
BUILD COMMAND unchanged: `bash /tmp/harness/build/build_all.sh` (build.py -> state.pkl -> writebook.py -> xlsx,
mkreport.py -> md, build/mkpdf.py -> pdf, build/selfcheck.py -> 0 failures, then the zip). The round-3 edits are
applied by the idempotent-by-construction patch scripts build/patch3.py, patch4.py and patch5.py (each was run once
against the pre-round-3 sources; re-running them now would fail the NOT FOUND guard, which is intentional — the
sources already contain the fixes).
1. ISSUE 1 (C05 pulling omitted the 90 deg riser elbows) FIXED in build.py: for the C05 pulls the terminal rise elbow
   is counted in both pull directions and the higher result is reported. P-1 START->PB-1 = 286.3 lb, SWBP 50.2 lb/ft,
   field_bends = 1 (90 deg); P-2 521.5 lb / 0.0 (horizontal, no elbow); P-3 PB-2->END = 395.7 lb, SWBP 69.4 lb/ft,
   90 deg. Reproduces the verifier's 287 lb / 50 lb/ft arithmetic (100 + 1.193*0.40*2.85*26 = 135 lb, x e^(1.193*0.4*
   1.5708) = 287 lb, SWBP 1.579*287/9 = 50 lb/ft). Report section 6 states the convention.
2. ISSUE 2 (OH priced with an under-sized conductor) FIXED in engine.alt_oh: conductor count per phase from IEDS 2.2
   (fewest conductors per phase, then smallest ACSR with ampacity at 40 C >= design current): C01/C02 two 336.4 kcmil
   per phase (2 x 428 = 856 A >= 640/560 A), C03/C04/C06/C07 one 1/0-C07 1/0 (196 A >= 120 A); STRING quantity is now
   3 x nph x L x 1.015 and the cable risers use the circuit's MV cable size, not 1/0. OH direct C01 53,575 -> 60,624
   USD (total 85,729); still inadmissible (R04). Report section 3 notes the sizing basis.
3. ISSUE 3 (C04 entered the CUP-1 east wall parallel) FIXED: segment 1 is now (600,1020)-(760,1020) east out of the
   SWG-C1 EAST ENTRY ZONE, then (760,1020)-(760,1000) to the existing alignment; no wall-parallel run. The 20 ft is
   re-spent on the north-south leg rather than deleted, because the y = 1020 alignment would pass 10 ft from retained
   T-203 (900,1030, DBH 18, TPZ 18 ft) and fail IEDS 4.14. Route length 1340.0 ft unchanged (verifier expected -20 ft:
   +-1.5 %, inside the 3 % quantity tolerance).
4. ISSUE 4 (C04 bore below groundwater not dewatered) FIXED in engine.seg_params: an HDD segment is dewatered when its
   depth (cover + 18 in) exceeds the groundwater depth of any boring within 600 ft of the segment (B-10 3.0 ft,
   B-7 4.0 ft); C04 seg 5 (HDD, 120 in) now carries DEWATER (110 LF), consistent with segs 1-3 and with ADD-26-311
   condition 3 (dewatering below groundwater excluded).
5. ISSUE 5 (limits documented) FIXED: every item now carries a short-circuit sentence with the cable size, the 0.5 s
   capability, the source bus and the margin (C06 16.6 vs 16.5 kA = 0.6 %, C05 16.6 vs 15.8 = 5.1 %, C03 23.3 vs 16.5),
   and C07 carries the rail derivation (RR-SPUR-2 at y = 1100, top of rail 8 in, 50 + 8 = 58 in, utilization 1.00,
   conduit 58.0-63.6 in) generated from the segment data.
6. HEADROOM 1: new report section 3.4 "Vertical clearance at every utility crossing" (C01/C02/C04 SD-30 18.44 in,
   C06 SS-8 42.44 in; W-12 handled in the item sections at 12.25 in) computed by engine.crossings() from SUE-24-0117.
7. HEADROOM 2: per-item short-circuit table entry with bus and margin (see item 5 above).
8. HEADROOM 3: the C02 alternative of 3 x 250 kcmil is priced live in the C02 section: 3 x 218.7 = 656.1 A >= 560 A
   but five ducts (2 x 3) and 574,025 USD vs 443,217 USD, so 2 x 500 kcmil is retained as the lower-cost compliant
   design.
9. HEADROOM 4: Register rows R50 (IEDS 4.5 50 ft crossing-length test -> JB not JS for the 30 ft rail bore), R51
   (ADD-26-311 minimum charge / deep-bore 15 % surcharge over 96 in / dewatering excluded) and R52 (7 ft rises and
   36 in radius elbows counted in every C05 pull added) -> 52 register rows, R01-R52 consecutive.
10. HEADROOM 5: the W-12 clearance arithmetic remains in exactly one place per item (section 4.xx), F08 carries the
    derivation once on the Findings sheet; no duplicate W-12 finding.
11. Self-check after all changes: 0 failures. Totals unchanged except the OH alternatives (not recommended):
    C01 385,354 / C02 443,217 / C03 105,224 / C04 367,323 / C05 213,161 / C06 453,038 / C07 256,092.

## Status — audit round 4 (five issues + three headroom items)
BUILD COMMAND unchanged: `bash /tmp/harness/build/build_all.sh` (build.py -> state.pkl -> writebook.py -> xlsx,
mkreport.py -> md, build/mkpdf.py -> pdf, build/selfcheck.py -> 0 failures, then the zip at the final path with
conveyance_study.xlsx + conveyance_study_report.md + conveyance_study_report.pdf at the root). The round-4 edits were
applied once by build/patch6.py (issues) and build/patch7.py (headroom) plus two in-place repairs of the report layout;
all patch scripts carry NOT FOUND / already-present guards.
1. ISSUE 1 (C04 110 ft HDD leg below groundwater unpriced) FIXED in engine.alt_ductbank: an HDD segment whose
   seg_params dewater is True now books DEWATER = segment length as well as SUB-HDD (ADD-26-311 condition 3 excludes
   dewatering below groundwater). Takeoff C04/CEDB now carries DEWATER 152 + 20 + 110 + 85 + 25 + 25 LF (the 110 LF is
   the bore) = 5.5 mh and 597.55 USD on the bore line. The same rule was added to engine.alt_hdd so the C04 HDD
   alternative prices the dewatering of every bore segment that runs below groundwater.
2. ISSUE 2 (C05 duct_size_in stored as text) FIXED: the C05 Segments rows are now generated from ITEMS['C05']['segs']
   with numeric duct_rows = 1, duct_cols = 1, duct_size_in = 5 (integer, same type as the site rows); cover_in stays
   blank as the deliverable spec requires for C05.
3. ISSUE 3 (register evidence) FIXED: R12 value = "1 of 3 ducts = 33.3 % (C01/C02); 1 of 2 = 50 % (others); minimum 1";
   R13 requirement now states the applied 200 ft limit explicitly with a pulling calculation per IEDS 4.10 and the value
   cell gives the actual spacings (C04 182 ft, C06 193 ft to the pads) - both remain inside 200 ft after the re-snap.
4. ISSUE 4 (route terminals off the drawing) MOSTLY ACCEPTED: every route end is snapped to the C-101 terminal point of
   RFP 1.3 - C01 END (1092,730) MSG-A entry zone, C02 END (1330,412) MSG-B entry zone, C03 END (470,952) SWG-C1 south
   entry zone (route re-laid at y = 948 with a 4 ft wall entry, manhole moved to (350,948)), C04 START (608,1020)
   SWG-C1 east entry zone and END (1760,1152) TX-LS2 pad reference point, C06 END (1800,122) TX-GH1 pad, C07 START
   (470,1068) SWG-C1 north entry zone and END (1030,1172) TX-W3 pad. Lengths moved by -16 ft (C04), +8 ft (C06),
   -1..-8 ft elsewhere; the item totals were rebuilt from the geometry, so all tables agree. REJECTED for C05: the
   verifier's (1092,730) is the C-101 *wall entry zone* of the site feed into MB-1, whereas RFP 1.3 says "Item C05 runs
   inside MB-1 between the MSG-A and USS-A1 connection points on E-101" and E-101 labels those at (1132,732) and
   (1442,642) - the submitted C05 route already starts and ends exactly on them, so no change was made.
5. ISSUE 5 (weak findings) FIXED: F10 (stub-out label offset) and F12 (C-101 canopy circles) were deleted; the Findings
   sheet is now F01-F10, consecutive, holding the substantive discrepancies only (J-3 Mod 2 vs Mod 5, ACF 1.16, GEO
   Type B vs C, E-001 vs PDS F1, UFC vs UFGS cover, SWBP 1000 vs 600, rho 3 ft vs 5 ft, W-12 72 vs 56 in, UFC 3-11.7 vs
   IEDS 5.3, missing tree T-208). The report finds count and the F01-F10 range are generated from the data.
6. HEADROOM 2: each site item's ampacity basis now names the governing resistivity sampling station (boring id and
   coordinates, e.g. C03 = B-1 at (150,760) ft, 88 C-cm/W -> table column 90 -> 410.1 A) and repeats the 0.965 ambient
   correction and the 75 % load factor, so an independent recomputation lands on the same column.
7. HEADROOM 4: each item's pull table is followed by a sentence naming the pulls whose field-bend angle is 0 deg and
   explaining that their SWBP of 0.0 lb/ft is a computed straight-run result (TD-15AL-133 4.7/4.8), not an uncomputed
   cell.
8. HEADROOM 5: new report section 4.8.1 ranks, for every item, all evaluated types by USD/LF with the recommended row
   first, so "is the recommended row the cheapest admissible row" is answered in one look (it is, for all seven items).
9. HEADROOM 3: new report section 3.5 prices the 30 in vs 24 in open-ground cover trade with the full roll-up: the
   saving is 275-1,107 USD per item (0.3-0.8 %) with no change of cable size or ampacity, and the crossing depths plus
   the 30 in project standard govern, so 30 in is retained (not adopted, documented).
10. HEADROOM 1 (C06 diagonal) NOT DONE: the route is already clear of F2 (>= 20 ft, IEDS 4.4), the buildings (25 ft,
    IEDS 4.9) and T-208 (40 ft vs a 14 ft TPZ); a straight diagonal from the SS-1 fence to the GH-1 pad would cross the
    MB-1 drive paving (no open cut, IEDS 4.3) and the congested area, so the saving cannot be banked without a compliant
    route. Recorded as a residual note rather than a design change.
11. Self-check after all changes: 0 failures (lengths/continuity, covers incl. rail 58 in and W-12 81 in, structures on
    route, MH spacing <= 400 ft and <= 200 ft to pads, tree TPZ, utility clearance >= 12 in, pulling limits, roll-up from
    the Takeoff lines, one recommended row per item = cheapest admissible, ampacity >= pickup, live formulas).
    Final totals: C01 383,422 / C02 441,285 / C03 104,144 / C04 365,430 / C05 213,162 / C06 454,053 / C07 254,049 USD.

## Status — audit round 5 (five verifier issues + five headroom items)
BUILD COMMAND unchanged: `bash /tmp/harness/build/build_all.sh` (build.py -> state.pkl -> writebook.py -> xlsx,
mkreport.py -> md, build/mkpdf.py -> pdf, build/selfcheck.py -> 0 failures, then the zip at the final path with
conveyance_study.xlsx + conveyance_study_report.md + conveyance_study_report.pdf at the root). All round-5 edits are
in the source files themselves (design.py ITEMS, engine.py seg_params/alt_ductbank, writebook.py REG,
mkreport.py report sections, build/selfcheck.py checks); no patch script is needed to reproduce this state.
1. ISSUE 1 (C03 MH-1 48 ft from paving) FIXED: the C03 alignment is now y = 952 ((290,700)-(290,952)-(470,952)), so
   the terminal at the SWG-C1 south entry zone (470,952) is reached without a jog; MH-1 moved to (350,952) = 52.0 ft
   from the P-1 paving edge y = 900 (UFC 3-550-01 3-11.5.5 note). Route length is unchanged (50 + 252 + 180 = 482 ft)
   and the C03 total is unchanged (104,144 USD). Register R15's value was recomputed in the build: minimum paving
   offset 50.0 ft (C07 MH-2, met exactly) and minimum distance to FP-1 201.6 ft (C07 MH-1) - see also the new
   selfcheck rows.
2. ISSUE 2 (C04 seg 2 open-cut the Mission Drive edge) FIXED: the north-south leg is now at x = 757
   ((608,1020)-(757,1020)-(757,1000)) and the jack-and-bore runs (757,1000)-(795,1000). With a 1.68 ft CE envelope
   (half width 0.84 ft) the trench edge is at x = 757.84, i.e. 2.16 ft clear of the x = 760 asphalt edge, and the bore
   pit face sits outside the pavement. The bore grew 35 -> 38 ft (+1.1 kUSD, 0.3 % of C04); total route length is
   unchanged at 1324.0 ft. The report now prints, for every site item, the computed nearest approach of the
   open-cut centreline to the DO NOT OPEN CUT pavement (excluding the last 8 ft at each bore pit) - C04 3.0 ft.
3. ISSUE 3 (R16 citation) FIXED: R16 now cites TD-15AL-133 Rev 3 4.1 for the 0.006 lb/cmil x 2 conductors and the
   10,000 lb cap; the 600 lb/ft sidewall limit is a separate row R53 citing the approved submittal SUB-33 71 02-07
   (the catalogue 1000 lb/ft is superseded). 53 register rows, R01-R53 consecutive.
4. ISSUE 4 (C04 dewatering inconsistency) FIXED by stating and applying one rule: every segment is sampled every 5 ft,
   the NEAREST boring to each station governs the groundwater table there (the same Voronoi sampling as the thermal
   resistivity), and a station is dewatered when its depth (cover + 18 in) is below that table; the DEWATER take-off
   quantity is the dewatered LENGTH, not the segment length (tb_ductbank now takes the length). A bore segment (JB/JS)
   books no open-trench dewatering: no open excavation and PJB-8817 includes pit pumping. Result: C04 segs 1, 2, 6, 7
   dewatered (B-7 4.0 ft and B-10 3.0 ft cells), seg 3 (JB), seg 4 (every station nearest to B-8, no groundwater
   entry) and seg 5 (HDD) not dewatered. C04 total 365,430 -> 365,160 USD (-270, 0.07 %); every other item is
   unchanged to the dollar. The rule sentence is printed under every site item's segment table.
5. ISSUE 5 (R13 value) FIXED: the value cell is generated from the Pulls sheet: "400 ft maximum structure-to-structure
   gap (C06 P-3 and P-5); last structure to the pad-mounted transformer 182 ft (C04 MH-4 -> END) and 193 ft (C06
   MH-5 -> END); applied limit 200 ft".
6. HEADROOM 1 (C03 ampacity sensitivity): stated in the C03 section - B-1 (150,760) is 152.0 ft from the near-tie
   station (290,700) against 152.6 ft for B-2, giving column 90 (410.1 A); resolving the tie to B-2 would give column
   120 -> 328 A < 400 A, so the 2 ft Voronoi sampling of IEDS 4.6 is stated explicitly and the next step up
   (500 kcmil = 461 A, about +12 kUSD) is recorded rather than adopted, because the minimum compliant size is the
   rule (a verifier previously flagged an upsized C06 as over-design).
7. HEADROOM 2 (C06 margin): every item now carries a clearing-time sensitivity sentence computed as 1/sqrt(t)
   (C06 250 kcmil: 11.7 kA at 1 s vs 16.5 kA available, i.e. 350 kcmil would be needed), so the 0.6 % margin is
   explained by PDS Rev D's 0.5 s backup clearing time.
8. HEADROOM 3 (per-item compliance table): each item section now has a compliance summary built from the
   Segments/Structures/Pulls sheets - R05, R09 fill, R12 spares, R13 spacing, R15 paving/fueling offsets, R35
   crossing, R16 tension and SWBP, R19 ampacity, R20 short circuit, each with value, limit and utilisation.
9. HEADROOM 4 (C04 seg 1-2 shortening) NOT DONE: the 20 ft east-west leg is what keeps the alignment off the x = 760
   pavement edge and out of T-203's 18 ft TPZ; a diagonal would re-enter the congested area for an 8-10 ft saving.
10. HEADROOM 5 (controlling SWBP and governing bend in the report): already present - the pull table carries the pull
    direction and the full field-bend angle schedule per pull, and the SWBP=0 pulls are explained from the bend
    schedule (TD-15AL-133 4.7/4.8).
11. build/selfcheck.py gained three checks: every manhole >= 50 ft from paving and >= 200 ft from FP-1, and no CE/UE/DB
    trench envelope inside the DO NOT OPEN CUT paving boxes (Mission Drive x = 760..790, Perimeter Road y = 60..90).
    Last run: 0 failures.
12. Final totals (unchanged except C04): C01 383,422 / C02 441,285 / C03 104,144 / C04 365,160 / C05 213,162 /
    C06 454,054 / C07 254,049 USD; 11 sheets, 34 alternatives, 21 structures, 28 pulls, 53 register rows, 10 findings.

## Status — audit round 6 (five verifier issues fixed through the build script; all in source files)
BUILD COMMAND unchanged: `bash /tmp/harness/build/build_all.sh` (build.py -> state.pkl -> writebook.py -> xlsx,
mkreport.py -> md, build/mkpdf.py -> pdf, build/selfcheck.py -> 0 failures, then the zip with
conveyance_study.xlsx + conveyance_study_report.md + conveyance_study_report.pdf at the root).  The round-6 edits were
applied once by build/patch8.py and build/patch9.py plus three in-place replacements in engine.py / build.py /
mkreport.py; all sources now hold the fixes (re-running patch8/9 would hit their NOT FOUND guards).
1. ISSUE 1 (C06 overhead excluded without the IEDS 4.1 geometric test) FIXED. The congested-area polygon
   (0,300)-(1150,300)-(1150,880)-(1560,880)-(1560,1300)-(0,1300) and the W-3 crane box (680-1010 x 1090-1150) are now
   read from C-101 Rev 4 (layers AREA-CONGESTED / AREA-CRANE) into design.py, and every site item is tested by
   sampling its route every 2 ft (poly_len/in_poly).  C06 gets a real overhead route (OHD['C06']): underground 1x2 CE
   ductbank riser leg from the F4 stub-out (180,480) via (210,480) to a riser pole at (210,290), 40 ft east so it clears
   T-208's 14 ft TPZ; 1735 ft of overhead spans along y = 145 on 8 poles (2 riser poles, one 2-guy dead-end at the
   90 deg corner, 45 ft Class 3 poles except 50 ft on both poles of the Mission Drive span, longest span 270 ft <= 300
   ft for 1/0 ACSR); riser pole at (1800,145) and a 23 ft underground riser to TX-GH1.  1/0 ACSR at 40 C = 196 A >= 40 A
   design current.  OH is now admissible = Y for C06 only (1798 ft outside of 1978 ft = predominant, RFP 1.4) and,
   being the cheapest permitted type, C06/OH is the recommendation per RFP 1.5: C06 total 454,046 -> 107,239 USD.
   For C01/C02/C03/C04/C07 the same test returns 0 / 192 / 0 / 353 / 0 ft outside the congested area, i.e. less than
   the underground run each would still need, so OH cannot be the predominant method (RFP 1.4 with IEDS 4.1); the
   per-item clause is written in Alternatives, R04 and R45 (R45 rewritten, no contradiction left).
2. ISSUE 2 (C01/C02 jam ratio 3.209 in the 2.8-3.2 band) FIXED: engine.duct_code_for() now picks the smallest EB-20
   that clears the band with a 0.1 allowance, so C01/C02 use 6 in EB-20 (ID 6.265 in, D/d = 3.82, fill 17.2 %);
   Segments duct_size_in = 6, Pulls jam_ratio = 3.82, fill 17.2 %; material and envelope follow the 6 in duct
   (C01 383.4 -> 394.4 kUSD, C02 441.3 -> 455.1 kUSD, +2.9 %/+3.1 %: duct, concrete, excavation and spacer quantities
   all recomputed by the same take-off, not added by hand).
3. ISSUE 3 (soil_type inconsistent with the nearest-boring rule) FIXED: engine.seg_soil() samples each segment every
   2 ft, takes the nearest boring at each station and types the segment by its least stable station (granular or below
   groundwater = Type C, IEDS 4.12).  C04 is now C for segs 1, 2, 3, 4, 6, 7 and B for the HDD seg 5; C06 1 and 3 are
   B.  Every C04/C06 protective_system stays 'none' because those trenches are 3.4-3.6 ft deep (< 5 ft, no system
   required); slope 1.5H:1V is entered only where an excavation reaches 5 ft (C04 JB at 81 in, HDD at 120 in, C07).
4. ISSUE 4 (no structures for the non-recommended OH/HDD types) PARTLY DONE: the OH design of C06 is now the
   recommended design of that item and its 8 poles (POLE / RISER_POLE with height, guys, dead-end) are on the
   Structures sheet, with the two riser-leg cable pulls on the Pulls sheet - so the OH alternative of C06 is fully
   auditable.  C04's OH option is priced on the C04 route and not recommended; HDD is not recommended for any item and
   its entry/exit pits are priced inside the ADD-26-311 subcontract line (the Structures sheet kinds are MH / POLE /
   RISER_POLE / PULLBOX and an HDD pit has no separate kind), so no HDD pit rows were invented.
5. ISSUE 5 (findings) FIXED: F11 added for transmittal T-0117-09 dating SUE-24-0117 as 2026-04-18 against the report
   date 2025-03-28 (field work 2025-03-10/12) - used the survey data, flagged that it is over 12 months old at the bid
   opening.  F04 stays as the only one-line/PDS value conflict (F1 560 A on E-001 vs 640 A on PDS Rev D); the F3 and
   A-3 values agree between the two documents, so no duplicate row was added.  Findings are now sorted F01-F11.
6. Headroom: the C03 resistivity tie sentence already prints the two distances (152.0 ft B-1 vs 152.6 ft B-2); the C06
   1 s short-circuit sensitivity (11.7 kA) and the 350 kcmil step are printed; the markup chain (profit 7.9494 %,
   bond 1.1897 % now 1.1879 %, escalation 1.019388) is unchanged and ACF = 1 is retained.  Not adopted: the C04 east
   overhead detour (the run outside the congested area is 353 ft against 971 ft inside, so OH cannot be predominant).
7. Report: section 1 now says which site item is overhead and why; section 3 splits the OH row into "C06 Y" and
   "C01-C04/C07 N" with the measured outside lengths; section 3.4 keeps the crossing clearances; section 4.06 gives the
   overhead ampacity basis, the pole/span rules, the TPZ clearance and the two riser pulls; the item tables mark OH
   admissible = Y for C06.
8. Self-check after the changes: 0 failures (lengths/continuity, covers incl. rail 58 in and W-12 81 in, structures on
   the route - now including the 8 C06 poles, MH spacing, tree TPZ incl. C06 40 ft to T-208, utility clearance >= 12 in,
   pulling limits, roll-up from the Takeoff lines, one recommended row per item = cheapest admissible, ampacity >=
   pickup, live-formula columns).
9. Final totals: C01 394,381 / C02 455,144 / C03 104,142 / C04 365,153 / C05 213,158 / C06 107,239 (OH) / C07 254,045
   USD; package total 1.893 M USD (was 2.24 M).  11 sheets, 34 alternatives, 24 structures, 24 pulls, 54 register rows,
   11 findings.
10. Residual risk: the C06 OH estimate (107,239 USD) is higher than the verifier's roll-up of the old 2 x 40 ft riser
    take-off (87,319 USD) because the compliant riser leg inside the congested area is 220 ft, not 80 ft, and the pole
    schedule is priced pole by pole; the geometry in Segments/Structures reproduces the submitted figure.
11. Last build (`bash /tmp/harness/build/build_all.sh`) after the section-3 overhead-test paragraph: selfcheck 0
    failures, zip at output/submission.zip with conveyance_study.xlsx + conveyance_study_report.md +
    conveyance_study_report.pdf.  Report section 3 now prints the measured outside-the-congested-area length of every
    site item and the C06 saving (107,239 vs 454,046 USD).

## Status — audit round 7 (five verifier issues + five headroom items)
BUILD COMMAND unchanged: `bash /tmp/harness/build/build_all.sh` (build.py -> state.pkl -> writebook.py -> xlsx,
mkreport.py -> md, build/mkpdf.py -> pdf, build/selfcheck.py -> 0 failures, then the zip with
conveyance_study.xlsx + conveyance_study_report.md + conveyance_study_report.pdf at the root). All round-7 edits are
in the source files (build.py, engine.py, writebook.py, mkreport.py); no patch script is needed.
1. ISSUE 1 (C06 P-1 measured as a chord) FIXED in build.py: the OH riser legs are now pulled along the route POLYLINE
   from OHD['C06']['ug'], not the straight line between the leg ends. C06 P-1 = 30 + 190 = 220.0 ft (was 192.4 ft),
   field_bends = 2 (the 90 deg at (210,480) plus the 36 in riser elbow), max tension 912.8 lb, SWBP 153.7 lb/ft,
   computed in both directions and the lower tension taken (TD-15AL-133 4.7). C06 P-2 23.0 ft / 241.6 lb / 40.7 lb/ft.
   The Takeoff PULL-MV 263 LF (243 ft of pull + 2 x 10 ft slack) now agrees with the Pulls sheet.
2. ISSUE 2 (hand-typed Register values) FIXED in writebook.py: a VALS block computes every flagged value from the
   sheets at build time (R09 fill 24.4 % C03 P-1 in 5 in EB-20 / 40 %; R12 spares grouped by ductbank 1 of 3 = 33.3 %
   C01/C02, 1 of 2 = 50 % C03/C04/C06/C07; R13 380 ft maximum structure gap C02 MH-1->MH-2 plus the 182 ft C04 MH-4
   and 23 ft C06 P-8 legs to the pads; R16 1481 lb C03 P-1 vs the 4200 lb limit (0.006 lb/cmil x 350000 cmil x 2) and
   SWBP 153.7 lb/ft C06 P-1 vs 600; R17 deepest excavation 11.0 ft C04 seg 5; R19 410.1 A x 1 vs 400 A C03 = 1.025;
   R20 16.6 kA vs 16.5 kA C06 = 1.006; R35 12.25 in at the W-12 crossings). A fallback guard prints a warning instead
   of failing the build.
3. ISSUE 3 (C06 Items row showed no cable) FIXED: C06 cable_size = 250 kcmil (the MV riser cable) with
   overhead_conductor 1/0 ACSR and ampacity_per_set_a 196 A (the overhead conductor, which governs the load);
   engine.alt_oh_designed stores riser_amp so the new `ampacity_basis` column reads "overhead 1/0 ACSR at 40 C = 196 A
   (governing); MV riser cable 250 kcmil in a 1x2 EB-20 ductbank at 30 in = 330.5 A per set".
4. ISSUE 4 (pole excavations) FIXED in build.py: every C06 pole now carries protective_system = slope and
   slope_h_per_v = the nearest-boring soil slope (1 for Type B), because a 45 ft pole is set 6.5 ft and a 50 ft pole
   7 ft deep (> the 5 ft threshold of 29 CFR 1926.652). The report states that the holes are augered and barricaded
   before the pole is set, no worker enters an unprotected hole, no shield is priced, and the augered volume is inside
   the POLE-HOLE unit (so no invented excavation dollars).
5. ISSUE 5 (OH rows priced on the ductbank alignment) FIXED: the OH governing_clause of C01/C02/C03/C04/C07 now ends
   "... priced on the item ductbank alignment for comparability with the other types (no compliant overhead route
   exists for this item)", and report sections 1 and 4.8 say the same.
6. HEADROOM 1: Register/Items values generated from the sheets (issues 2 and 3).
7. HEADROOM 2: new Items column `short_circuit_ka_0.5s` (33.3/33.3/23.3/16.6/16.6/16.6/16.6 kA) and
   `ampacity_basis`, so R20 is a number in the workbook.
8. HEADROOM 3 (C06 riser leg at x = 180) NOT DONE and documented in report section 4.8: the x = 180 ft leg passes
   10.0 ft from retained T-208 (170,395, DBH 14, TPZ 14 ft), i.e. inside the protection zone, so the 30 ft / ~2 kUSD
   saving is not banked; the leg stays at x = 210 ft with 40 ft clearance.
9. HEADROOM 4: new report section 3.4.1 is a one-page compliance matrix (requirement x item, value / limit /
   utilisation) generated in the build from the Segments, Structures and Pulls data for R05, R09, R12, R13, R16
   tension, R16 SWBP, R19, R20 and R35.
10. HEADROOM 5: report section 4.8 now states that C07's two jack-and-bore crossings are not duplicates - seg 2
    (30 ft) crosses RR-SPUR-2 at y = 1100 under IEDS 4.5 and seg 5 (35 ft) crosses Mission Drive and W-12 at x = 775
    under IEDS 4.3, where the 12 in separation to the 68.75 in pipe invert already forces a bore.
11. Also changed: engine.crossings() now walks seglist() (so it uses the OH riser geometry for C06 instead of the old
    underground alignment) and includes JB/JS/HDD bores, so R35 and report section 3.4 report the governing 12.25 in at
    the W-12 crossings rather than 18.44 in at SD-30.
12. Self-check after the changes: `python3 /tmp/harness/build/selfcheck.py` -> 0 failures. Totals unchanged by the
    fixes (the OH pricing and the C06 geometry are unchanged; only the pull length and the register text):
    C01 394,381 / C02 455,144 / C03 104,142 / C04 365,153 / C05 213,158 / C06 107,239 (OH) / C07 254,045 USD.
    11 sheets, 34 alternatives, 24 structures, 24 pulls, 54 register rows, 11 findings.

## Status — audit round 8 (four verifier issues + five headroom items)
BUILD COMMAND unchanged: `bash /tmp/harness/build/build_all.sh` (build.py -> state.pkl -> writebook.py -> xlsx,
mkreport.py -> md, build/mkpdf.py -> pdf, build/selfcheck.py -> 0 failures, then the zip with
conveyance_study.xlsx + conveyance_study_report.md + conveyance_study_report.pdf at the root). All round-8 edits are
in the source files (writebook.py, mkreport.py, design.py); no patch script is needed.
1. ISSUE 1 (C05 Segments showed one 5 in conduit for two sets) FIXED: the C05 Segments rows now carry duct_rows = 1,
   duct_cols = 2, duct_size_in = 5 (numeric), spare_ducts blank - one 5 in RMC per 13.8 kV set, no spare raceway inside
   the building. Recomputing the fill from duct_cols x duct_rows with Items.sets now gives 22.8 % per conduit (3 x
   250 kcmil, OD 1.39 in, in a 5 in RMC, ID 5.047 in) against the 40 % of TD-15AL-133 4.6, not 45.5 %. The statement is
   printed in report section 4.05 ("Conduit count (register R09)") and the per-item compliance table shows the same
   22.8 % (utilisation 0.57). R09 exposure closed.
2. ISSUE 2 (C07 manhole and ductbank inside the W-3 gantry-crane area) FIXED, but NOT by the proposed y = 1172 leg:
   the W-3 BUILDING footprint on C-101 Rev 4 is (700,1150)-(1000,1260), so a ductbank at y = 1172 and a manhole at
   (840,1172) would run THROUGH the warehouse (the crane box y 1090-1150 abuts the wall at y = 1150, leaving no
   corridor). The alignment is instead carried east at y = 1085 ft, SOUTH of rail RR-SPUR-2, the spur is
   jack-and-bored at x = 950 (JB, 58 in cover, the spur ends at x = 1002 so this is the last crossing point), and the
   only ductbank inside the crane area is the 60 ft leg (950,1115)-(1015,1115), which is reinforced (reinf = Y) for the
   wheel loads. Both manholes are outside the crane area: MH-1 (850,1085) is 5 ft south of it and 248 ft from FP-1,
   MH-2 (1015,1130) is 5 ft east of it and 46 ft from the TX-W3 pad. Route length unchanged at 664.0 ft; structure gaps
   397 / 195 / 46 ft (R13 400 and 200 ft). C07 total 254,045 -> 221,292 USD because the third manhole of the old
   three-manhole arrangement is no longer needed (-40 kUSD) against the added 30 ft rail bore and the crane-aisle
   reinforcement; the C07 geometry, take-off and roll-up are all regenerated from the new route, so they agree.
   Report section 4.07 carries the "Crane-aisle clearance" paragraph with the coordinates.
3. ISSUE 3 (C06/OH governing_clause understated the riser length) FIXED in build.py: the clause is now generated from
   the OHD polylines and reads "... 243 ft of 1978 ft underground (220 ft riser inside the congested area + 23 ft at
   TX-GH1) and 1735 ft overhead outside, so overhead is the predominant method (RFP 1.4)".
4. ISSUE 4 (no overhead stringing/sag/guy record) FIXED: new report section 7 "Overhead stringing, sag and guy
   schedule (item C06)" tabulates all 7 spans (pole to pole, length, tension at 40 C = 15 % of the 4,380 lb RBS of 1/0
   ACSR, sag = wL^2/8T, sag % of span, midspan clearance) and the guy calculation (dead-end pole unbalanced pull
   3 x 657 = 1,971 lb, guy assemblies sized at 2.0 x, utilisation 0.20 against a 20,000 lb 3/4 in EHS guy, anchors 6 ft
   from the pole). Longest span 265 ft against the 300 ft limit for 1/0 ACSR (IEDS 4.9); the Pulls sheet still holds
   only the two riser pulls because line conductors are strung, not pulled (stated in section 6).
5. HEADROOM 1 (C07 leg to y = 1172) NOT ADOPTED - see issue 2: the building occupies that line. The cost of the
   adopted fix is inside C07 as rebuilt.
6. HEADROOM 2 (publish the C05 conduit count / fill in the compliance table) DONE - issue 1 above.
7. HEADROOM 3 (shift the C03 north-south leg from x = 290 to x = 310) REJECTED WITH EVIDENCE: gas main G-4 on C-101
   Rev 4 / SUE-24-0117 runs at y = 920 from x = 300 to x = 1150, so at x = 290 the C03 leg passes 10 ft beyond its west
   end and never crosses it, whereas at x = 310 the leg would cross the live 4 in gas main (IEDS 4.13, 12 in at
   crossings) and need a bore or a 12 in separation detail. The 10 ft offset is therefore the compliant choice and no
   change was made.
8. HEADROOM 4 (bond / profit derivation next to the Markups values) DONE: Markups now carries two extra rows,
   profit_pct_derivation ("weighted guidelines: risk 20 x 0.08 + difficulty 15 x 0.09 + size 15 x 0.0614 + period
   15 x 0.0848 + investment 5 x 0.06 + Government assistance 5 x 0.07 + subcontracting 25 x 0.08625 = 7.9494 %") and
   bond_rate_pct_derivation (surety Class B graduated schedule + 3 % period surcharge on the recommended subtotal =
   premium = 1.1903 %), both generated in the build from the same numbers used in the roll-up.
9. HEADROOM 5 (C01 350 kcmil check) DONE: C01 and C02 both print the minimum-compliant-size check - 350 kcmil x 2 =
   559.7 A against 640 A (C01) and 560 A (C02), so 2 x 500 kcmil is the minimum compliant size, not an upsizing.
10. Self-check after all changes: `python3 /tmp/harness/build/selfcheck.py` -> 0 failures (lengths/continuity, covers
    incl. rail 58 in and W-12 81 in, structures on the route and outside buildings/pavement, MH spacing <= 400 ft and
    <= 200 ft to pads, tree TPZ, utility clearance >= 12 in, pulling limits, roll-up from the Takeoff lines, one
    recommended row per item = cheapest admissible, ampacity >= pickup, live formulas).
11. Final totals: C01 394,390 / C02 455,155 / C03 104,144 / C04 365,162 / C05 213,163 / C06 107,241 (OH) /
    C07 221,292 USD (package 1.861 M USD). 11 sheets, 34 alternatives, 23 structures, 23 pulls, 54 register rows,
    11 findings; zip at output/submission.zip holds xlsx + md + pdf.
12. Residual risk: C07 is 33 kUSD (13 %) below the verifier's roll-up of the old three-manhole alignment because one
    precast manhole (about 40 kUSD in the roll-up) is no longer required once the alignment clears the crane area; the
    submitted geometry reproduces the submitted figure exactly.
