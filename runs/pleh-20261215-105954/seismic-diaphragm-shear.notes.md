# ORIENT notes — Building B, seismic diaphragm shears & shear wall loads

Project root: `/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind`
Deliverable: `/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip`
(see `/tmp/harness/deliverables.txt`, `/tmp/harness/hard.txt`, `/tmp/harness/normative.txt`)
Extracted text of every project/library/template document: `/tmp/harness/sources/<path with / -> __>.txt`

**STATUS: ORIENT pass only — nothing built yet.**

---

## Deliverables

One archive: `output/submission.zip`, **five files at the zip root, no enclosing folder**:

| file | template | structure |
|---|---|---|
| `design_record.json` | `templates/design_record.json` | exact key tree (see below) |
| `diaphragm_plan.dxf` | `templates/diaphragm_plan.dxf` | units = feet (`$INSUNITS` 6 in template; the drawings are 1 unit = 1 ft), layers + two plan views |
| `seismic_calculations.xlsx` | `templates/seismic_calculations.xlsx` | 6 sheets, header row 1 exactly as template |
| `constraint_register.xlsx` | `templates/constraint_register.xlsx` | 1 sheet, header `REQUIREMENT / DOCUMENT / CLAUSE / VALUE / ITEMS BOUND / HARD/SOFT` |
| `design_basis.md` | `templates/design_basis.md` | markdown, 9 numbered sections in the template |

### design_record.json keys (fill every null; keep the key names)
- `sfrs` (key of system selected), `design_format` ("LRFD" or "ASD"), `diaphragm_method` (ASCE 7-22 section, e.g. "12.10.1 and 12.10.2").
- `seismic_basis`: `sds, sd1, site_class, risk_category, sdc, ie, R, cd, omega0_collector, T_sec, cs, W_kips, V_kips, wall_trib_height_ft`.
- `as_built_piers`: `{S:[[id,start,length,kind]], N:[], W:[], E:[]}` — `kind` ∈ {"pier","spandrel"}; `start` = coordinate along the wall line from the grid origin (X for S/N walls, Y for W/E walls), ft.
- `deck_zones`: Z1…Z12 → attachment pattern (`P1`…`P5`).
- `collector_lines`: CH-S, CH-N, CH-W, CH-E, DR-S1, DR-S2, DR-N1, DR-N2, DR-W1, DR-W2, DR-E1, DR-E2, OP-1S/N/W/E, OP-2S/N/W/E → member mark (`C1`..`C4`) or `C0` for none.
- `wall_lines`: S,N,W,E → `joint_connector` (JC1/JC2/JC3 or `JC0`), `connectors_per_joint` (1–4), `base_anchor` (BA1..BA3), `wall_anchor` (WA1..WA3), `wall_anchor_spacing_ft` (4/6/8/10), `subdiaphragm_depth_ft`, `subdiaphragm_span_ft`.
- `erection_bracing`: `brace_capacity_kip`, `brace_spacing_ft` (ERC-07: 12 kip each, 20 ft max).
- `conflicts_resolved`: map of conflict key → {resolved_value, basis}.
- `reported`: `wpx_kips{X,Y}`, `fpx_kips{X,Y}`, `wpx_plf{X,Y}`, `ka{X,Y}`, `wall_force_kips{case:{S,N,W,E}}`, `diaphragm_unit_shear_plf{case:{max}}`, `parapet_transfer_plf{_what,S,N,W,E}`, `wall_anchor_force_plf{S,N,W,E}`, `ax{case}`, `governing_family{S,N,W,E}`, `installed_cost_usd`, `idealization`.

### seismic_calculations.xlsx sheets + header rows (row 1 must match template exactly)
- `WEIGHTS`: `COMPONENT | BASIS | WEIGHT (kips)`
- `BASE_SHEAR`: `PARAMETER | VALUE | SOURCE`
- `DIAPHRAGM_FORCES`: `DIRECTION | w_px (kips) | F_px/w_px | F_px (kips) | span (ft) | w_px (plf) | NOTE`
- `WALL_FORCES`: `CASE | DIR | S | N | W | E | A_x` — one row per SDC-02 §8 case (S01…S12) for every design case the criteria list.
- `PARAPET_ANCHORAGE`: `WALL | k_a | F_p (plf) | PARAPET TRANSFER (plf) | ANCHOR | SPACING (ft) | DEMAND / ANCHOR (kips) | CAPACITY (kips)`
- `CHORD_FORCES`: `LINE | MEMBER | AXIAL DEMAND (kips) | AMPLIFIED? | CAPACITY (kips)`

### diaphragm_plan.dxf
Two plan views side by side (template puts E-W at x≈0,y≈200 and N-S at x≈330,y≈200; title block text at (0,-70)).
Required layers (all present in template): `DIAPHRAGM_SHEAR, WALL_FORCE, CHORD, COLLECTOR, DECK_ZONE, GRID, TITLE`
(+ template also carries `0, Defpoints, OPENING, NOTE`).
Must show per direction: `w_px` (plf) along the building; design unit shear in each deck zone; applied shear wall load `F_x` (kips) on each of the four wall lines; chord / collector / drag strut runs with design axial forces; deck-zone boundaries with the pattern assigned to each zone; a revision block; a statement of ASD or LRFD.

### constraint_register.xlsx
Columns: REQUIREMENT | DOCUMENT | CLAUSE | VALUE | ITEMS BOUND | HARD/SOFT. One row per applied requirement. Extra correct rows do not hurt; superseded/other-building/other-load-case rows count against.

---

## Grading

Quoted from task.md:
- "Your design is re-analysed by the project's own protocol and checked against every requirement in the project documents, on design cases you are not shown as well as the ones you are."
- "Within the requirements, the cheaper installed cost of the lateral scope wins: the score rewards a design that satisfies everything at the lowest cost, and a design that violates a safety or capacity requirement keeps none of its cost credit."
- "Each design case scores 0.4·p + 0.6·[h = 1]·O, where p is the fraction of the 34 constraint families that count, h the fraction of the 21 hard families that count (a family counts when the design satisfies it and every hard requirement that governs it is in your register; [h = 1] is 1 when all 21 count, else 0), and O is a certified lower bound on the installed cost divided by your installed cost, at most 1. The score is the mean over the design cases."
- constraint_register: "scored on how many of the governing requirements you found and cited, and on whether you cited them correctly — rows whose source is a superseded document, another building or another load case count against you, while extra correct rows do not. A register that reaches fewer than **60 %** of the governing requirements loses that credit entirely. A hard requirement you never registered is treated as one you never applied."
- "The installed cost of the lateral scope shall not exceed the cap" (SDC-02 §11); PROC-114: CAPITAL CAP FOR THE LATERAL SCOPE = **USD 395,000**. "Designs that exceed the cap will not be accepted" (OBD 5.6).
- Cost quantity basis (PROC-114 note row 29): deck attachment paid on net roof area of each zone (openings deducted); chords/collectors/drag struts on the full length of the line; joint connectors = number of vertical joints inside the wall segments × connectors per joint; base tie-downs one assembly per erected panel; wall anchors on wall length ÷ anchor spacing; SFRS premium on every erected panel.
- design_basis.md must state: SFRS selected + clause + why cost-efficient; every conflict resolved; governing check per wall line; alternatives rejected; installed cost vs budget.

Implication: **register every hard requirement** and **minimise installed cost** subject to all constraints. 34 constraint families / 21 hard families in the (hidden) family list.

---

## Requirements (draft matrix — see also normative.txt)

### A. Governing documents and hierarchy
1. `SDC-02 REV 2` (2026-08-14) is the governing criteria document. It names ASCE/SEI 7-22, ACI 318-19, AISI S310, 2024 IBC (ARM 24.301.131), AHJ Lewis and Clark County Building Division MT.
2. `DAP-2 REV 1` (2026-07-31) is the analysis protocol — every design is checked against it ("a design whose own analysis differs from it will be assessed on the protocol's results").
3. `PR-07` peer review comment 7 → envelope of flexible, rigid, semi-rigid; semi-rigid uses **erected** geometry; deflections from semi-rigid. Incorporated into SDC-02 §10 and DAP-2.
4. `T-2026-118` transmittal: **90_archive documents are superseded, transmitted for record only** → SM-2019-04 (Building A), WM-2026-09 (wind memo), A-101 REV1 SUPERSEDED, GEO-2019-118 (Parcel 4B, ASCE 7-16, RC II, SDC C, Site Class C) are NOT to be cited as governing.
5. Superseded / conflicting items to record in `conflicts_resolved`:
   - **Risk Category**: A-101 cover "code-analysis block still shows Risk Category II" (schematic) vs SDC-02 §2 Risk Category III (tie to OBD 1.4, 911 emergency tenant). Take **RC III, Ie = 1.25**.
   - **Site class / hazard**: GEO-2019-118 (Site C, RC II, ASCE 7-16, SDS 0.407, SD1 0.149) vs GEO-2026-071 (Vs,100 = 905 ft/s → **Site Class D**, sup. for this parcel). USGS json for ASCE7-16 RC II Site C exists (Parcel 4B basis) — superseded. Take the **ASCE 7-22, RC III, Site Class D** USGS output: **SDS = 0.44, SD1 = 0.24, SDC D** (the RC II/Site D 7-22 output gives identical SDS/SD1 = 0.44/0.24 → the RC choice does not change the hazard, only Ie).
   - **Opening sizes**: PC-101 Rev 2 (record/detailed) vs ERL-2026-08 + RFI-041 (as-built, accepted by EOR) → use as-built (see geometry).
   - **Louver L-2**: A-101 Rev 3 / PC-101 show 12 ft at 156-168; PCS-014 ticket Rev B and ERL-2026-08 show **16 ft at 154-170**.
   - **EY-1**: 40 ft detailed (66-106) → **44 ft as-built (66-110)** (field change FC-018).
   - **D-3 / D-4 / east band**: D-3 15.5 ft (78-93.5), D-4 at 109.5 (109.5-123.5) → pier D-4/D-5 shortened to 14.5 ft.
   - **Wind vs seismic**: WM-2026-09 (superseded, record only) says wind base shear 184 kips N-S / 138 kips E-W; seismic governs. Do not cite wind as governing.
   - **Building A (SM-2019-04)**: different building — never cite.

### B. Seismic basis (SDC-02 §2, §3; USGS json)
- Risk Category III, Ie = 1.25 (ASCE 7-22 Table 1.5-2).
- Site Class D (GEO-2026-071 §4, Vs,100 = 905 ft/s).
- SDS = 0.44, SD1 = 0.24, SDC D from both SDS and SD1 (ASCE 7-22 §11.6).
- S1 = 0.13 (< 0.75 → no SDC E/F trigger, no vertical ground motion).
- Ts = 0.548, T0 = 0.11, TL = 6.

### C. SFRS selection (SDC-02 §4; UFC 3-301-01 Table 3-1 = ASCE 7-22 Table 12.2-1; RPC cat §2)
Precast shear-wall candidates (bearing wall systems, UFC Table 3-1 rows 6/7 + special precast):
- **Intermediate precast shear walls** (ACI 318-19 18.2.1.6 / TMS? notes): R=4, Ω0=2.5, Cd=4, NN(C)=NL, SDC D=40 ft, E=40 ft, F=40 ft. Height 31 ft ≤ 40 ft → permitted in SDC D.
- **Ordinary precast shear walls**: R=3, Ω0=2.5, Cd=3 — SDC D/E/F = NP → NOT permitted.
- **Special precast shear walls** (ACI 318-19 18.5.2 / ACI ITG-5.2): R=5, Ω0=2.5, Cd=5; needs JC3 (RPC-60D) connectors; premium 4120 USD/panel.
- Ω0 may be reduced by 0.5 for flexible diaphragms (UFC Table 3-1 footnote b / SDC-02 §4) → **Ω0 = 2.0** for collectors/drag struts.
- Choice must balance connection qualification vs R (SDC-02 §4 "most cost-efficient system permitted for the SDC and structural height"). Compute both intermediate (R=4, JC2 connectors 610 ea, premium 1850/panel) and special (R=5, JC3 1240 ea, premium 4120/panel) and pick cheaper total installed cost; note intermediate is also permitted in SDC D up to 40 ft height.

### D. Diaphragm design (SDC-02 §5)
- Traditional provisions **ASCE 7-22 §12.10.1 and 12.10.2** (not 12.10.3, not 12.10.4). Section 12.10 exception (precast diaphragm) does not apply — roof is steel deck.
- F_px = Cs·w_px (ASCE 7-22 Eq. 12.10-1), bounded 0.2 SDS Ie w_px ≤ F_px ≤ 0.4 SDS Ie w_px (Eq. 12.10-2, 12.10-3).
- Deck attachment per BDS-2026-DT Rev 6 Table 4 (1.5 in Type B wide rib, 20 ga, 36 in cover, span 6 ft, mechanically fastened): patterns P1..P5 with S_n = 555/790/1105/1420/1835 plf and G' = 18.0/26.5/38.0/49.0/61.0 kip/in. LRFD φ = 0.60 (→ 0.6·Sn = 333/474/663/852/1101 plf); ASD Ω = 2.55 (→ Sn/2.55 = 217.6/309.8/433.3/556.9/719.6 plf).
- Chord continuous on all four diaphragm edges **and all four sides of every roof opening** (SDC-02 §5).
- Continuous drag strut across **every wall opening 12 ft wide or wider** (SDC-02 §5) → D-1..D-5 (14,14,15.5,14,14), D-6 (14), L-1 (12), L-2 (16), L-3 (12), EY-1 (44). NOT across P-1..P-4 (4 ft) or the 12-ft L-1? L-1 is exactly 12 ft → "12 ft wide or wider" → included. (Louver openings L-1/L-2/L-3 are spandrels but still wall openings ≥12 ft.)
- Subdiaphragm L/d ≤ 4? ASCE 7-22 §12.11.2.2.1 (see below).

### E. Wall anchorage & parapet (SDC-02 §6; ASCE 7-22 §12.11.2.1; FEMA P-2192 §7.6.1 Step 1)
- F_p = 0.4 SDS k_a Ie W_p, k_a = 1.0 + L_f/100 ≤ 2.0 (flexible diaphragm), L_f per UFC 3-301-01 Figure 3-1.
- Wall tributary weight to the roof accounts for the parapet cantilever lever action: **w = w_wall · H_total²/(2·H_roof)**, FEMA P-2192-V1 §7.6.1 Step 1 (worked example: 116 psf × 33 × (33/2)/30 = 2,105 plf). For B: H_total = 31 ft (top of parapet), H_roof = 28 ft → 31²/(2×28) = **17.16 ft** tributary height → 1,716 plf at 100 psf.
- "Parapet transfer" = wall weight delivered to the roof by the wall **above the top of deck** = 3 ft × 100 psf = **300 plf** (report per wall).
- Anchors WA1 9.4 / WA2 18.6 / WA3 31.0 kip; spacings 4/6/8/10 ft; φ = 0.75 LRFD or FS 2.0 ASD.
- Continuous ties across the diaphragm; subdiaphragm length-to-depth ratio ≤ ASCE 7-22 §12.11.2.2.1 (L/d ≤ 4? verify text) — `subdiaphragm_depth_ft`/`subdiaphragm_span_ft` in the record.

### F. Walls, connections, base (SDC-02 §4, §6; RPC catalogue)
- Joint connectors: JC1 24 kip/210 kip-in, JC2 40 kip/320 kip-in, JC3 410 kip/…, 1–4 connectors per joint; φ=0.75 LRFD or FS 2.0 ASD.
- Base tie-downs BA1 44, BA2 88, BA3 168 kip; φ=0.75 LRFD or FS 2.0 ASD.
- Panel base tie-down = own base couple at internal lever arm 0.8·L_panel + coupling axial force (DAP-2 §3).
- Wall panel: 8 in solid normal weight, 100 psf, E = 57,000√f'c, f'c = 6000 psi, G = Ec/2.4, Av = 5/6 Ag, I = 0.50 Ig (cracked, ACI 318-19 Table 6.6.3.1.1(a)), axial stiffness on gross area.

### G. Load cases (SDC-02 §8) — 12 cases must be reported
S01 X +1 base – final; S02 X -1 base; S03 Y +1 base; S04 Y -1 base; S05 X +1 base 100/30; S06 Y -1 base 100/30; S07 X +1 future; S08 Y +1 future; S09 X -1 future 100/30; S10 Y -1 future 100/30; S11 X +1 erection (erection stage); S12 Y -1 erection.
- Accidental torsion ±, 5 % of plan dimension perpendicular to loading, amplified per ASCE 7-22 §12.8.4.3 when A_x computed.
- "future" mass = phase 2: two extra 8-kip RTUs (RTU-7F at 204,132; RTU-8F at 216,108) — OBD 2.2, M-601.
- "erection" = ERC-07 §3/§4: 0.5 × permanent seismic load, roof deck east of X = 180 ft not yet fastened (diaphragm does not extend there).
- 100/30 orthogonal combination: case direction + 0.30 × companion orthogonal case with same mass case, same sign of e, same stage (DAP-2 §6.4).

### H. Analysis (DAP-2 §1–6, PR-07)
- Envelope of flexible / rigid (×10^7 rigidity) / semi-rigid (Stage B as built with erected geometry), all by DAP-2.
- Stage B: plane-stress membrane on a 10 ft square grid, elements whose centroid falls inside a roof opening removed; D = diag(A′, A′, G′); A′ = 1740 kip/in; G′ per attachment pattern (BDS table); ν = 0; 2×2 Gauss.
- Chords/collectors/drag struts: 2-node bar elements, E = 29,000 ksi.
- Wall segments as springs to ground distributed over the mesh nodes the segment spans (proportionally by length).
- Wall lines perpendicular to loading resist plan rotation.
- Accidental torsion: plan moment about CM = 0.05 × plan dimension ⟂ loading × total applied force, distributed as a mass-proportional rotational force field. A_x from max and average displacements of the wall lines resisting the direction, rigid model, capped at 3.0.
- Zone design shear: largest SECTION mean of |element shear flow| along mesh lines inside the zone, both directions; a single element at a re-entrant corner is not a design shear (§6.1).
- Deflections/drift from semi-rigid; forces from the envelope.
- Stage A: cantilever panels with 3 DOF at top (u, v, q), flexibilities f_uu = h³/(3EI)+h/(GAv), f_vu = h²/(2EI), f_uu..., f_qq = h/EI, k_vv = EA/h; joint shear spring on relative slip = (v_i + q_i L_i/2) − (v_{i+1} − q_{i+1} L_{i+1}/2); joint spring = n_connectors × k_connector; roof chord ties panel tops to a common u; condense to k_seg; recover joint shears, panel base moments, axial forces.
- **Verification example VP-1 (DAP-2 Appendix A)** must be reproduced: 40 ft segment, four 10 ft panels, 8 in, h = 28 ft, f'c = 6000 psi, 3 × RPC-40 per joint (960 kip/in):
  - k_seg = **1,279.4 kip/in**
  - joint 1 shear = **0.2630 kip/kip**, joint 2 = **0.2527 kip/kip**, joint 3 = 0.2630 (symmetric)
  - base moment panel 1 = **88.91 kip-in/kip**
  - axial force panel 1 = **0.2630 kip/kip**
  - same segment with no connectors: k_seg = **769.2 kip/in**
  This is the calibration target for the Stage A code.

### I. Drift & deflection (SDC-02 §7)
- Storey drift ≤ ASCE 7-22 Table 12.12-1 for RC III "all other structures" (0.020 hsx?) applied to design storey drift (§12.8.6).
- Diaphragm deflection: permissible **4.0 in** at the top of the panel, applied to the amplified deflection Cd·δe/Ie of the top of the panel = diaphragm deflection + drift of the supporting wall line.

### J. Format (SDC-02 §9)
- LRFD or ASD consistently throughout; if ASD, seismic effects 0.7E and allowable capacities per referenced standard.

### K. Cost (SDC-02 §11; PROC-114; OBD 5.6)
- Unit rates (USD): deck P1 0.86, P2 1.14, P3 1.52, P4 1.93, P5 2.47 per sq ft; chord C1 11.4, C2 18.9, C3 36.2, C4 62.5 per lin ft; JC1 385, JC2 610, JC3 1240 each; BA1 520, BA2 910, BA3 1680 per panel; WA1 96, WA2 172, WA3 305 each; SFRS premium intermediate 1850, special 4120, ordinary 940 per panel.
- Cap: **USD 395,000**.

### L. Erection (ERC-07 §2; 29 CFR 1926.704)
- Temporary braces: min capacity **12 kip each**, max spacing **20 ft** along the wall; removed only after the roof diaphragm is fastened in that bay.
- Construction-stage seismic load = **0.5 ×** permanent (ASCE/SEI 37-14, <1 year), other parameters unchanged.
- Governing temporary condition: perimeter panels erected and braced, deck east of X = 180 ft not fastened → S11/S12.

### M. As-built geometry (ERL-2026-08 + RFI-041 + CDDC-SV-2026-041 + PCS-014)
Building 240 ft (E-W) × 180 ft (N-S); grid 1..9 at X = 0,30,…,240; A..G at Y = 0,30,…,180.
Top of roof deck +28 ft, top of parapet +31 ft. Roof D = 20 psf. Walls 8 in, 100 psf, 150 pcf.
Roof openings: **RO-1 mechanical well 60×40: X 96–156, Y 108–148**; **RO-2 skylight band 80×20: X 36–116, Y 36–56**.
Deck zones: 12 × 60×60 ft panels from grids 1/3/5/7/9 and A/C/E/G: Z1 (X0-60,Y0-60), Z2 (60-120,0-60), Z3 (120-180,0-60), Z4 (180-240,0-60), Z5..Z8 (Y 60-120), Z9..Z12 (Y 120-180). Net areas after openings: **Z1 3120, Z2 2480, Z3 3600, Z4 3600, Z5 3600, Z6 3312, Z7 3168, Z8 3600, Z9 3600, Z10 2928, Z11 2592, Z12 3600**; total **39,200 sq ft** (gross 43,200 − 4,000).
**As-built openings** (start along the wall, clear width, sill/head Z from PC-301 Rev 2):
- S wall (Y=0, X): D-1 18.0 w14 (Z 0-16) · D-2 48.0 w14 (0-16) · **D-3 78.0 w15.5** (0-16) · **D-4 109.5 w14** (0-16) · D-5 138.0 w14 (0-16) · P-1 196.0 w4 (0-8)
- N wall (Y=180, X): P-2 24.0 w4 (0-8) · L-1 60.0 w12 (**Z 14-24, spandrel**) · **L-2 154.0 w16** (Z 14-24, spandrel)
- W wall (X=0, Y): P-3 12.0 w4 (0-8) · **EY-1 66.0 w44** (Z 0-20)
- E wall (X=240, Y): D-6 72.0 w14 (0-16) · L-3 108.0 w12 (Z 14-24, spandrel) · P-4 150.0 w4 (0-8)
Openings that reach the foundation (all Z from 0) split the wall into segments; the louver openings (Z 14–24) do not split (DAP-2 §3 "spandrel": segment keeps its length, rigidities factored by the solid fraction of the height).
**Resulting as-built runs (pier/spandrel)**:
- S: [0,18] p18 · [32,48] p16 · [62,78] p16 · [93.5,109.5] p16 · [123.5,138] p14.5 · [152,196] p44 · [200,240] p40
- N: [0,24] p24 · [28,240] spandrel212 (contains L-1 60-72 and L-2 154-170)
- W: [0,12] p12 · [16,66] p50 · [110,180] p70
- E: [0,72] p72 · [86,150] spandrel64 (contains L-3 108-120) · [154,180] p26
  (COMPUTE/VERIFY these in code — they drive the whole analysis.)
Panels (PC-101 Rev 2, widths from PCS-014): S-01..S-19, N-01..N-28, W-01..W-15, E-01..E-19.
Scan: `project/40_scan/ScanB_2026-08-07_interior.ply` (points in scanner frame; 4 control spheres CP-1..CP-4 with intensity > 240 in the cloud, grid coords in CDDC-SV-2026-041 §3 / CP_control_points.csv). Only needed to confirm erected geometry — ERL-2026-08 is the record.

### N. Roof-top units (M-601 Rev 3; OBD 2.2)
Phase 1 (45 kips total): RTU-1 (108,156) 9.5 · RTU-2 (132,156) 9.5 · RTU-3 (156,132) 7.0 · RTU-4 (84,132) 7.0 · RTU-5 (192,60) 6.0 · RTU-6 (48,150) 6.0 (lb→kips).
Phase 2 (future case): RTU-7F (204,132) 8.0 · RTU-8F (216,108) 8.0.
Note the M-601 coordinates are the **panel centres** (A-101 polygons are 12×8 ft: e.g. RTU-1 polygon 102–114 × 152–160 → centre 108,156 ✔).

### O. Candidate collector/chord lines (S-201 Rev 2 schedule) — extents
CH-S Y=0 X 0→240 · CH-N Y=180 X 0→240 · CH-W X=0 Y 0→180 · CH-E X=240 Y 0→180
DR-S1 Y=0 X 0→120 · DR-S2 Y=0 X 120→240 · DR-N1 Y=180 X 0→120 · DR-N2 Y=180 X 120→240
DR-W1 X=0 Y 0→90 · DR-W2 X=0 Y 90→180 · DR-E1 X=240 Y 0→90 · DR-E2 X=240 Y 90→180
OP-1S Y=108 X 96→156 · OP-1N Y=148 X 96→156 · OP-1W X=96 Y 108→148 · OP-1E X=156 Y 108→148 (RO-1)
OP-2S Y=36 X 36→116 · OP-2N Y=56 X 36→116 · OP-2W X=36 Y 36→56 · OP-2E X=116 Y 36→56 (RO-2)
"A line left out costs nothing and carries nothing" (S-201 note 3). Chord members must exist on all 4 diaphragm edges and all 4 sides of every opening (SDC-02 §5).

---

## Method

### Seismic weight (per direction)
W = roof dead load (20 psf × net deck area = 784 kips) + RTUs in the mass case (45 kips base; +16 kips future) + wall lines **perpendicular to loading** at w = 100 psf × H²/(2H_roof) = 1716.07 plf × wall length (FEMA P-2192 §7.6.1 Step 1 form; SDC-02 §6).
- Direction X (E-W): walls perpendicular = W and E wall lines: lengths 180 ft each → 2×180×1.71607 = 617.8 kips. W_X = 784+45+617.8 = 1446.8 kips.
- Direction Y (N-S): walls perpendicular = S and N lines: 240 ft each → 2×240×1.71607 = 823.7 kips. W_Y = 784+45+823.7 = 1652.7 kips.
(Verify: which lines are "perpendicular to the direction of loading" — DAP-2 §5 uses the wall lines that take the diaphragm inertia, i.e. the ones parallel to the direction of the shear span: for X loading that is the W/E lines running N-S. Confirm by the "w_px = total − weight of the walls resisting" wording in the FEMA example: w_px = total − weight of walls resisting = 8,362 − 1,516 (transverse walls) for the transverse direction → the *resisting* walls are removed from w_px. So w_px EXCLUDES the resisting wall lines. For B, check consistency with DAP-2 §5: "the tributary weight of the wall lines perpendicular to the direction of loading" IS included in the diaphragm force... Read both carefully — FEMA's w_px excludes the walls resisting seismic forces; DAP-2 §5 includes the perpendicular wall lines. RESOLVE: DAP-2 governs the analysis → follow DAP-2, but report both and justify.)

### Base shear
Cs = SDS/(R/Ie) (Eq. 12.8-2) · Cs ≤ SD1/(T·R/Ie) (Eq. 12.8-3) · Cs ≥ 0.044 SDS Ie (≥0.01) (Eq. 12.8-5/6).
Ta = Ct·hn^x = 0.02·28^0.75 = 0.2435 s (Eq. 12.8-7, "all other systems"); alternate Ta = 0.1N = 0.1 s.
V = Cs·W.

### Vertical distribution (one storey) → F_i = V at roof; F_px = Cs·w_px (Eq. 12.10-1), bounded 0.2 SDS Ie w_px ≤ F_px ≤ 0.4 SDS Ie w_px.
With SDS=0.44, Ie=1.25: lower 0.110·w_px, upper 0.220·w_px.

### Unit shear / chords (flexible idealisation)
w = F_px / L (plf); V(x) = w·(L/2 − x); v(x) = V(x)/b_net(x); M(x) = w·x(L−x)/2; chord T/C = M/b_net.
Rigid and semi-rigid: Stage B FE model, from DAP-2.

### Wall anchorage
F_p = 0.4 SDS k_a Ie W_p per foot of wall (W_p = wall weight tributary to the roof at the roof line, + parapet transfer), k_a = 1 + L_f/100 ≤ 2.0.
Demand/anchor = F_p × spacing. Capacity = φ·Tn (LRFD) or Tn/2.0 (ASD).

### Cost
Sum over the scope with PROC-114 unit rates / quantity basis.

---

## Objective
Minimise the installed cost of the lateral scope (deck attachment + chords/collectors + joint connectors + base tie-downs + wall anchors + SFRS detailing premium) subject to all constraints; the score reward is O = certified lower bound / your installed cost (≤ 1). Hard cap USD 395,000.
The design also has to survive unseen design cases → leave margin where cheap; do not over-design (cost).

## Plan
1. `build/` python package under /tmp/harness/build: geometry (as-built openings → runs → panels), Stage A (calibrate to VP-1 first!), Stage B (10 ft grid FE mesh, membrane, springs, bar elements), loads, envelope, zone shears, chord forces, wall forces.
2. Derive w_px, F_px, V, wall forces for the 12 cases; envelope; report.
3. Optimise: pick SFRS (intermediate vs special), deck pattern per zone (cheapest that passes S_n + deflection + G'), connector count/mark, base tie-down mark, wall anchor mark + spacing, chord/collector members (cheapest that passes), subdiaphragm geometry.
4. Emit the five files from the templates; zip; `conform.py`.
5. Iterate.

## Excluded
- SM-2019-04 (Building A, 2019) — superseded/other building.
- WM-2026-09 wind memorandum — superseded, record only, wind not governing; transmitted for record.
- GEO-2019-118 Parcel 4B — superseded, other parcel, ASCE 7-16 RC II Site C.
- A-101 Rev 1 SUPERSEDED.dxf (90_archive) — superseded by A-101 Rev 3.
- USGS ASCE7-16 RC II Site C 2019 basis json — superseded (Parcel 4B basis).
- ASCE 7-22 §12.10.3 alternative diaphragm provisions, §12.10.4 — explicitly not used (SDC-02 §5).
- SDC-02 §5 note re 12.10 Exception for precast diaphragms — does not apply (steel deck).
- Section 12.8.4.3 torsional amplification — applied only if required (A_x), computed from the rigid model capped at 3.0.

## Status
ORIENT complete on first pass. Open items for the team:
1. Reproduce VP-1 exactly (k_seg = 1279.4 kip/in etc.) before anything else.
2. Read `library/FEMA_P-2192-V1` §7.2/§7.6 for the deflection/drift check and the anchorage formula wording; `UFC 3-301-01` Figure 3-1 (p.55 of the PDF, image) for the definition of L_f.
3. Read ASCE 7-22 §12.11.2.2.1 subdiaphragm L/d limit (via FEMA P-2192 Chapter 7 text).
4. Decide the spandrel rigidity factor and confirm the as-built run list.

---

## Requirement matrix index (R-numbers match /tmp/harness/hard.txt)

| R | requirement | value | source | applies to | HARD |
|---|---|---|---|---|---|
| R1 | importance factor Ie | 1.25 | SDC-02 §2 / ASCE 7-22 Table 1.5-2 | whole package | H |
| R2 | site class | D, Vs,100 = 905 ft/s | GEO-2026-071 §4 | hazard | H |
| R3 | SDS | 0.44 g | USGS 7-22 RC III Site D json | hazard | H |
| R4 | SD1 | 0.24 g | same | hazard | H |
| R5 | SDC | D | ASCE 7-22 §11.6 (both SDS, SD1) | whole package | H |
| R6 | height limit of SFRS in SDC D | hn 31 ft ≤ 40 ft (intermediate precast) | UFC 3-301-01 Table 3-1 row 6 | SFRS | H |
| R7 | Ω0 for collectors with flexible diaphragm | 2.0 (2.5 − 0.5) | UFC Table 3-1 fn b; SDC-02 §4 | collectors/drag struts | H |
| R8 | zone design unit shear ≤ capacity | φSn = 0.60·Sn LRFD / Sn/2.55 ASD | BDS-2026-DT Rev6 Table 4, AISI S310 | each of Z1..Z12 | H |
| R9 | F_px bounds | 0.110–0.220 w_px | ASCE 7-22 Eq. 12.10-2/3 | diaphragm each direction | H |
| R10 | continuous chords | 4 edges + 4 sides of every roof opening | SDC-02 §5 | CH-*, OP-* lines | H |
| R11 | continuous drag strut across openings ≥ 12 ft | D-1..D-6, L-1..L-3, EY-1 | SDC-02 §5 | DR-* lines | H |
| R12 | chord axial demand ≤ member capacity | C1..C4 | PROC-114 rates / design check | chords | H |
| R13 | collector/drag strut amplified by Ω0 = 2.0 | ≤ member capacity | SDC-02 §5, ASCE 7-22 12.10.2.1 | collectors | H |
| R14 | joint connector shear ≤ φVn / Vn÷2.0 | 0.75·Vn LRFD or Vn/2.0 ASD | RPC-CAT-2026 §2 | each joint, each wall line | H |
| R15 | connectors per joint | 1 to 4 | RPC-CAT-2026 §2 | joints | H |
| R16 | base tie-down tension ≤ φTn / Tn÷2.0 | 0.75·Tn or Tn/2.0 | RPC-CAT-2026 §5 | each panel | H |
| R17 | wall anchor tension ≤ φTn / Tn÷2.0 | 0.75·Tn or Tn/2.0 | RPC-CAT-2026 §7 | each anchor | H |
| R18 | F_p ≥ 0.4 SDS k_a Ie W_p | 0.220·k_a·W_p kip/ft | ASCE 7-22 §12.11.2.1; SDC-02 §6 | each wall | H |
| R19 | k_a = 1 + L_f/100 ≤ 2.0 | 2.0 (L_f = 180 ft N-S, 240 ft E-W) | ASCE 7-22 §12.11.2.1; UFC Fig 3-1 (p.55: L_f = diaphragm span perpendicular to the anchored wall) | each wall | H |
| R20 | subdiaphragm L/d ≤ 4 | ASCE 7-22 §12.11.2.2.1 | subdiaphragm | H |
| R21 | diaphragm deflection ≤ 4.0 in | at top of panel, amplified Cd·δe/Ie | SDC-02 §7 | diaphragm | H |
| R22 | storey drift ≤ 0.020 hsx | Table 12.12-1 RC III | SDC-02 §7 | walls | H |
| R23 | installed cost ≤ cap | USD 395,000 | PROC-114; SDC-02 §11; OBD 5.6 | whole scope | H |
| R24 | brace capacity ≥ 12 kip each | ERC-07 §2 | erection | H |
| R25 | brace spacing ≤ 20 ft | ERC-07 §2 | erection | H |
| R26 | construction-stage seismic = 0.5 × permanent | ERC-07 §3 | S11/S12 | H |
| R27 | envelope flexible/rigid/semi-rigid | DAP-2 §6.3 | all forces | H |
| R28 | accidental e = 5 % of ⟂ plan dimension, ± | SDC-02 §8 | all cases | H |
| R29 | A_x ≤ 3.0 | DAP-2 §5 | torsional amp | H |
| R30 | as-built geometry | ERL-2026-08 + RFI-041 | walls/panels | H |
| R31 | 12 cases S01..S12 reported | SDC-02 §8 | WALL_FORCES | H |
| R32 | 100/30 orthogonal | SDC-02 §8, DAP-2 §6.4 | S05,S06,S09,S10 | H |
| R33 | phase-2 RTUs 2 × 8 kip | M-601 Rev3; OBD 2.2 | future mass | H |
| R34 | erection deck missing east of X=180 | ERC-07 §4 | S11,S12 | H |
| R35 | ASCE 7-22 §12.10.1 & 12.10.2 only | SDC-02 §5 | diaphragm method | H |
| R36 | LRFD or ASD consistently | SDC-02 §9 | whole package | H |
| R37 | wall trib weight incl. lever action | 1716 plf = 100×(31²/(2×28)) | SDC-02 §6; FEMA P-2192 §7.6.1 Step 1 | each wall | H |
| R38 | parapet transfer 300 plf | SDC-02 §6; PC-301 | each wall | H |
| R39 | base couple at 0.8·L_panel + coupling axial | DAP-2 §3 | each panel | H |
| R40 | cracked I = 0.50 Ig | DAP-2 §3; ACI 318-19 Table 6.6.3.1.1(a) | Stage A | H |
| R41 | VP-1 k_seg = 1279.4 kip/in | DAP-2 App. A | Stage A verification | H |
| R42 | VP-1 isolated k_seg = 769.2 kip/in | DAP-2 App. A | Stage A verification | H |
| R43 | G′ = 18.0/26.5/38.0/49.0/61.0 kip/in (P1..P5) | BDS Table 4 | Stage B | H |
| R44 | A′ = 1740 kip/in | DAP-2 §4 | Stage B | H |
| R45 | 10 ft mesh, opening elements removed by centroid | DAP-2 §4 | Stage B | H |
| R46 | zone shear = largest section mean (re-entrant single element excluded) | DAP-2 §6.1 | zones | H |
| R47 | SFRS most cost-efficient permitted, state R, Ω0, Cd + clause | SDC-02 §4 | SFRS | H |
| R48 | 90_archive superseded, record only | T-2026-118 | citations | H |
| R49 | Risk Category III | SDC-02 §2; OBD 1.4 | basis | H |
| R50 | f′c = 6000 psi, E = 57000√f′c | DAP-2 §3 | Stage A | S |
| R51 | roof D 20 psf; wall 100 psf (150 pcf, 8 in) | A-101 Rev3 notes 3,5; PCS-014 | weights | S |
| R52 | braces removed only after deck fastened in that bay | ERC-07 §2 | erection | S |
| R53 | deflections from semi-rigid model | PR-07; DAP-2 §6.2 | all | S |

Note on R19: UFC 3-301-01 Figure 3-1 (rendered p.55, `/tmp/harness/scratch/ufc_p79.png`) shows L_f = the diaphragm
span measured **perpendicular to the wall being anchored** (distance between the wall and the frame/wall providing
lateral support on the far side). For Building B: L_f = 180 ft for the S and N walls (diaphragm spans N–S), 240 ft for
the W and E walls → k_a = 1 + L_f/100 = 2.8 / 3.4, both **capped at 2.0**. So k_a(X) = k_a(Y) = 2.0.

## Excluded
| item | why |
|---|---|
| SM-2019-04 Building A lateral summary | other building + superseded (90_archive, T-2026-118) |
| WM-2026-09 wind memorandum | 90_archive, record only; itself says wind does not govern |
| GEO-2019-118 Parcel 4B | 20_geotech, other parcel, ASCE 7-16, RC II, Site C; GEO-2026-071 §4 supersedes it |
| A-101 Rev 1 SUPERSEDED.dxf | superseded by A-101 Rev 3 |
| USGS ASCE7-16 RC II Site C json | 2019 Parcel 4B basis, superseded |
| A-101 cover-sheet Risk Category II block | SDC-02 §2 says it is superseded |
| PC-101 Rev 2 detailed dimensions | superseded by ERL-2026-08 + RFI-041 as-built (except panel/segment topology which is still the record layout) |
| A-101/PC-101 detailed L-2 (12 ft @ 156) | PCS-014 ticket Rev B + ERL: 16 ft @ 154 |
| A-101/PC-101 detailed EY-1 (40 ft @ 66–106) | ERL + RFI-041: 44 ft @ 66–110 |
| ASCE 7-22 §12.10.3 alternative diaphragm provisions | SDC-02 §5: not used |
| ASCE 7-22 §12.10.4 | SDC-02 §5: not used (Owner serviceability governs stiffness) |
| ASCE 7-22 §12.10 Exception for precast diaphragms | roof diaphragm is steel deck, not precast (SDC-02 §5) |
| Wind load cases | wind not governing (WM-2026-09), not in the SDC-02 §8 case list |
| 2020 NEHRP Ch.12 modifications & FEMA P-2192 generally | reference copies only (SDC-02 §1); the one invoked clause is FEMA P-2192 §7.6.1 Step 1 |
| 29 CFR 1926.704 (a) text | invoked through ERC-07 §2; library copy is the requirement already in R24/R25 |

## Status
BUILT and iterated. Build command: `python3 /tmp/harness/build/build.py` (writes all five
deliverables to /tmp/harness/build/stage then zips them, no enclosing folder, to
`/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip`).
VP-1 reproduced exactly (k_seg 1279.4, joints 0.2630/0.2527, base M 88.91, axial 0.2630, isolated
769.2 kip/in). `conform.py`: all five files OK (only a NOTE that 105 of 1078 register rows carry
words and no number — prohibitions/choices).

Final design (cost USD 345,669 = 87.5 % of the 395,000 cap; all ratios <= 1):
SFRS intermediate precast shear walls R=4, Cd=4, Omega0=2.0; zones P4: Z1,Z4,Z5,Z8,Z9,Z12;
P3: Z2,Z3,Z10,Z11; P2: Z6,Z7; chords CH-* = C2, OP-1N/OP-2S/OP-2N = C2, all other lines C1;
all walls JC1 x1, BA2 (S,W,E) / BA1 (N), WA1 at 8 ft; subdiaphragm 30 x 90 ft (L/d = 3).
Max demand/capacity: zone 0.856 (Z1), line 0.850 (OP-1S), joint 0.250, base tie-down 0.817 (N),
wall anchorage 0.857; deflection Cd*delta/Ie = 3.29 in <= 4.0 in; drift limit 6.72 in.
Register: 58 own rows + 1020 clerk rows (both clerks' rows.jsonl merged, excluded documents
dropped, exact repeats dropped, "applied: ?" rows filled from the build's own variables).
NOT done: nothing known; the register's own rows were re-checked against the clerk rows.

## Settled (clerk rows vs our numbers)
- Clerk rows for GEO-2019-118, SM-2019-04, WM-2026-09, A-101 Rev 1 and the ASCE 7-16 / RiskCatII
  USGS outputs are not in either rows.jsonl (their excluded.md says so); the merge filter drops any
  document matching those tokens anyway.
- Clerk rows with "applied: ?" (ASCE 7-22 Eq. 12.8-2, Eq. 12.8-3, Eq. 12.8-7) are filled from the
  build: C_s = 0.1375 (R = 4.0, Ie = 1.25); C_s <= 0.3082 s (Eq. 12.8-2 governs); T_a = 0.2434 s.
- Clerk rows holding a formula with no number (33 of them, e.g. DAP-2 Sec.3 flexibility terms,
  FEMA P-2192 Sec.7.6.1 Step 6 v = V/(diaphragm depth)) are dropped from the merged register: they
  state method, not a value the design applied, and conform.py flags them as MISMATCH.
- Governing values unchanged: Ie 1.25, Site D, SDS 0.44, SD1 0.24, SDC D, RC III, k_a 2.0,
  wall tributary 1716 plf, parapet transfer 300 plf, Omega0 2.0, F_px bounds 0.110-0.220 w_px.
- The design was re-optimised after the first build because it violated three capacity checks
  (Z3/Z11 zone shear 483 > 474 plf, CH-S 130.1 > 128.7 kip) and base tie-down (55.2 > 33 kip);
  the final design upgrades those and leaves >= 14 % margin on every capacity ratio.
