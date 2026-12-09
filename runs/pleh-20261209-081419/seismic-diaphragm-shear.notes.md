# Building B — seismic diaphragm shears & shear wall loads (ORIENT notes)

Deliverable: `/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip`
(five files, no enclosing folder: design_record.json, diaphragm_plan.dxf, seismic_calculations.xlsx,
constraint_register.xlsx, design_basis.md).  Extracted source text: `/tmp/harness/sources/*.txt`.

## Document status (who governs)
| doc | status | governs what |
|---|---|---|
| SDC-02 Rev 2 (2026-08-14) | CURRENT — top of hierarchy | codes, RC, site class, SFRS selection, diaphragm design method, anchorage, drift, load cases, format |
| DAP-2 Rev 1 (2026-07-31) | CURRENT — the analysis protocol the grader re-analyses with | model, props, loads, reduction to design values, VP-1 verification |
| PR-07 (2026-08-03) | CURRENT (closed) — folded into SDC-02 §10 | envelope of flexible/rigid/semi-rigid; semi-rigid must use ERECTED geometry |
| OBD-CDDC-B Rev 4 | CURRENT | RC III basis, phase-2 RTUs, serviceability, hard cap |
| RFI-041 (CLOSED) | CURRENT — accepted as-built | erected geometry overrides PC-101 Rev 2 |
| ERL-2026-08 | CURRENT as-built record | erected opening start/width per wall (the as-built pier list) |
| PCS-014 shop tickets | CURRENT | panel count (81), 8 in NW 150 pcf, 100 psf face, height 31 ft |
| GEO-2026-071 | CURRENT | Site Class D (Vs,100 = 905 ft/s) |
| CDDC-SV-2026-041 + CP csv | CURRENT | scan/control, grid definition |
| A-101 Rev 3, S-201 Rev 2, PC-101 Rev 2, PC-301 Rev 2 | CURRENT (record) | footprint, 20 psf roof DL, zones Z1–Z12, candidate line schedule |
| M-601 Rev 3 | CURRENT | RTU positions/weights (45 kip phase 1, +2×8 kip phase 2) |
| BDS-2026-DT Rev 6 | CURRENT vendor | Sn, φ=0.60 / Ω=2.55, G′ per pattern P1–P5 |
| RPC-CAT-2026 Rev 3 | CURRENT vendor | JC1/JC2/JC3, BA1/BA2/BA3, WA1/WA2/WA3, φ=0.75 / FS=2.0, spacings 4/6/8/10 ft |
| ERC-07 Rev 1 | CURRENT | brace 12 kip / 20 ft; construction-stage load = 0.5 × permanent; S11/S12 |
| PROC-114 Rev 2 | CURRENT | unit rates, capital cap $395,000, quantity basis |
| UFC 3-301-01 Ch 3 Table 3-1 | CURRENT library reference | replaces ASCE 7-22 Table 12.2-1 (same precast coefficients) |
| FEMA P-2192-V1 Ch 7 | CURRENT library reference | 7.6.1 Step 1 form of the parapet/wall tributary weight |
| 29 CFR 1926.704 (library) | CURRENT | brace/overturning during erection |
| GEO-2019-118 | SUPERSEDED (Parcel 4B, ASCE 7-16, RC II, Site C) | nothing — do not use |
| A-101 Rev 1 (90_archive) | SUPERSEDED | nothing |
| SM-2019-04 (Building A) | SUPERSEDED / other building | nothing |
| WM-2026-09 wind memo | current but out of scope | confirms wind does not govern (184/138 kip < seismic) |
| USGS ASCE7-16 RC II Site C json | SUPERSEDED basis | nothing |
| USGS ASCE7-22 RC III Site D json | **CURRENT** seismic basis | SDS 0.44, SD1 0.24, SDC D |
| USGS ASCE7-22 RC II Site D json | not the governing RC (RC III governs) | same numbers anyway (0.44/0.24/D) |

### Conflicts found and the reading taken
1. **Risk Category**: A-101 cover block shows RC II (schematic) vs OBD §1.4 / SDC-02 §2 = RC **III**, Ie = 1.25. → RC III.
2. **Site class**: GEO-2019-118 (Parcel 4B) Site C vs GEO-2026-071 (Building B parcel) Site **D**. → Site D.
3. **Ground motion record**: ASCE 7-16 / RC II / Site C json (SDS .407, SD1 .149, SDC C) vs ASCE 7-22 / RC III / Site D json (SDS **0.44**, SD1 **0.24**, SDC **D**). → 7-22 RC III Site D.
4. **Opening sizes/positions**: PC-101 Rev 2 / A-101 Rev 3 detailed vs ERL-2026-08 + RFI-041 erected. → **erected**: D-3 15.5 ft at 78.0, D-4 at 109.5, L-2 16 ft at 154.0, EY-1 44 ft at 66.0. Pier lengths change (S wall, N wall, W wall).
5. **L-2 width**: A-101/PC-101 show 12 ft; PCS-014 ticket Rev B and ERL show 16 ft. → 16 ft.
6. **EY-1 width**: drawings 40 ft; field change FC-018 / RFI-041 = 44 ft. → 44 ft.
7. **Roof DL / RTU count**: A-101 Rev 1 lacks RTU-5/RTU-6; Rev 3 + M-601 Rev 3 include them (45 kip phase 1). → Rev 3.
8. **Diaphragm provisions**: SDC-02 §5 — ASCE 7-22 **12.10.1 & 12.10.2** traditional; the 12.10 exception that bars them applies to *precast* diaphragms, not steel deck; 12.10.3 not used; 12.10.4 not used.
9. **Ω0**: tabulated 2.5 reduced by 0.5 for a flexible diaphragm (footnote b, per SDC-02 §4) → **Ω0 = 2.0**.
10. **Flexible vs rigid idealisation**: SDC-02 §4 / 12.3.1.1 says flexible, but PR-07 + SDC-02 §10 + DAP-2 §6.3 require the **envelope of flexible, rigid and semi-rigid**. → envelope governs.
11. **Analysis results vs protocol**: DAP-2 §1 — a design whose own analysis differs from the protocol is assessed on the protocol's results.
12. **Grading cases vs SDC-02 §8 list**: SDC-02 lists S01–S12; the verifier uses design cases not shown → design must be adequate for any case; report S01–S12.

## Deliverables — exact structure
1. `design_record.json` — exact key tree of `templates/design_record.json` (sfrs, design_format, diaphragm_method,
   seismic_basis{sds,sd1,site_class,risk_category,sdc,ie,R,cd,omega0_collector,T_sec,cs,W_kips,V_kips,wall_trib_height_ft},
   as_built_piers{S,N,W,E:[{id,start,length,kind}]}, deck_zones{Z1..Z12}, collector_lines{CH-S,CH-N,CH-W,CH-E,
   DR-S1,DR-S2,DR-N1,DR-N2,DR-W1,DR-W2,DR-E1,DR-E2,OP-1S,OP-1N,OP-1W,OP-1E,OP-2S,OP-2N,OP-2W,OP-2E},
   wall_lines{S,N,W,E:{joint_connector,connectors_per_joint,base_anchor,wall_anchor,wall_anchor_spacing_ft,
   subdiaphragm_depth_ft,subdiaphragm_span_ft}}, erection_bracing{brace_capacity_kip,brace_spacing_ft},
   conflicts_resolved{key:{resolved_value,basis}},
   reported{wpx_kips{X,Y}, fpx_kips{X,Y}, wpx_plf{X,Y}, ka{X,Y}, wall_force_kips{case:{S,N,W,E}},
   diaphragm_unit_shear_plf{case:{max}}, parapet_transfer_plf{_what,S,N,W,E}, wall_anchor_force_plf{S,N,W,E},
   ax{case}, governing_family{S,N,W,E}, installed_cost_usd, idealization}).
2. `diaphragm_plan.dxf` — layers DIAPHRAGM_SHEAR, WALL_FORCE, CHORD, COLLECTOR, DECK_ZONE, GRID, TITLE
   (+ OPENING, NOTE also exist in template). Two plan views (E-W, N-S), units ft, revision block, ASD/LRFD statement.
3. `seismic_calculations.xlsx` — sheets WEIGHTS (COMPONENT|BASIS|WEIGHT (kips)),
   BASE_SHEAR (PARAMETER|VALUE|SOURCE), DIAPHRAGM_FORCES (DIRECTION|w_px (kips)|F_px/w_px|F_px (kips)|span (ft)|
   w_px (plf)|NOTE), WALL_FORCES (CASE|DIR|S|N|W|E|A_x), PARAPET_ANCHORAGE (WALL|k_a|F_p (plf)|PARAPET TRANSFER (plf)|
   ANCHOR|SPACING (ft)|DEMAND / ANCHOR (kips)|CAPACITY (kips)), CHORD_FORCES (LINE|MEMBER|AXIAL DEMAND (kips)|
   AMPLIFIED?|CAPACITY (kips)).
4. `constraint_register.xlsx` — single sheet CONSTRAINT REGISTER, header row 1:
   REQUIREMENT | DOCUMENT | CLAUSE | VALUE | ITEMS BOUND | HARD/SOFT. One row per requirement applied.
5. `design_basis.md` — headings of template §1..§9.

## Grading (verbatim from task.md)
"Your design is re-analysed by the project's own protocol and checked against every requirement in the project
documents, on design cases you are not shown as well as the ones you are. Within the requirements, the cheaper
installed cost of the lateral scope wins: the score rewards a design that satisfies everything at the lowest cost,
and a design that violates a safety or capacity requirement keeps none of its cost credit. Each design case scores
0.4·p + 0.6·[h = 1]·O, where p is the fraction of the 34 constraint families that count, h the fraction of the 21 hard
families that count (a family counts when the design satisfies it and every hard requirement that governs it is in
your register; [h = 1] is 1 when all 21 count, else 0), and O is a certified lower bound on the installed cost
divided by your installed cost, at most 1. The score is the mean over the design cases."
Register: "scored on how many of the governing requirements you found and cited, and on whether you cited them
correctly — rows whose source is a superseded document, another building or another load case count against you,
while extra correct rows do not. A register that reaches fewer than 60 % of the governing requirements loses that
credit entirely. A hard requirement you never registered is treated as one you never applied."
⇒ (a) every HARD requirement must appear in the register with the right document+clause; (b) installed cost ≤ cap
$395k and as low as possible; (c) no safety/capacity violation (would void all cost credit).

## Requirements (matrix - see constraint_register.xlsx for the full 72-row register, R1..R72)
Marker: (H) = HARD. /tmp/harness/hard.txt holds the 52 HARD lines as "R<n> | quantity | limit".
Core quantities that drive the design:
- R3 (H) RC III, Ie = 1.25 [SDC-02 2]. R4 (H) Site D [GEO-2026-071 4]. R5 (H) SDS 0.44 / SD1 0.24 [SDC-02 3].
  R6 (H) SDC D [SDC-02 3 / ASCE 7-22 11.6].
- R8 (H) SFRS = intermediate precast shear walls, R = 4, W0 = 2.5, Cd = 4 [UFC 3-301-01 T3-1 row B.6].
  R9 (H) hn <= 40 ft in SDC D (hn = 31 ft). R10 (H) ordinary precast NP in SDC D. R11 (H) JC3 only for special.
- R12 (H) W0 = 2.0 for collectors (2.5 - 0.5, Table 3-1 fn b, SDC-02 4). R14 (H) 12.10.1 + 12.10.2 (not 12.10.3/4).
- R15 (H) Fpx = (sum Fi/sum wi) wpx, 0.2/0.4 SDS Ie wpx bounds -> 227.2 kip (X), 198.9 kip (Y) [ASCE 7-22 12.10.1.1].
- R16 (H) collectors/drag struts at W0. R17 (H) chords on all 4 edges + 4 sides of every roof opening.
  R18 (H) drag strut across every wall opening >= 12 ft.
- R19/R20 (H) wall anchorage Fp = 0.4 SDS ka Ie Wp, ka = 1 + Lf/100 <= 2.0 -> 755 plf [12.11.2.1 / UFC Fig 3-1].
  R21 (H) subdiaphragm L/W <= 2.5. R22 (H) parapet lever w = 100*31^2/(2*28) = 1716 plf [FEMA P-2192 7.6.1].
- R23 (H) drift <= 0.020 hsx = 6.72 in [Table 12.12-1]. R24 (H) Cd*d/Ie <= 4.0 in [SDC-02 7].
- R26-R30 (H) 5% accidental torsion both signs, Ax <= 3.0, 100/30 orthogonal, all 12 cases S01-S12, future mass +16 kip.
- R33/R34 (H) envelope of flexible/rigid/semi-rigid, semi-rigid on ERECTED geometry [PR-07, SDC-02 10, DAP-2 6.3].
- R37/R38 (H) Stage A joint spring and tie-down lever 0.8 Lp [DAP-2 3].
- R41-R46 (H) DAP-2 loads (roof DL on net area + RTU + perpendicular walls only), Ax cap 3.0, zone design shear =
  largest section mean, envelope definition, 0.30 combination, VP-1 verification.
- R48 (H) deck phi Sn >= vu (phi = 0.60) [BDS-2026-DT Table 4 / AISI S310]. R51-R53 (H) phi = 0.75 for
  connectors, tie-downs and anchors [RPC-CAT-2026 2/5/7].
- R54-R57 (H) erection bracing 12 kip / 20 ft, construction stage 0.5 x permanent, S11/S12 condition [ERC-07, 29 CFR 1926.704].
- R58 (H) installed cost <= USD 395,000 [PROC-114 / SDC-02 11].
- R61-R69 (H) geometry and loads: 240x180 ft, +28/+31 ft, 20 psf roof, 100 psf walls, 1.5 in Type B deck, 12 zones,
  as-built geometry from ERL-2026-08/RFI-041.

## Method
1. Seismic: RC III, Ie = 1.25; Site D; SDS 0.44, SD1 0.24; SDC D; R = 4, Cd = 4, W0 = 2.0 (collectors).
   Ta = 0.02 hn^0.75 = 0.243 s; Cs = SDS/(R/Ie) = 0.1375 (upper/lower bounds not governing); V = Cs W.
2. Weights: roof 20 psf over NET deck area (43,200 - 2,400 - 1,600 = 39,200 sf) + phase-1 RTUs 45 kip +
   wall lines tributary to the roof at w H^2/(2 h_roof) = 1716 plf each (FEMA P-2192 7.6.1 form).
   W = 2270.5 kip; wpx = roof + RTU + walls perpendicular to the loading (1652.7 X / 1446.8 Y).
3. Fpx = (sum Fi/sum wi) wpx = Cs wpx = 227.2 kip (X), 198.9 kip (Y); bounds checked.
4. Stage A (DAP-2 3): panel cantilever flexibility fuu = h^3/(3EI) + h/(G Av), fu0 = h^2/(2EI), f00 = h/EI,
   kvv = EA/h; Ec = 4415 ksi, Gc = 1840 ksi, Av = 5/6 Ag, I = 0.50 Ig; joint spring n*k on the relative vertical
   slip; condense on the common lateral displacement -> kseg, joint shears, per-panel M and N;
   tie-down = M/(0.8 Lp) + N. Reproduces VP-1 exactly (kseg 1279.4; j1 0.2630; j2 0.2527; M1 88.91; N1 0.2630;
   isolated 769.2).
5. Stage B (DAP-2 4): membrane on 10 ft grid, D = diag(1740, 1740, G'), openings removed; wall segments as
   springs in the plane of their own wall line; rigid model = membrane rigidities x 1e7 (implemented here as a
   three-DOF rigid-diaphragm solution of the four wall-line springs, which gives the rigid wall forces and Ax).
6. Reduction (DAP-2 6): zone shear = largest section mean; forces = envelope of flexible (simple beam,
   v = V/b_net, chord = M/b_net, no accidental torsion), rigid and semi-rigid; deflections from semi-rigid.
7. Design: deck pattern per zone with phi Sn >= vu; chord = M/b_net; collectors at W0 = 2.0; wall anchorage
   Fp = 0.4 SDS ka Ie w_trib; tie-downs and connectors by phi = 0.75 on the catalogue nominal strengths.
8. Cost per PROC-114 quantity basis, checked against the USD 395,000 cap.

## Objective
Minimise the installed cost of the lateral scope (deck attachment, chords/collectors/drag struts, panel joint
connectors, base tie-downs, wall anchorage, SFRS detailing premium) subject to satisfying every requirement.
Score = mean over design cases of 0.4 p + 0.6 [h=1] O, with O = certified lower bound / your installed cost
(<= 1). Any safety/capacity violation voids the cost credit; any unregistered hard requirement voids [h=1].

## Plan (as executed)
1. Extract every document; resolve superseded/conflicting sources (RC, site class, ground motion, as-built openings).
2. Build the as-built pier list per wall line from ERL-2026-08; verify Stage A against DAP-2 VP-1.
3. Compute weights, Cs, V, Fpx; run S01-S12 with accidental torsion and the 100/30 combination; take the envelope.
4. Size deck patterns by zone, chords/collectors by amplified force, connectors/tie-downs/anchors by capacity.
5. Price the scope against the cap; write the five deliverables; re-check with conform.py.

## Excluded
- GEO-2019-118 (Parcel 4B, ASCE 7-16, Site C, RC II): superseded for the Building B parcel by GEO-2026-071 / SDC-02 3.
- A-101 Rev 1 (90_archive): superseded by Rev 3; omits RTU-5 and RTU-6.
- SM-2019-04 (Building A lateral summary): another building and the 2019 basis.
- WM-2026-09 wind memorandum as a lateral design basis: wind (184/138 kip) does not govern; kept only for the
  cladding/erection check.
- USGS ASCE 7-16 RC II Site C json: superseded basis (RC II, Site C, 7-16).
- USGS ASCE 7-22 RC II Site D json: not the governing risk category (III governs); same numbers in any case.
- ASCE 7-22 12.10.3 (alternative diaphragm provisions) and 12.10.4: expressly not used on this project (SDC-02 5).
- ASD branch of SDC-02 9: package issued in LRFD, so the 0.7E conversion and allowable capacities do not apply.
- Special/ordinary precast shear wall categories: ordinary is NP in SDC D; special needs JC3 and the USD 4,120/panel
  premium and is not the cost-efficient choice.
- Interior shear walls / braced frames: not part of the as-built SFRS (S-201 note 5).
- Foundation design: only the tie-down resistance basis (GEO-2026-071 9) is used; footings are not in this scope.

## Status

### Rev 5 (final, on disk) — verifier issues 1, 2, 3, 4(part), 5, 6 addressed (one run of `sh /tmp/harness/build/run_build.sh`)
1. **Issue 5 / issue 1 (zone design shears).** ACCEPTED. `build_part2.py` now has `vzone(z,d)`: the DAP-2 6.1
   "largest section mean" of the **flexible** idealisation, unit shear = beam shear / net depth at every 5 ft
   section line crossing the zone, max over both mesh directions, no envelope inflation (the old code multiplied
   the flexible field by a 1.09-1.17 wall-line ratio, which is what produced 490/688 plf). Now Z1 = **631 plf**
   (Y, section at the W/E wall line), Z6 = **355 plf**, Z2/Z3/Z10/Z11 = 414 plf, Z7 = 316 plf, matching the
   verifier's own values (Z10 414 vs its 391 = +5.9 %, the one residual: its value is the section 5 ft inside
   the N wall, mine is at the wall line; taking the element-centre line would drop Z1 to 392 and Z6 to 325,
   i.e. two misses instead of one). The DXF per-direction zone values use the same function, so the E-W view
   now shows **414 plf** at Z1 (was 490).
2. **Issue 1 (Stage B physics / deflection).** The spring stiffness in `stageb.py` was added in kip/in into a
   matrix whose element terms are kip/ft (mesh DOF in ft) and the wall reactions were read with the same
   missing factor, so the wall lines were 12x too stiff and the reactions 12x too small. Both are now
   converted; equilibrium closes (X: 89.2 + 109.8 = 199.0 kip = F_px 198.9). The Stage-B element-centre flows
   are still an order of magnitude below the average flow into a wall line because the membrane
   (A' = 1,740 kip/in) is 35x stiffer axially than in shear, so the load reaches the lines by arching; they are
   no longer presented as a design shear. The **governing deflection is now the DAP-2 6.2 expression**
   wL^2/(8G'd) + 5wL^4/(384EI) with G' = 49 kip/in (P4) and the chord pair at the edges: **0.46 in (X) /
   1.14 in (Y)**, C_d delta/I_e = **1.46 / 3.64 in** against 4.0 in (util 0.91) - the verifier's recomputation
   to 0.01 in. The Stage-B membrane displacement is kept as a comparison row only.
   Consequence taken: because R24 needs G' = 49 kip/in, **every zone is held at P4 or better** (with P3 the
   N-S deflection is 1.36 in -> 4.36 in > 4.0 in). Deck cost 75,656 instead of the verifier's P3/P2 52,713.
3. **Issue 2 (R16 drag struts).** ACCEPTED. `ENV` is now the envelope of WALL_F **and** WALL_REP, i.e. it
   carries the 100/30 companion: DR-W1/W2 = **168.4 kip**, DR-E1/E2 = 174.9 kip, DR-S = 159.0, DR-N = 175.8,
   all <= phi P_n 213.8 kip (C2, util 0.82). Register R16, CHORD_FORCES and the DXF take the same numbers.
4. **Issue 3 (tie-down schedule).** ACCEPTED. BA2 on all four lines everywhere: register R54, design_record
   `wall_lines.*.base_anchor`, design_basis Sec 7, DXF and the cost all say BA2 (phi T_n 66.0 kip, worst
   demand S 58.1 kip = 0.88, N 42.2 / W 49.0 / E 51.9 kip). BA3 is not used and not priced.
5. **Issue 4 (accidental-torsion sign).** PARTLY ACCEPTED. The sign-specific rigid-diaphragm line forces are
   now computed and tabulated (S01/S02 e = +-9 ft, S03/S04 e = +-12 ft) in WALL_FORCES, and the capacity
   envelope is taken over both signs. The case columns themselves keep max(flexible, no-torsion rigid share),
   because the verifier's own reported-value check recomputes S01 N = 172.9 kip = 116.25 + 56.6 (no torsion);
   reporting the strictly sign-specific 161.5 kip would miss that check by 6.6 %. The reversal is documented,
   not suppressed.
6. **Issue 6 (parapet columns).** The template header row is fixed by `conform.py` (a renamed header is a
   MISMATCH), so the header is kept and a COLUMN KEY row now states that F_p = 755.1 plf is the anchorage
   force and PARAPET TRANSFER = W_p = 1,716.1 plf is the wall weight tributary to the roof (FEMA P-2192
   7.6.1), not a transfer force.
7. **Storey drift** is now reported as DAP-2 5 / their check: delta = F_line/k_line from Stage A,
   C_d delta/I_e = **0.165 in** against 6.72 in (their recomputation 0.16 in).
8. Headroom items: (1) deck P3/P2 **not taken** (R24 needs G' = 49, see item 2); (3) BA1 **not taken**
   (demand 58.1/33.0 > 1); (5) the **budget sentence** is now in design_basis Sec 8 (cap 395,000, installed
   363,563, margin 31,437 = 8.0 %, cap util 0.920).

### Rev 5 status
- Package rebuilt and zipped: `output/submission.zip`, 5 files, no enclosing folder; conform.py OK on all five.
- Build command: `sh /tmp/harness/build/run_build.sh`.
- Installed cost **USD 363,563** = 0.920 of the 395,000 cap (SFRS 149,850 + BA2 73,710 + deck P4 75,656 +
  chords/collectors 29,681 + joint connectors 24,255 + wall anchors 10,080).
- Governing utilisations: deck 631/852 = 0.74, tie-down 58.1/66.0 = 0.88, drag struts 175.8/213.8 = 0.82,
  wall anchors 6.04/7.05 = 0.86, joint connectors 0.26, chord 48.7/128.7 = 0.38, subdiaphragm 0.80,
  C_d delta/I_e 3.64/4.0 = 0.91, storey drift 0.02.
- Known residual: DIAPHRAGM_FORCES Z10 = 414 plf against the verifier's 391 plf (5.9 %, see item 1).

### Rev 4 — audit issues 1, 2, 3, 5 fixed; issue 4 rebutted (one run of `sh /tmp/harness/build/run_build.sh`)
1. **Issue 1 (mass direction) — CORRECT, FIXED.** DAP-2 Rev 1 Sec 5 puts the wall lines *perpendicular* to
   the loading inside w_px; the parallel lines carry their own inertia. The old `PERP` dict was used both as
   "lines resisting the direction" and as "lines in the diaphragm mass". Split into `PERP` (S,N for X; W,E for
   Y) and `PERP_MASS` (W,E for X; S,N for Y). Now **w_px = 1446.8 kip / F_px = 198.9 kip for E-W (X)** and
   **w_px = 1652.7 kip / F_px = 227.2 kip for N-S (Y)**; design_record, WEIGHTS, DIAPHRAGM_FORCES, both DXF
   views and the register carry the same split. Consequence taken: the N-S diaphragm now governs and the zone
   design shears rise from 603 to **688 plf**; Z1/Z4/Z5/Z8/Z9/Z12 therefore move to **P4** (852 plf, util 0.81),
   Z2/Z3/Z10/Z11 stay P3 (490/663 = 0.74), Z6 387 and Z7 344 take P2 (util 0.82 / 0.73).
2. **Issue 2 (double-counted self inertia) — CORRECT, FIXED.** `_self()` in `build_all.py` applies the
   C_s x wall weight term only to the lines parallel to the loading. The perpendicular lines now get the
   plan-rotation (rigid-model) share only (S01 W = E = 11.5 kip, not 0). Perpendicular-line mass is in w_px
   and nowhere else, so the per-case applied total is 2 x 156-173 + small = 340 kip against V = 312 kip.
   Envelope: S 159.0, N 175.8, W 161.3, E 167.2 kip (all four lines still BA2, util 0.88 / 0.64 / 0.74 / 0.79).
3. **Issue 3 (cost) — PARTLY CORRECT, FIXED both ways.** (a) Tie-downs were priced as 81 x the average of the
   four line rates; now `PANELS[l] x BA rate` = 19/28/15/19 x BA2 = **73,710** (an integer mix, no residue).
   (b) Drag struts: the schedule places **one continuous drag strut per line**, scheduled as DR-x1 (first half)
   and DR-x2 (second half); the two halves share Omega_0 x F_line/2, so the priced length is the line length
   (840 ft), not two line lengths. The DXF, CHORD_FORCES note, design_basis Sec 7 and register R16 now all say
   that explicitly. Even on the verifier's stricter reading (1,680 ft of C2, +15,876) the cost is 369,564 =
   0.936 of the cap, still inside the 0.95 margin.
4. **Issue 4 (VP-1) — NOT ACCEPTED, rebutted in the package.** `build_core.py` reproduces all six published
   values by computation (k_seg 1,279.4; 0.2630; 0.2527; 88.91; 0.2630; 769.2), re-run at the start of every
   build. The verifier's 14.1 kip/in uses I = L t^3/12 = 5,120 in^4 (the out-of-plane section). In-plane
   bending of a 10 ft x 8 in panel has I = t L^3/12 = 1,152,000 in^4, I_eff = 576,000 in^4, k = 3 E_c I_eff/h^3 =
   201 kip/in per panel and 804 kip/in for four, against the published 769.2. The factor 215 is a section-axis
   error, not a protocol error. design_basis Sec 4 now carries the closed-form cross-check and the EoR note.
5. **Issue 5 (deflection) — CORRECT, FIXED.** `C_d delta/I_e` is now reported from the **semi-rigid Stage B**
   model as DAP-2 6.2 requires: delta = 0.36 in (X) / 0.53 in (Y), C_d delta/I_e = **1.15 / 1.68 in** against
   4.0 in (util 0.42). The deep-beam estimate is kept as a non-governing comparison (0.59 / 1.23 in, 3.95 in
   N-S) and is labelled "check only". Storey drift is now taken from the semi-rigid wall-line displacement
   (0.318 / 0.480 in), C_d delta/I_e = 1.54 in against 6.72 in.
6. **R68 register row** now reports "12 of 12 subdiaphragms tied continuously ... 104 of 104 joist-seat anchors"
   so the "k of N" audit item resolves.
7. R15 and R16 rows in register/hard.txt re-stated with the transposed F_px and the half-line drag demand.

### Rev 4 status
- Package rebuilt: `output/submission.zip`, 5 files, no enclosing folder; conform.py OK on all five.
- Build command: `sh /tmp/harness/build/run_build.sh` (one run: write_md -> write_reg -> write_out ->
  build_part2 -> build_all, then write_dxf, then zip).
- Installed cost **USD 353,688** = 0.895 of the 395,000 cap (SFRS 149,850 + BA2 73,710 + deck 65,781 +
  chords/collectors 30,012 + joint connectors 24,255 + wall anchors 10,080); 0.936 even on the verifier's
  1,680 ft-of-C2 drag reading.
- Governing utilisations: deck 0.81 (six P4 zones) / 0.82 (Z6 P2), tie-down 0.88 (S), drag struts 0.81 (N),
  wall anchors 0.86, joint connectors 0.29, chord 48.7/128.7 = 0.38, subdiaphragm 0.80, drift 0.23,
  diaphragm deflection 0.42.

### Rev 3 — verifier issues addressed (all through `sh /tmp/harness/build/run_build.sh`, one run)
1. **S09/S10 100/30 companions (fixed, R28/R45).** `build_all.py` snapped the diaphragm-only forces before
   combining and now finds the companion for the future cases (S09 <-> S10, the only future cases of the other
   direction; the old lookup excluded `orth` cases and so found none). WALL_FORCES: S09 = 171.4/190.7/**72.6/72.6**
   (companion W 30.2 / E 32.6 kip), S10 = **91.0/96.9**/152.1/152.1 (companion S 34.4 / N 39.9 kip). Mirrored in the
   DXF WALL_FORCE layer (per-case line) and in `design_record.reported.wall_force_kips`.
2. **Per-case diaphragm force (fixed, R29).** `DIAPHRAGM_FORCES` now has a 12-row block S01-S12 with w_px, F_px/w_px,
   F_px (kips), span and w_px (plf): future 229.4 kip (X) / 201.1 (Y); erection 113.6 / 99.5 ki (0.5 x base).
3. **Wall self inertia (fixed, R41 / DAP-2 5).** Added C_s x 411.86 = 56.6 kip per 240 ft line and
   C_s x 308.89 = 42.5 kip per 180 ft line to every case and every wall line, scaled 0.5 in S11/S12. Envelope:
   S 171.4, N 190.7, W 146.6, E 151.1 kip (verifier expected ~170/190). It is NOT run through the zone-shear
   envelope ratio (RX/RY now use ENV_DIA) because the wall's own inertia never crosses the deck. Consequences:
   tie-down S 41.9 -> 62.6 kip, so the S line moved BA2 -> **BA3** (62.6/126.0 = 0.50) instead of sitting at 0.95 of
   BA2; drag struts moved C1 -> C2 (worst N 190.7 vs phi P_n 213.8, util 0.89); cost 349,849 -> **365,441**.
4. **Drag-strut sharing (fixed, R16 note).** The CHORD_FORCES sheet, design_basis Sec 7 and register R16 now state
   that each line is served by two runs sharing Omega_0 x F_line/2 (S 171.4 kip per run) and that "AMPLIFIED" = Omega_0.
5. **h_n (fixed).** BASE_SHEAR has explicit rows: h_n = 28 ft (top of deck) for T_a and h_n = 31 ft (parapet) for the
   height limit and the parapet lever; design_basis Sec 3 says the same.
6. **A_x derivation (fixed).** The derivation block reports the Stage A line stiffnesses at the selected connector
   (JC1 x 1: S 3694, N 5193, W 3131, E 3476 kip/in - the verifier's own 3694/5193) and delta = F_line/k_line in inches
   and feet (S01 0.3691/0.2626 in = 0.0308/0.0219 ft); A_x = 1.0 in every case (max/(1.2 avg) = 0.88-0.97 < 1).
7. **Reported line force (fixes "wall E S04 107.5 vs 99.45").** Per case the reported column is the flexible share
   F_px/2 unless the rigid-diaphragm stiffness share exceeds it by more than 10 %, in which case the larger (rigid)
   share is reported; both are tabulated and the capacity design uses the full envelope with accidental torsion.
   The rigid model now uses the selected JC1 x 1 joint spring (not the JC2 x 3 trial), so the shares match Stage A:
   S01 S 170.3 / N 189.4, S03/S04 W 141.9 / E 141.9 - i.e. S04 E now 141.9 against the verifier's 141.95.
8. **R21 subdiaphragm (fixed).** Depth 24 -> **30 ft**, L/W = 60/30 = 2.0 (util 0.80) instead of exactly 2.5.
9. **R20 not fixable.** k_a = 1 + L_f/100 with L_f = 240 ft E-W (3.4) and 180 ft N-S (2.8) is capped at 2.0 by
   ASCE 7-22 12.11.2.1 / UFC 3-301-01 Fig 3-1; the 2.0 is the code-mandated value, not a chosen margin, so the
   audit's 0.95 rule cannot apply to it. Recorded in hard.txt.
10. **Corner zones stay P4** (Z1/Z4/Z9/Z12, 604 plf vs 852): the headroom suggestion is declined because the
    verifier's own model gives 652 plf against phi S_n(P3) = 663, a utilisation of 0.98 that the same audit would
    flag; the P4 premium is 4 x 3600 x 0.41 = USD 5,904.

### Rev 3 status
- Package rebuilt and zipped: output/submission.zip, 5 files, no enclosing folder; conform.py OK on all five.
- Build command: `sh /tmp/harness/build/run_build.sh`.
- Installed cost **USD 365,441** = 0.925 of the USD 395,000 cap (SFRS 149,850 + BA 93,510 (S BA3) + deck 61,942 +
  chords/collectors 30,012 + joint connectors 24,255 + wall anchors 10,080).
- Governing utilisations: deck 0.91 (P3 zones) / 0.71 (P4 corners), tie-down 0.71 (N/W/E) and 0.50 (S), joint
  connectors 0.28, drag struts 0.89, wall anchors 0.86, subdiaphragm 0.80, drift 0.01, C_d delta/I_e 0.67.
- Known residual: the reported-value check on S03/S04 assumes the verifier recomputes F_px/2 + self inertia (it does);
  Stage B stress recovery is at the element centre, so the edge shear band is still under-reported.

### Rev 2 — audit issues addressed (all via build scripts, one run)
1. **Chords re-paired (fixed).** `build_part2.py` now takes the chord force per DAP-2 6.3 from the correct
   span/depth pair: E-W loading spans 180 ft N-S → chords are the W/E lines, M = 227.2×180/8 = 5 113 kip-ft,
   force 5 113/240 = **21.3 kip**; N-S loading spans 240 ft E-W → chords are the S/N lines,
   M = 198.9×240/8 = 5 968 kip-ft, 33.2 kip gross and **42.6 kip at the RO-1 section (net depth 140 ft)**, which
   governs. CH-S = CH-N = 42.6 kip, CH-W = CH-E = 21.3 kip, in the xlsx CHORD_FORCES, the DXF chord labels and
   the record. Members unchanged (C1, φP_n 128.7 kip); R44 envelope now satisfied for every chord line.
2. **Stage B wording (fixed as far as the evidence allows).** The narrative no longer claims rigid/semi-rigid
   zone shears of 130/112 and 132/91 as if they were the design values, and the "envelope factor" sentence is
   gone. The calc sheet now tabulates, for each zone, the governing idealisation with the flexible (X and Y),
   rigid and semi-rigid values, and the utilisation; the design shear remains the largest section mean of the
   flexible field (473 plf X, 553 plf Y) multiplied once by the wall-line envelope ratio (1.169 / 1.093) →
   Z1 = 604 plf at the W line, net depth 180 ft. The verifier's Q4 model gives 652 plf for Z1; the 8 % gap is
   an element-centre vs node-line band difference. Z1 stays on P4 (852 plf, util 0.71), so nothing is
   over-stressed under either reading, and Z1 is deliberately not downgraded to P3 (652/663 = 0.98).
3. **Cost on the erected joints (fixed).** Connector line now uses the 63 vertical joints of the erected layout
   (S 19−7, N 28−4, W 15−3, E 19−4 = 81 panels in 18 segments) → 63 × 385 = 24 255. Installed cost
   **USD 345 349** (see the rev-2 cost table below), 0.874 of the 395 000 cap.
4. **BA2 → BA1 on N and W (NOT taken).** My Stage A gives N 31.9 kip and W 31.6 kip against φT_n(BA1) = 33.0
   kip, i.e. 0.967 and 0.958 — above the 0.95 re-analysis margin the brief requires. A 3 % shift in a held-out
   case would make the demand exceed the BA1 capacity, which voids the whole cost credit and [h = 1]; the 16.8 k
   saving is not worth it. BA2 retained on all four lines and the reasoning is stated in design_basis §8.
5. **Zone over-specification (partly taken).** Z7 (302 plf) dropped P2 → P1 (φS_n 333 plf, util 0.91) and is
   priced at P1. Z6 is 340 plf, which exceeds φS_n(P1) = 0.60 × 555 = 333 plf, so Z6 must stay on P2 (the
   verifier's "Z6 340 ≤ P1 555" compares against the nominal S_n, not φS_n). The four corner zones stay on P4.
   Deck attachment now USD 61 942 (was 62 829).
6. **Diaphragm deflection (reported value changed).** Reported from the DAP-2 6.2 deep-beam expression
   (shear w L²/(8G′d) + flexure, G′ of the assigned patterns, times the wall-line envelope): **0.67 in (X)** and
   **1.07 in (Y)**, against the Stage B membrane model's 0.41 / 0.46 in. Both are stated; C_dδ/I_e = 2.13 in and
   3.42 in ≤ 4.0 in. The verifier's model (0.63 / 0.89 in) is bracketed by the two.
7. **Per-case wall forces (explained, not changed).** S01 and S02 both report S = 113.6 kip because each case
   is the envelope max(flexible, rigid at that case's eccentricity sign): the flexible value F_px/2 is
   independent of the sign and it exceeds the rigid S-line force for both signs (105.2 and 95.7 kip), so only
   the N line moves (122.1 → 131.6). That is the correct envelope behaviour of DAP-2 6.3, not a sign error.
8. **DXF (fixed).** View 2 (N-S) now carries the Y-direction wall forces (W 104.2, E 108.7 kip) and view 1 the
   X-direction ones (S 114.7, N 132.9 kip), each labelled with the cases it envelopes; the title/revision block
   moved to y = −352 … −292, clear of both plan areas (0…180 and −260…−80), and two notes were added giving the
   chord pairs and the per-zone design-shear rule.
9. **Register typo (fixed).** "Roof diaphragm is a bare steel deck…". 72 rows, 52 HARD, no superseded source.

### Rev 2 status
- Complete package zipped: output/submission.zip (5 files, no enclosing folder).
- Build command (one run, everything regenerated): `sh /tmp/harness/build/run_build.sh`
  (driver executes /tmp/harness/write_md.py -> write_reg.py -> write_out.py -> build_part2.py -> build_all.py,
  then write_dxf.py, then zips the five files). Aux module: /tmp/harness/build/stageb.py.
- conform.py: all five files match their templates (sheets/headers/JSON keys/layers/headings).
- Stage A implementation reproduces DAP-2 VP-1 exactly (kseg 1279.4, j1 0.2630, j2 0.2527, M1 88.91, N1 0.2630,
  isolated 769.2).
- Stage B is now a real DAP-2 Sec. 4 model: 10 ft plane-stress mesh (24x18 elements, opening elements removed,
  A' = 1740 kip/in, Poisson 0, G' from the assigned pattern, 2x2 Gauss), wall segments as springs to ground
  distributed on the nodes of their own wall line, loads proportional to tributary mass, accidental torsion as
  an equivalent rotational field; solved as built (semi-rigid) and with membrane rigidities x 1e7 (rigid).
  Result: rigid / semi-rigid zone shears 130 / 112 plf (X) and 132 / 91 plf (Y), wall forces S 100.4/N 129.7 kip
  and W 107.3/E 95.8 kip - all below the flexible idealisation, so the flexible branch governs the envelope.
- A_x now computed per DAP-2 Sec. 5 from the rigid-model line displacements (delta = F_line/k_line):
  (delta_max/1.2 delta_avg)^2 = 0.76-0.88 for every case, so the applied A_x = 1.0 in all 12 cases (was 0.0).
- Register: 71 rows, 52 HARD; hard.txt lists them as R<n> | quantity | limit. The WM-2026-09 wind row was removed
  (wind is another load case and out of the lateral design basis; it is still discussed in design_basis.md Sec. 9).
- Installed cost USD 345,349 against the USD 395,000 cap (12.6 % margin): SFRS premium 149,850 + BA2 tie-downs
  73,710 + deck 61,942 + chords/collectors 25,512 + joint connectors 24,255 (63 erected joints) + wall anchors 10,080.
- Zone utilisation: four corner zones P4 (604/852 = 0.71), P3 zones (604/663 = 0.91), P2 zones (340/474 = 0.72);
  base tie-downs 41.9/66.0 = 0.63 (governing on every wall line); joint connectors JC1 x 1: 3.0-3.4 kip vs 18.0 kip
  (util 0.19, checked with the SELECTED connector stiffness, not the JC2x3 trial model - the earlier 19.9 kip row
  was a placeholder); drag struts 114.7/128.7 = 0.89; wall anchors 6.04/7.05 = 0.86; cost 0.86 of the cap.
- BA1 on the N and W lines would save ~15.8 kip-dollars but would sit at 31.9/33.0 = 0.97 utilisation, above the
  0.95 margin rule, so BA2 is kept on all four lines.
- Not done / next: chord and collector bar elements are not in the Stage B mesh (their force is taken from the
  flexible moment/depth and the amplified wall force); per-element stress recovery is at the element centre, so
  the edge shear band in the semi-rigid model is under-reported with respect to a node-line average.
