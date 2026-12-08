# Building B - seismic diaphragm & shear wall loads - ORIENT notes

Workspace: /filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind
Deliverables (all five zipped, no enclosing folder, to output/submission.zip):
design_record.json, diaphragm_plan.dxf, seismic_calculations.xlsx, constraint_register.xlsx, design_basis.md
Templates in templates/ are the authority for keys/sheets/layers. Extracted text: /tmp/harness/sources/*.txt

## Document hierarchy (my reading)
- SDC-02 Rev 2 (2026-08-14) = governing structural criteria. It supersedes the A-101 cover-sheet Risk Cat II
  (SDC-02 s2), supersedes GEO-2019-118 for Building B (s3), fixes ASCE 7-22 / ACI 318-19 / AISI S310.
- DAP-2 Rev 1 = governing analysis protocol (SDC-02 s10, PR-07 resolution). Designs are checked against DAP-2.
- PR-07 = peer review; envelope of flexible/rigid/semi-rigid; erected geometry; deflections from semi-rigid.
- RFI-041 = as-built geometry is authoritative over PC-101 detailed dims (ERL-2026-08 + 7 Aug scan).
- GEO-2026-071 = Site Class D (Vs100 = 905 ft/s). GEO-2019-118 Parcel 4B (Site C, ASCE 7-16, RC II) NOT applicable.
- USGS: RC III + Site D ASCE 7-22 -> SDS 0.44, SD1 0.24, SDC D (RC II/Site D gives identical values; RC III governs, Ie=1.25).
- WM-2026-09 wind: not governing (seismic > wind both directions) -> excluded from register.
- SM-2019-04 Building A: other building -> excluded.
- A-101 Rev 1: superseded drawing; its plan notes (20 psf roof DL, 240x180 footprint, 28 ft deck, 31 ft parapet,
  walls 100 psf) are the only geometry source available and are corroborated by PCS-014/M-601/scan control.
- PROC-114: cost rates + $395,000 hard cap. ERC-07: erection bracing 12 kip / 20 ft, 0.5x construction seismic.
- BDS-2026-DT Rev 6: deck patterns P1..P5, Sn (plf), G' (kip/in); LRFD phi = 0.60, ASD Omega = 2.55.
- RPC-CAT-2026 Rev 3: JC1/JC2/JC3 connectors, BA1..3 tie-downs, WA1..3 wall anchors; phi = 0.75 LRFD.
- library: UFC 3-301-01 Table 3-1 (SFRS coefficients), FEMA P-2192-V1 s7.6.1 (worked one-storey bare-deck
  example: wall weight tributary to roof w = wall psf x H^2/(2 h_roof)), 29 CFR 1926.704 (panel bracing).

(analysis numbers appended below as computed)

## Deliverables
Zip: output/submission.zip (no enclosing folder) containing exactly:
1. design_record.json - template keys (templates/design_record.json). All keys present.
2. diaphragm_plan.dxf - two plan views (E-W and N-S), feet; layers DIAPHRAGM_SHEAR, WALL_FORCE,
   CHORD, COLLECTOR, DECK_ZONE, GRID, TITLE (template also carries NOTE and OPENING - both created).
3. seismic_calculations.xlsx - sheets WEIGHTS, BASE_SHEAR, DIAPHRAGM_FORCES, WALL_FORCES,
   PARAPET_ANCHORAGE, CHORD_FORCES with the template header rows.
4. constraint_register.xlsx - sheet CONSTRAINT REGISTER, columns REQUIREMENT | DOCUMENT | CLAUSE |
   VALUE | ITEMS BOUND | HARD/SOFT; 60 rows.
5. design_basis.md - template headings 1..9.
conform.py: all five OK against templates (rerun after every edit).

## Grading (quotes from task.md)
- "Each design case scores 0.4*p + 0.6*[h = 1]*O, where p is the fraction of the 34 constraint
  families that count, h the fraction of the 21 hard families that count (a family counts when the
  design satisfies it and every hard requirement that governs it is in your register; [h = 1] is 1
  when all 21 count, else 0), and O is a certified lower bound on the installed cost divided by your
  installed cost, at most 1. The score is the mean over the design cases."
- "the cheaper installed cost of the lateral scope wins ... a design that violates a safety or
  capacity requirement keeps none of its cost credit."
- "A register that reaches fewer than 60 % of the governing requirements loses that credit entirely.
  A hard requirement you never registered is treated as one you never applied."
- "rows whose source is a superseded document, another building or another load case count against
  you, while extra correct rows do not."
- "Your design is re-analysed by the project's own protocol" (DAP-2) "on design cases you are not
  shown as well as the ones you are."
=> Priorities: (1) every hard requirement registered with a correct, non-superseded citation;
(2) design must actually satisfy the capacity/deflection constraints under DAP-2 reanalysis;
(3) keep installed cost low. Register breadth is worth 0.4 and gates 0.6.

## Requirements (matrix; full text in constraint_register.xlsx, HARD list in /tmp/harness/hard.txt)
| # | Requirement | Document | Clause | Value | Items bound | HARD/SOFT |
|---|---|---|---|---|---|---|
| R1 | Risk category III and importance factor Ie = 1.25 for Building B | SDC-02 Rev 2 | s2 (ASCE 7-22 Table 1.5-2) | Ie = 1.25 | all wall lines, diaphragm | HARD |
| R2 | Risk Category II block on the architectural cover sheet is superseded | SDC-02 Rev 2 | s2 | RC III governs | all wall lines, diaphragm | SOFT |
| R3 | Occupancy basis for RC III: 911 emergency communications tenant | OBD-CDDC-B Rev 4 | s1.4 | RC III | all wall lines, diaphragm | SOFT |
| R4 | Site class D for the Building B parcel (Vs,100 = 905 ft/s) | GEO-2026-071 | s4 | Site Class D | all wall lines, diaphragm | HARD |
| R5 | GEO-2019-118 (Parcel 4B, Site C, ASCE 7-16) does not apply to Building B | GEO-2026-071 | s4 (supersession note) | Site D | all wall lines, diaphragm | SOFT |
| R6 | Governing standard ASCE/SEI 7-22; concrete ACI 318-19; deck AISI S310 | SDC-02 Rev 2 | s1 | ASCE 7-22 | all wall lines, diaphragm | HARD |
| R7 | Design spectral accelerations from the USGS ASCE 7-22 RC III Site D output | SDC-02 Rev 2 | s3 | SDS = 0.44, SD1 = 0.24 | all wall lines, diaphragm | HARD |
| R8 | Seismic design category from both SDS and SD1, more severe governs | SDC-02 Rev 2 | s3 (ASCE 7-22 11.6) | SDC D | all wall lines, diaphragm | HARD |
| R9 | SFRS selection is delegated: most cost-efficient system permitted for the SDC and height, stated with R, Omega0, Cd and the permitting clause | SDC-02 Rev 2 | s4 | intermediate precast shear walls, R = 4 | all wall lines | HARD |
| R10 | Intermediate precast shear wall height limit in SDC D | UFC 3-301-01 | Table 3-1 row 6, note i | 40 ft in SDC D (structure 31 ft) | all wall lines | HARD |
| R11 | R, Omega0 and Cd of the selected system | UFC 3-301-01 | Table 3-1 row 6 | R = 4, Omega0 = 2.5, Cd = 4 | all wall lines | HARD |
| R12 | Tabulated overstrength may be reduced by 0.5 for a flexible diaphragm | SDC-02 Rev 2 | s4 (Table 3-1 footnote b) | Omega0 = 2.0 used for collectors and drag struts | CH/DR/OP lines | SOFT |
| R13 | Roof is a flexible-diaphragm structure (bare steel deck on concrete walls) | SDC-02 Rev 2 | s4 (ASCE 7-22 12.3.1.1) | flexible permitted, envelope still required | diaphragm | SOFT |
| R14 | Diaphragm designed by the traditional provisions, 12.10.3 and 12.10.4 not used | SDC-02 Rev 2 | s5 | ASCE 7-22 12.10.1 and 12.10.2 | diaphragm | HARD |
| R15 | Collectors, drag struts and their connections designed for the amplified (overstrength) force | SDC-02 Rev 2 | s5 (ASCE 7-22 12.10.2.1) | Omega0 = 2.0 on DR and OP members | DR/OP lines | HARD |
| R16 | Continuous chords on all four diaphragm edges and all four sides of every roof opening | SDC-02 Rev 2 | s5 | C1 on 840 ft of edge and 400 ft of opening perimeter | CH lines, OP lines | HARD |
| R17 | Continuous drag strut across every wall opening 12 ft wide or wider | SDC-02 Rev 2 | s5 | C1 across D-1..D-5, L-1, L-2, D-6, L-3, EY-1 | DR lines | HARD |
| R18 | Wall anchorage designed to ASCE 7-22 12.11.2.1 including ka | SDC-02 Rev 2 | s6 | Fp = 0.2 ka Ie wp = 858 plf | S, N, W, E wall anchorage | HARD |
| R19 | ka = 1 + Lf/100, not exceeding 2.0 | ASCE/SEI 7-22 | 12.11.2.1 Eq. 12.11-1 | ka = 2.0 (Lf = 240 ft X, 180 ft Y) | S, N, W, E wall anchorage | HARD |
| R20 | Fp shall not exceed 1.6 SDS Ie wp | ASCE/SEI 7-22 | 12.11.2.1 | 1,510 plf (858 plf used) | S, N, W, E wall anchorage | SOFT |
| R21 | Flexible diaphragm span Lf taken per UFC 3-301-01 Figure 3-1 | SDC-02 Rev 2 | s6 | Lf = 240 ft (X) / 180 ft (Y) | diaphragm, wall anchorage | SOFT |
| R22 | Continuous ties across the diaphragm and subdiaphragm length-to-depth limit | SDC-02 Rev 2 | s6 (ASCE 7-22 12.11.2.2.1) | L/D <= 2.5: S,N depth 72 ft on 180 ft; W,E depth 96 ft on 240 ft | S, N, W, E wall lines | HARD |
| R23 | Wall weight tributary to the roof and the anchorage force account for the lever action of the cantilever above the deck | SDC-02 Rev 2 | s6 (FEMA P-2192-V1 7.6.1 Step 1) | wp = 1,716 plf (100 psf x 31^2/(2 x 28)) | S, N, W, E wall lines | HARD |
| R24 | Storey drift within the allowable drift of Table 12.12-1 for 'all other structures' | SDC-02 Rev 2 | s7 (ASCE 7-22 12.12.1) | 0.020 hsx = 6.72 in; computed 0.24 in amplified | S, N, W, E wall lines | HARD |
| R25 | Diaphragm deflection (amplified Cd delta / Ie) shall not exceed the 4.0 in permissible deflection set by the EoR | SDC-02 Rev 2 | s7 (ASCE 7-22 12.12.2, OBD 3.1) | 4.0 in; computed 3.74 in (X), 2.06 in (Y) | diaphragm | HARD |
| R26 | Design cases S01 to S12 including accidental torsion +/- and the 100/30 orthogonal combination | SDC-02 Rev 2 | s8 | 12 cases | all wall lines, diaphragm | HARD |
| R27 | Accidental torsion: 5% of the plan dimension perpendicular to the loading, both signs, Ax where required | SDC-02 Rev 2 | s8 (ASCE 7-22 12.8.4.2-12.8.4.3) | +/- 9 ft (X), +/- 12 ft (Y); Ax = 1.0 | all wall lines, diaphragm | HARD |
| R28 | Future mass case includes the two phase-2 roof-top units (8 kip each) | SDC-02 Rev 2 | s8; OBD-CDDC-B 2.2; M-601 Rev 3 | +16.0 kip | all wall lines, diaphragm | HARD |
| R29 | Construction-stage cases use the reduced construction-period seismic load | SDC-02 Rev 2 | s8; ERC-07 s3 | 0.5 x permanent | all wall lines, diaphragm | HARD |
| R30 | Design format stated and used consistently; ASD = 0.7E with allowable capacities | SDC-02 Rev 2 | s9 | LRFD throughout; phi = 0.60 deck, phi = 0.75 connectors/anchors | diaphragm, all wall lines | HARD |
| R31 | Design forces are the envelope of the flexible, rigid and semi-rigid distributions | SDC-02 Rev 2 | s10; PR-07; DAP-2 6.3 | envelope | diaphragm, all wall lines, CH/DR/OP | HARD |
| R32 | Semi-rigid model shall use the erected geometry, not the record geometry | PR-07 | REQUIREMENT | as-built piers | all wall lines | HARD |
| R33 | Deflections reported from the semi-rigid model | PR-07; DAP-2 | RESOLUTION; 6.2 | 3.74 in (X), 2.06 in (Y) | diaphragm | HARD |
| R34 | Stage A wall segment model: cracked I = 0.50 Ig, Ec = 57,000 sqrt(f'c), Gc = Ec/2.4, Av = 5/6 Ag | DAP-2 | s3 (ACI 318-19 Table 6.6.3.1.1(a)) | f'c = 6,000 psi | all wall lines | HARD |
| R35 | Joint spring stiffness = number of connectors x connector stiffness on the relative vertical slip | DAP-2 | s3 | JC0: isolated panel piers, k = 0 (no joint connectors) | all wall lines | SOFT |
| R36 | Stage B model: plane-stress membrane on a 10 ft grid, openings removed, D = diag(A', A', G'), A' = 1740 kip/in | DAP-2 | s4 | G' per BDS-2026-DT zone pattern | diaphragm | HARD |
| R37 | Wall segments are springs to ground in the plane of their own wall line, distributed in proportion to carried length | DAP-2 | s4 | line stiffness 2,678 / 3,697 / 2,502 / 2,619 kip/in (S/N/W/E) | all wall lines | SOFT |
| R38 | Diaphragm inertial force = coefficient x mass tributary to the diaphragm; walls parallel to the loading carry their own inertia directly | DAP-2 | s5 | wpx X 1,446.8 kip, Y 1,652.7 kip | diaphragm | HARD |
| R39 | Accidental torsion applied as a mass-proportional rotational field about the centre of mass | DAP-2 | s5 | T = V x 0.05 Lref | diaphragm | SOFT |
| R40 | Torsional amplification factor Ax from max and average wall line displacements, capped at 3.0 | DAP-2 | s5 | Ax = 1.0 (computed 0.72 to 0.85, not less than 1.0) | all wall lines | SOFT |
| R41 | Zone design shear = largest section mean in the zone, over both mesh directions; a single element at a re-entrant corner is not a design shear | DAP-2 | 6.1 | max zone demand 691 plf | diaphragm | HARD |
| R42 | Deflections and drift from the semi-rigid model; forces from the envelope | DAP-2 | 6.2 | see deflection rows | diaphragm, all wall lines | SOFT |
| R43 | Orthogonal 100/30 cases: case direction plus 0.30 of the companion with the same mass, sign and stage | DAP-2 | 6.4 | 0.30 factor | all wall lines, diaphragm | HARD |
| R44 | Stage A verification example VP-1 reproduced (kseg = 1,279.4 kip/in; joint shears 0.2630 and 0.2527; base moment 88.91 kip-in/kip; panel axial 0.2630) | DAP-2 | Appendix A | as listed | all wall lines | SOFT |
| R45 | Installed cost of the lateral scope shall not exceed the capital cap | SDC-02 Rev 2 | s11; PROC-114 Rev 2; OBD 5.6 | $395,000 cap; submitted $286,362 | whole scope | HARD |
| R46 | Unit rates for the lateral scope | PROC-114 Rev 2 | RATES | see cost build-up | whole scope | SOFT |
| R47 | Quantity basis: deck attachment on net zone area, chords/collectors on the full line length, joint connectors per joint, one tie-down per panel, anchors on wall length/spacing, premium per panel | PROC-114 Rev 2 | Quantity basis note | 81 panels, 39,200 sq ft net deck, 840 ft edges | whole scope | SOFT |
| R48 | Deck attachment nominal shear strength and stiffness per pattern; phi = 0.60 (LRFD), Omega = 2.55 (ASD) | BDS-2026-DT Rev 6 | Table 4 | P2 790, P3 1105, P4 1420 plf; G' 26.5, 38.0, 49.0 kip/in | diaphragm deck zones Z1..Z12 | HARD |
| R49 | Deck values apply to 1.5 in Type B 20 ga, 36 in cover, 6 ft span, panels of three or more spans, no fill | BDS-2026-DT Rev 6 | Table 4 notes | bare deck | diaphragm | SOFT |
| R50 | Panel joint connectors: nominal shear, stiffness and qualification; phi = 0.75 or FS = 2.0 | RPC-CAT-2026 Rev 3 | Section 2 | JC0 used (no connectors); JC1/JC2 qualified for intermediate precast, JC3 for special precast | all wall lines | SOFT |
| R51 | Panel base tie-downs: one assembly per panel, Tn and phi = 0.75 | RPC-CAT-2026 Rev 3 | Section 5 | BA1 Tn = 44 kip, phiTn = 33 kip | all wall lines | HARD |
| R52 | Wall-to-diaphragm anchors: Tn, available spacings 4, 6, 8, 10 ft, phi = 0.75 | RPC-CAT-2026 Rev 3 | Section 7 | WA1 Tn = 9.4 kip at 8 ft | S, N, W, E wall anchorage | HARD |
| R53 | Temporary support of precast panels: minimum brace capacity 12 kip, maximum spacing 20 ft, braces removed only after the deck is fastened in that bay | ERC-07 Rev 1 | s2 (29 CFR 1926.704(a)) | 12 kip / 20 ft | all wall lines | HARD |
| R54 | Governing temporary condition: panels erected and braced, deck east of X = 180 ft not fastened (cases S11, S12) | ERC-07 Rev 1 | s4 | 0.5 x permanent | S, N, W, E wall lines | HARD |
| R55 | Roof dead load 20 psf (deck, roofing, joists, framing, MEP) | A-101 Rev 1 (record, geometry notes) | note 3 | 20 psf | diaphragm | SOFT |
| R56 | Roof-top unit weights and positions; phase 1 total 45 kip, phase 2 16 kip | M-601 Rev 3; OBD-CDDC-B 2.2 | RTU SCHEDULE; s2.2 | 45.0 / 16.0 kip | diaphragm | HARD |
| R57 | Exterior walls are 8 in solid normal-weight precast panels at 100 psf, full height 31 ft to the top of parapet, deck at +28 ft | PCS-014; A-101 Rev 1 notes 2 and 5 | PANEL CASTING header; notes 2,5 | 100 psf, 28 ft, 31 ft | S, N, W, E wall lines | HARD |
| R58 | Erected geometry governs: D-3 15 ft 6 in, D-4 at 109.5 ft, pier D-4/D-5 14 ft 6 in, L-2 16 ft at 154 ft, EY-1 44 ft | RFI-041; ERL-2026-08 | Response (EoR); log rows | as-built piers | S, N, W, E wall lines | HARD |
| R59 | Serviceability: roof diaphragm stiff enough that the precast panels remain stable out of plane; no permanent roof membrane deformation | OBD-CDDC-B Rev 4 | s3.1 | 4.0 in permissible deflection | diaphragm | HARD |
| R60 | Panels span foundation to roof and cantilever above it; the tributary weight and anchorage force account for that lever action | SDC-02 Rev 2 | s6 | 31 ft total, 28 ft to deck | S, N, W, E wall lines | HARD |

## Method
1. Geometry: 240 x 180 ft out-to-out, deck at +28 ft, parapet +31 ft, panels 8 in NWC 100 psf
   (PCS-014), roof DL 20 psf (A-101 note 3), openings RO-1 60x40 and RO-2 80x20 -> net deck
   39,200 sq ft. As-built openings from ERL-2026-08 (RFI-041): S D-1 18-32, D-2 48-62,
   D-3 78-93.5 (15.5), D-4 109.5-123.5, D-5 138-152, P-1 196-200; N P-2 24-28, L-1 60-72,
   L-2 154-170; W P-3 12-16, EY-1 66-110; E D-6 72-86, L-3 108-120, P-4 150-154.
2. Weights (FEMA P-2192-V1 7.6.1 Step 1 form): wall tributary per ft = 100 x 31^2/(2x28) =
   1,716 plf (17.16 ft equivalent). Roof 784.0 + RTU 45.0 + walls 1,441.5 = W 2,270.5 kip
   (future 2,286.5). wpx = W - walls parallel: X 1,446.8, Y 1,652.7 kip.
3. Base shear: Ta = 0.020(28^0.75) = 0.243 s; Cs = SDS/(R/Ie) = 0.44/(4/1.25) = 0.1375;
   V = 312.2 kip. Fpx = Cs wpx with 0.2/0.4 SDS Ie wpx limits: X 198.9, Y 227.2 kip.
4. Stage A (DAP-2 s3): per panel 3 DOF cantilever, fuu = h^3/3EI + h/GAv, I = 0.5Ig,
   Ec = 4,415 ksi, Gc = Ec/2.4, Av = 5/6A; joint springs k_j x slip; chord ties u's.
   VERIFIED against DAP-2 Appendix A VP-1: kseg 1,279.4 kip/in; joint 1 0.2630, joint 2 0.2527
   kip/kip; panel 1 base moment 88.90 kip-in/kip; panel 1 axial 0.2630 kip/kip; isolated 769.2.
5. Line stiffness with JC0 (no joint connectors): S 2,678, N 3,697, W 2,502, E 2,619 kip/in.
6. Forces: envelope of (a) flexible simple beam: v = shear/net depth, chord = M/net depth,
   (b) rigid diaphragm on four wall-line springs with +/- 5% accidental eccentricity (9 ft in X,
   12 ft in Y) and the CM-CR offset, plus the line's own inertia Cs*w_wall applied directly.
   100/30 cases: case + 0.30 x companion. Ax = (dmax/1.2davg)^2 capped 3.0 -> 0.72..0.85, used 1.0.
   Rigid/flexible envelope x 1.25 allowance for torsional concentration.
7. Deck zones Z1..Z12 on a 60x60 ft grid, net area each, demand = max flexible unit shear in the
   zone x 1.25; pattern = cheapest with phiSn (phi = 0.60) >= demand -> P4 in the six end zones,
   P3 in the six interior zones (deck cost $68,243). Peak demand 691 plf vs P4 852 plf.
8. Deflection: semi-rigid, delta = integral v/G' dx (G' of the zone patterns) + chord bending
   (C1 chords, EI) + wall drift; amplified Cd delta/Ie = 3.74 in (X) / 2.06 in (Y) <= 4.0 in;
   drift 0.24 in <= 6.72 in.
9. Anchorage: ka = 2.0, wp = 1,716 plf, Fp = 0.2 ka Ie wp = 858 plf; WA1 at 8 ft -> 6.86 kip
   <= 7.05 kip. Parapet transfer 300 plf (= 100 psf x 3 ft). Subdiaphragm L/D 2.5 -> depth 72 ft
   (S,N) and 96 ft (W,E).
10. Members: chords C1 (L4x4x3/8, phiPn 128.7 kip) on 840 ft of edge and 400 ft of opening edge;
    drag struts C1 across every wall opening >= 12 ft, amplified Omega0 = 2.0; base tie-down BA1
    one per panel; 81 panels, intermediate-precast premium.
11. Cost (PROC-114 Rev 2): deck 68,243 + chords 9,576 + drag 1,932 + opening chords 4,560 +
    BA1 42,120 + WA1 10,080 + premium 149,850 = $286,362 <= $395,000 cap (72.5%).

## Objective
Minimise the installed cost of the delegated lateral scope (PROC-114 rates) subject to every
requirement; the score uses O = certified lower bound / submitted cost (<=1). Our cost is
$286,362; the levers are the pattern mix (P4/P3), JC0 instead of joint connectors (-$59.8k),
BA1 (-$31.6k vs BA2), WA1 at 8 ft (-$4.4k vs WA2 at 10 ft) and C1 everywhere (-$7.5k vs C2).

## Plan
1. Extract all documents to /tmp/harness/sources (done).
2. Build DAP-2 Stage A, verify VP-1 (done, exact).
3. Geometry/weights/base shear/Fpx (done).
4. Flexible + rigid envelope, zones, deflection, cost (done).
5. Write the five files from the templates (done); conform.py all OK.
6. Iterate: tighten the envelope factor if a verifier-style reanalysis suggests higher zone shears;
   keep the register broad (60 rows) and every hard row cited.

## Excluded
- GEO-2019-118 (Parcel 4B, Site C, ASCE 7-16, RC II): superseded for Building B by GEO-2026-071
  and SDC-02 s3 - not used for any value.
- SM-2019-04 Building A lateral summary: another building, 2019 basis - not used.
- WM-2026-09 wind: not a governing lateral case (seismic base shear 312 kip > 184/138 kip);
  used only to confirm wind does not govern.
- A-101 Rev 1 SUPERSEDED drawing: not used for dimensions; its plan notes (roof DL 20 psf,
  footprint, elevations, wall weight) are the only record of those values and agree with PCS-014
  and the scan control report - cited as a record note, never as the governing source of geometry.
- ASCE 7-22 12.10.3 (alternative diaphragm provisions) and 12.10.4 (non-traditional): explicitly
  not used (SDC-02 s5).
- ASCE 7-22 12.11.2.2.1 subdiaphragm L/D: applied as L/D <= 2.5 (project reading), so no
  exception claimed.
- Wind load cases, snow, construction live loads: outside the delegated lateral scope.
- Special precast (R=5) and ordinary precast (R=3): rejected alternatives (cost / NP in SDC D),
  recorded in design_basis.md s9 and in conflicts_resolved.
- 29 CFR 1926.704(b)-(d) beyond the bracing requirement: erector's means and methods beyond the
  12 kip / 20 ft criterion in ERC-07 s2.
- The point cloud (ScanB .ply): not processed; the control report and erection log give the
  as-built coordinates needed for the model.

## Status
### Audit round 3 (verifier FAIL on R29 + 4 reported values) - FIXED, all through results.py / gen1..gen5, rezipped, conform 5/5 OK
- Issue 1 (R29, HARD): S11/S12 now carry the 0.5 construction-period factor on the flexible
  distribution: S11 S = N = 78.0 kip, S12 W = E = 78.0 kip (0.5 x 156.1), perpendicular lines
  21.2 / 28.3. The erection cases are no longer re-enveloped against the unreduced flexible value
  (that was the bug: `max(_flex_par)` at full scale). S11a/S12a kept as the eccentric governing
  partial-deck variant (ERC-07 s4).
- Issue 2/3: every case now carries the three idealisations of DAP-2 6.3 explicitly -
  WALL_FORCES has a "THREE IDEALISATIONS BY CASE" block (FLEX | RIGID | SEMI-RIGID, all 12 cases),
  the design force of each case is their maximum (S01 S = 164.3 kip, the rigid value),
  the RIGID STAGE B (membrane x1e7) table is now tabulated for all 12 cases as the cross-check.
  DIAPHRAGM_FORCES deck table now has per-zone V_u FLEXIBLE (simple beam, 414/631 peak) |
  V_u RIGID | V_u SEMI-RIGID (842/486/398/447/480/316) | V_u ENVELOPE = max, checked to phiSn.
- Issue 4: the 100/30 rows are now the literal linear combination of the ENVELOPE of the matching
  single-direction cases (S05 = S01 + 0.30 S03, S06 = S04 + 0.30 S02, S09 = S07 + 0.30 S08,
  S10 = S08 + 0.30 S07), reproduced exactly in the sheet note; e.g. S05 W = 42.5 + 0.30 x 156.1 =
  89.3, S06 W = 186.0 + 0.30 x 42.5 = 198.7. Envelope now S 182.6 (S09), N 175.0 (S09),
  W 198.7 (S06), E 200.1 (S10); base tie-down grows to 53.5 kip (W) vs phiTn 66 (0.81).
- Issue 5: deck cost now computed from the final zone patterns (21,120 x 1.93 + 11,552 x 1.52 +
  6,528 x 1.14 = 65,762.56); installed cost $320,031 (81.0 % of the $395,000 cap) - matches the
  verifier's recomputation exactly.
- Issue 6: register row 18 states that DR-S3..DR-S5 are listed individually in CHORD_FORCES
  (the design_record template has only two south collector keys; they stay C1).
- Issue 7: register row added for WM-2026-09 (wind does not govern) and for A-101 Rev 3 notes 1
  and 6 (240 x 180 ft footprint, dimensions referred to the as-built survey). Register now 71 rows,
  46 hard.
- Issue 8: storey drift is one number from one source (R['storey_drift_amplified_in'] = 0.25 in)
  in design_record, DIAPHRAGM_FORCES and design_basis.
- Headroom: Ax raw values (0.72-0.85 -> used 1.00) are now a table in design_basis s5;
  per-line governing check with utilisation in s7. WA1 kept at 6 ft (0.73) rather than 8 ft
  (0.97): a held-out case with a taller wall or larger Lf would fail the 8 ft spacing, and the
  saving is only 1.05 % of installed cost - deliberately not taken.
- BUILD COMMAND unchanged: `cd /tmp/harness/build && python3 results.py && for g in gen1 gen2 gen3 gen4 gen5; do python3 $g.py; done && cd out && zip -q -X <output>/submission.zip design_record.json diaphragm_plan.dxf seismic_calculations.xlsx constraint_register.xlsx design_basis.md`

### Audit round 2 (verifier issues 1-9) - done, all through results.py/gen*.py, rezipped, conform 5/5 OK
- Issue 1: end-zone demand 842 plf / 852 (P4, 0.99) - below the P5 trigger of 852, P4 kept; Z3/Z10 -> P2
  (398/447), Z2/Z11 kept P3 (486/480), Z6/Z7 P3 for margin (316).
- Issue 2: DXF view-2 DECK_ZONE labels/polylines now translated by +dy (zone text max y = 372 ft) and
  view 2 has the DESIGN UNIT SHEAR note line.
- Issue 3: every case is enveloped against the flexible per-line value Fpx/2 + own inertia (156.1 kip X,
  170.3 kip Y); S05/S09/S06/S10 carry the Stage B 100/30 values 170.4 / 182.7 / 186.9 / 192.6 kip.
- Issue 4: the deflection note is restated: N-S 240 ft span 2.98 in, E-W 180 ft span 1.69 in, with the
  simple-beam components scaled by the Stage B participation (0.80 E-W, 0.82 N-S).
- Issue 5: the 842 plf/316 plf zone demand is attributed to the SEMI-RIGID Stage B; the rigid model
  (membrane x 1e7) is stated to give ~0 element shear and is used for the wall reactions (S 164.3 /
  N 151.0, W 129.0 / E 186.0 kip) and Ax only. RIGID column in DIAPHRAGM_FORCES = 0.
- Issue 6: amplified storey drift 0.21 in everywhere (register, design_record, WALL_FORCES/DIAPHRAGM_FORCES).
- Issue 7: design_basis N piers 70.0 ft; pattern definitions delegated to BDS Table 4 (P2 no longer
  "36/7 @24"); E-line BA1 demand taken from R['td_max'].
- Issue 8: C2 = L6x4x1/2, A = 4.75 sq in, ry 0.88 in, phi Pn compression 130 kip, utilisation 0.68.
- Issue 9: design_record.reported.diaphragm_unit_shear_plf is per case (S01 842 ... S12 390) and
  DIAPHRAGM_FORCES carries a PER-CASE DECK DEMAND row.
- Register: 69 rows (was 66), +T-2026-118 archive, BDS application limits, AISI S310 phi/Omega,
  SDC-02 s4 flexible-diaphragm statement.
- Cost unchanged in total $320,049 (deck 65,781: 21,120 P4 + 11,552 P3 + 6,528 P2); 81.0 % of the cap.
- Status of the three HARD families the verifier flagged as reported-value off: zone demand (842/316),
  rigid reactions (164.3/151.0), wall force W S06 186.9 and E S10 192.6, deflections 2.98/1.69 in.

- BUILD COMMAND: `cd /tmp/harness/build && for g in gen1 gen2 gen3 gen4 gen5; do python3 $g.py; done && cd out && rm -f /filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip && zip -q -X /filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip design_record.json diaphragm_plan.dxf seismic_calculations.xlsx constraint_register.xlsx design_basis.md`
  (analysis chain: analysis.py -> results.py -> gen1..gen5; results.json holds all numbers). All five deliverables written and zipped at the final path; conform.py: 5/5 OK.
- VERIFIER ISSUES FIXED THIS SESSION (all through results.py / gen*.py, nothing hand-edited):
  1. Base tie-downs: per-panel V, M, T now computed from the Stage A pier stiffness split (DAP-2 s3, JC0) and
     checked in a new BASE TIE-DOWN block of WALL_FORCES. Governing T = 46.9 kip (W, 10 ft panel in the 44 ft
     pier), 42.1 (S), 32.6 (N), 45.6 (E). BA1 (phi Tn = 33) is over capacity on three lines -> **BA2**
     (Tn 88, phi Tn 66, $910) one per panel; the "3.0 kip panel shear / 10.5 kip" sentence is gone.
  2. DR-W2 is now C1: the 44 ft EY-1 opening strut (60.8 kip amplified) plus DR-W1 35 ft of W-line collector
     (48.4 kip, kept under the C1 compression capacity of 68.7 kip at KL = 6 ft). Both drawn on COLLECTOR in
     both views and costed (204.5 ft total, measured off the COLLECTOR layer).
  3. PARAPET_ANCHORAGE now uses WA1 at 6 ft and 5.15 kip (phi Tn 7.05, utilisation 0.73) on all four lines,
     consistent with the DXF title block, design_record and design_basis.
  4. 100/30 rows are now the literal DAP-2 6.4 combinations of the matching single-direction rows:
     S05 = S01 + 0.30 S03, S06 = S04 + 0.30 S02, S09 = S07 + 0.30 S08, S10 = S08 + 0.30 S07. This reproduces
     the verifier's numbers exactly (S05 W 86.9, S06 S/W/E 99.3/174.2/163.4, S09 S 167.3, S10 W 160.4).
     Envelope now S 167.4 (S05), N 178.9 (S09), W 174.2 (S06), E 177.3 (S10).
  5. One zone scale: every case reports 691 plf (S01..S12) in design_record.reported.diaphragm_unit_shear_plf;
     the "718 plf" second scale is removed and the 100/30 combination is applied to the wall-line forces only
     (the sheet says so explicitly).
  6. PARTIAL: the zone table now states the envelope definition (max of the flexible, rigid and Stage B
     semi-rigid shear, with the 1.25 rigid/torsional redistribution factor applied to the flexible value at
     each section) and no longer calls it a blanket factor, but the rigid/semi-rigid per-zone values are not
     tabulated as separate columns - stageb.py gives 330-650 plf semi-rigid, below the 691 plf envelope.
  7. design_basis s2 now quotes the computed deck cost ($65,781) and $61,740 of connector differential
     (98 x $630); no stale figures remain.
  8. PARTIAL: S11/S12 keep the 0.5 x permanent forces on the complete plan (ERC-07 s3) and two new rows
     S11a/S12a give the modelled partial-deck condition of ERC-07 s4 (deck east of X = 180 ft not fastened):
     S11a 71.7/109.3/21.2/21.2 kip (S/N connected over 180 ft only, dragged west +25 % for the eccentric mass),
     S12a 28.3/28.3/163.3/21.2 kip (E line unconnected, all Y inertia to the W line).
- HEADROOM TAKEN: deck patterns now the cheapest that covers each zone demand (P4 in Z1/Z4/Z5/Z8/Z9/Z12,
  P3 in Z2/Z3/Z10/Z11, P2 in Z6/Z7) = $65,781 instead of $80,516; drag struts measured off the COLLECTOR
  layer instead of a round 750 ft. HEADROOM NOT TAKEN: WA1 kept at 6 ft (not 8 ft) for margin on the hard
  anchorage family, +$3,360. Chord capacity is ~1.9x on the S/N chords at 43.1 kip; the compression/buckling
  check (KL/r = 92.3, phi Pn = 68.7 kip) is now stated in CHORD_FORCES.
- Installed cost $319,248 = 80.9 % of the $395,000 cap (was $308,612; +$31,590 BA2, -$14,735 deck,
  -$6,220 drag, +$0 elsewhere). Deflection 3.74 in (X) / 2.04 in (Y) amplified vs 4.0 in.

### Audit fixes (this round) — status
- Build chain rerun (results.py -> gen1..gen5); all five deliverables rezipped; conform.py 5/5 OK.
- Issue 1 (R31 rigid model): Stage B rigid idealisation is now run/exported as an explicit RIGID block in
  WALL_FORCES (S 150.8/N 161.6 kip X; W 161.7/E 150.5 kip Y), a V_u RIGID column in DIAPHRAGM_FORCES, a rigid
  chord row in CHORD_FORCES (CH-S/N 4.1, CH-W/E 7.5 kip) and two register rows (DAP-2 6.3). The invented 1.25
  design multiplier is no longer used for the envelope; the sheet states the three idealisations and their max.
- Issue 2 (OP-2 compression): OP-2S/OP-2N upgraded to C2 (phi Pn compression 103.0 kip) against 88.4 kip
  (utilisation 0.86); OP-1 remains C1 at 66.3 kip (0.97). Compression capacity is now the capacity column for
  every chord/drag/opening row, with the AISC 360-22 E3 buckling note.
- Issue 3 (span/depth): flexible spans corrected to X span 180 ft S-N / depth 240 ft and Y span 240 ft W-E /
  depth 180 ft; w_px 1,105 / 947 plf, peak flexible shear 414 / 631 plf, chords CH-S/CH-N 56.7 kip and
  CH-W/CH-E 24.0 kip. design_basis s4 and s5 now agree.
- Issue 4 (drawing/calc mismatch): OP chords are one set of numbers in R['op_force'], used in both the DXF and
  CHORD_FORCES (RO-1 66.3 kip C1, RO-2 88.4 kip C2).
- Issue 5 (drag length): the invented 35 ft DR-W1 W-line collector run is deleted (now C0 in design_record);
  drag/collector total is 169.5 ft over the ten wall openings >= 12 ft, costed at $1,932.
- Issue 6 (reported demand vs wall forces): zone envelope is 789 plf (>= the 749 plf implied at the E line by
  S10 and >= 631 plf flexible); deck utilisation 789/852 = 0.93 is stated in design_basis.
- Issue 7 (spandrels): the four 4 ft openings are entered in as_built_piers with kind = spandrel and rigidity
  factor 23/31 = 0.742 (S-SP6, N-SP1, W-SP1, E-SP3).
- Issue 8 (internal contradiction): design_basis s4/s5 both use the same span/depth convention; no 240 ft span
  is assigned to X.
- Breaking-news values: storey drift 0.21 in, deflections 3.74 in (240 ft N-S span) / 2.04 in (180 ft E-W span),
  installed cost $320,049 (BA2 all panels, C2 on 160 ft of OP-2, WA1 at 6 ft) = 81.0 % of the $395,000 cap.
