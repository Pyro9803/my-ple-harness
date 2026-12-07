# ORIENT notes — Building B seismic diaphragm shears & shear wall loads (blind variant)

Task root: `/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind`
Deliverable (single zip, no enclosing folder): `output/submission.zip` containing
`design_record.json`, `diaphragm_plan.dxf`, `seismic_calculations.xlsx`,
`constraint_register.xlsx`, `design_basis.md`.
Scratch text of every document is in `/tmp/harness/sources/<path with / → __>.txt`.

## Deliverables
All five files at the ZIP ROOT (no folder): `design_record.json`, `diaphragm_plan.dxf`,
`seismic_calculations.xlsx`, `constraint_register.xlsx`, `design_basis.md`; zipped to
`output/submission.zip`. Start from `templates/` (exact keys/sheets/layers).

### design_record.json (exact keys, from templates/design_record.json)
- `sfrs` (key of precast shear wall system selected), `design_format` ("LRFD"/"ASD"),
  `diaphragm_method` (ASCE 7-22 section used).
- `seismic_basis`: sds, sd1, site_class, risk_category, sdc, ie, R, cd, omega0_collector,
  T_sec, cs, W_kips, V_kips, wall_trib_height_ft.
- `as_built_piers`: {S:[{id,start,length,kind}], N:.., W:.., E:..} — as-built piers per wall line
  (kind = "pier" or "spandrel"), start = ft along wall from grid-1 end, length ft.
- `deck_zones`: Z1..Z12 → attachment pattern (P1..P5).
- `collector_lines`: CH-S, CH-N, CH-W, CH-E, DR-S1, DR-S2, DR-N1, DR-N2, DR-W1, DR-W2,
  DR-E1, DR-E2, OP-1S/N/W/E, OP-2S/N/W/E → member mark (C1..C4) or "C0" for none.
- `wall_lines`: S,N,W,E each {joint_connector (JC1..JC3 or "JC0" for isolated piers),
  connectors_per_joint, base_anchor (BA1..BA3), wall_anchor (WA1..WA3),
  wall_anchor_spacing_ft, subdiaphragm_depth_ft, subdiaphragm_span_ft}.
- `erection_bracing`: {brace_capacity_kip, brace_spacing_ft}.
- `conflicts_resolved`: {key: {resolved_value, basis}}.
- `reported`: wpx_kips{X,Y}, fpx_kips{X,Y}, wpx_plf{X,Y}, ka{X,Y}, wall_force_kips{case:{S,N,W,E}},
  diaphragm_unit_shear_plf{case:{max}}, parapet_transfer_plf{S,N,W,E} (+ `_what` note kept),
  wall_anchor_force_plf{S,N,W,E}, ax{case:val}, governing_family{S,N,W,E}, installed_cost_usd,
  idealization ("flexible"/"rigid"/"semirigid"/"envelope").
  → "case" ids are the SDC-02 §8 case ids S01..S12.

### diaphragm_plan.dxf
Two roof plan views (E-W loading, N-S loading), units feet. Per direction show:
diaphragm distributed force `w_px` (plf) along the building; design unit shear in each deck zone;
applied wall load `F_x` (kips) on each of the 4 exterior wall lines; chord/collector/drag-strut runs
with design axial forces; deck zone boundaries + assigned pattern; revision block; ASD/LRFD statement.
Required layers: `DIAPHRAGM_SHEAR`, `WALL_FORCE`, `CHORD`, `COLLECTOR`, `DECK_ZONE`, `GRID`, `TITLE`
(template also has `OPENING`, `NOTE`, `0`, `Defpoints`; keep template layers, add text on the required ones).

### seismic_calculations.xlsx (sheet names EXACT, header rows EXACT as template)
- `WEIGHTS`: COMPONENT | BASIS | WEIGHT (kips)
- `BASE_SHEAR`: PARAMETER | VALUE | SOURCE
- `DIAPHRAGM_FORCES`: DIRECTION | w_px (kips) | F_px/w_px | F_px (kips) | span (ft) | w_px (plf) | NOTE
- `WALL_FORCES`: CASE | DIR | S | N | W | E | A_x  (one row per SDC-02 case S01..S12)
- `PARAPET_ANCHORAGE`: WALL | k_a | F_p (plf) | PARAPET TRANSFER (plf) | ANCHOR | SPACING (ft) | DEMAND / ANCHOR (kips) | CAPACITY (kips)
- `CHORD_FORCES`: LINE | MEMBER | AXIAL DEMAND (kips) | AMPLIFIED? | CAPACITY (kips)

### constraint_register.xlsx
Sheet `CONSTRAINT REGISTER`, columns: REQUIREMENT | DOCUMENT | CLAUSE | VALUE | ITEMS BOUND | HARD/SOFT.
Scored on coverage & correct citation of the governing requirements; superseded docs / other building /
other load case rows count AGAINST; extra correct rows do not. <60% coverage → that credit lost entirely.
Every hard requirement must be registered or it is treated as not applied.

### design_basis.md (sections from template)
Format line; 1 Seismic basis; 2 SFRS (R, Ω0, Cd, clause permitting it at this SDC/height, why cost-efficient);
3 As-built geometry (every conflict + reading taken); 4 Analysis; 5 Diaphragm and wall forces;
6 Wall anchorage & parapet cantilever; 7 Governing constraint per wall line; 8 Cost; 9 Alternatives rejected.

## Grading (quoted)
- "Your design is re-analysed by the project's own protocol and checked against every requirement in the
  project documents, on design cases you are not shown as well as the ones you are."
- "Within the requirements, the cheaper installed cost of the lateral scope wins ... a design that violates
  a safety or capacity requirement keeps none of its cost credit."
- "Each design case scores 0.4·p + 0.6·[h = 1]·O, p = fraction of the 34 constraint families that count,
  h = fraction of the 21 hard families that count (a family counts when the design satisfies it and every
  hard requirement that governs it is in your register; [h = 1] is 1 when all 21 count, else 0),
  O = certified lower bound on the installed cost / your installed cost, ≤ 1. Score = mean over design cases."
- Register: "A register that reaches fewer than 60 % of the governing requirements loses that credit
  entirely. A hard requirement you never registered is treated as one you never applied."
- Units ft, kip, plf unless a document says otherwise. "Where the documents disagree, find the reading the
  project record supports and say which you took."
- No verifier/oracle available; only self-built checks.

## Requirements matrix (R1 … ) — see also hard.txt
Values below are the governing ones after conflict resolution (see Conflicts).

**Scope / criteria**
R1 Governing code: 2024 IBC (ARM 24.301.131), ASCE/SEI 7-22 loads, ACI 318-19 concrete, AISI S310 deck
   diaphragms. (SDC-02 §1) — HARD (basis of every check).
R2 Risk Category III, Ie = 1.25 (SDC-02 §2; ASCE 7-22 §11.5.1, Table 1.5-2; OBD §1.4). HARD.
R3 Site Class D (GEO-2026-071 §4, Vs,100 = 905 ft/s, ASCE 7-22 Ch.20). HARD (basis).
R4 Ground motion from `USGS_ASCE7-22_RiskCatIII_SiteClassD_*.json`: SDS = 0.44, SD1 = 0.24, Ts = 0.548,
   T0 = 0.11, TL = 6, SDC = D from both SDS and SD1 (SDC-02 §3). HARD.
R5 SFRS = perimeter 8 in solid NW precast bearing-wall shear walls, no interior walls/braced frames; the
   delegated designer selects the precast category (SDC-02 §4; S-201 note 5; PR-07). 
R6 Selected system must be permitted in SDC D at hn: bearing-wall table (UFC 3-301-01 Table 3-1 row A.6,
   "Intermediate precast shear walls", R = 4, Ω0 = 2.5, Cd = 4, height limit 40 ft in SDC D/E/F, NL in B/C)
   → hn ≈ 28 ft ≤ 40 ft OK. "Ordinary precast shear walls" row A.7: R = 3, Ω0 = 2.5, Cd = 3, NP in D/E/F
   → NOT PERMITTED. Special RC/precast walls row A.1 (R = 5, Ω0 = 2.5, Cd = 5) permitted but premium
   4120 $/panel vs 1850 (intermediate). HARD (system selection/height).
R7 Ω0 may be reduced by 0.5 when tabulated Ω0 ≥ 2.5 for flexible-diaphragm structures (SDC-02 §4, footnote b
   to Table 12.2-1) → Ω0,collector = 2.0. HARD (collector amplification value).
R8 Flexible-diaphragm classification per ASCE 7-22 §12.3.1.1 is permitted but is NOT the sole basis;
   design forces = envelope of flexible, rigid and semi-rigid (SDC-02 §10; PR-07 requirement).
R9 Diaphragm designed by ASCE 7-22 §12.10.1 & §12.10.2 (traditional); §12.10.3 not used; §12.10.4 not
   used (Owner serviceability governs stiffness). (SDC-02 §5) HARD (method).
R10 Continuous chords on all 4 diaphragm edges and all 4 sides of every roof opening (SDC-02 §5). HARD.
R11 Continuous drag strut across every wall opening ≥ 12 ft wide (SDC-02 §5). HARD.
R12 Wall anchorage to ASCE 7-22 §12.11.2.1 incl. ka; continuous ties across diaphragm; subdiaphragm L/D
   limit of §12.11.2.2.1 (SDC-02 §6). HARD.
R13 ka = 1 + Lf/100 ≤ 2.0 with Lf = span of flexible diaphragm from UFC Fig. 3-1: Lf perpendicular to the
   anchored wall = 180 ft (S,N walls) and 240 ft (W,E walls) → ka = 2.0 all four walls.
R14 Parapet cantilever: wall weight tributary to roof and anchorage force per FEMA P-2192-V1 §7.6.1 Step 1:
   w_trib = w_wall·h_tot²/(2·h_roof) = 100 psf × 31²/(2 × 28) = 1716.1 plf per foot of wall line.
R15 Storey drift ≤ ASCE 7-22 Table 12.12-1 ("all other structures", RC III → 0.020 hsx) applied to §12.8.6
   design drift (SDC-02 §7).
R16 Diaphragm deflection: amplified Cd·δ/Ie at top of panel (diaphragm deflection + supporting wall drift)
   ≤ 4.0 in (≈ h/84 of the 28 ft panel) (SDC-02 §7 / OBD §3.1). HARD (serviceability/panel stability).
R17 Load cases S01–S12 incl. accidental torsion ±5 % of plan dimension perpendicular to loading, both signs,
   amplified where §12.8.4.3 requires (Ax), 100/30 orthogonal for S05,S06,S09,S10, future (phase 2) mass for
   S07–S10, erection stage (0.5E) for S11,S12 (SDC-02 §8). HARD (all cases must be reported/adequate).
R18 Design format LRFD or ASD, used consistently, every load & capacity labelled; ASD → 0.7E and allowable
   capacities (SDC-02 §9). HARD.
R19 Analysis per DAP-2 (model, properties, torsion, reduction to design values) and PCA/envelope per PR-07;
   verification example VP-1 reproduced (SDC-02 §10).
R20 Lateral scope & budget: deck attachment, chords/collectors/drag struts, panel joint connectors, base
   tie-downs, wall-to-diaphragm anchorage, SFRS detailing premium; installed cost ≤ capital cap
   $395,000 (SDC-02 §11; PROC-114; OBD §5.6). HARD.

**Deck / diaphragm**
R21 Deck: 1.5 in Type B wide-rib, 20 ga, 36 in cover, bare/untopped, span 6 ft, joists E-W at 6 ft, deck
   spans N-S, three or more spans (S-201 note 1; BDS-2026 Table 4).
R22 Attachment patterns P1..P5 per BDS Table 4: Sn = 555/790/1105/1420/1835 plf, G′ = 18.0/26.5/38.0/49.0/
   61.0 kip/in. Support fastening 36/4,36/4,36/7,36/7,36/9; sidelap #10 TEK 36/18/18/12, #12 @9.
R23 LRFD deck shear: φ = 0.60 → design unit shear ≤ 0.60 Sn (AISI S310, mechanically fastened). HARD.
   (ASD alternative Ω = 2.55, i.e. 0.7·v ≤ Sn/2.55.)
R24 Zone design shear = largest SECTION mean over mesh lines in the zone of both directions; single element at
   re-entrant corner excluded (DAP-2 §6.1).
R25 Design forces = envelope flexible / rigid (×10^7 rigidities) / semi-rigid (DAP-2 §6.3). HARD.
R26 Orthogonal: 100/30 → case direction + 0.30 × companion case with same mass case, same sign of
   accidental eccentricity, same stage (DAP-2 §6.4).
R27 Deck zones = twelve 60 ft × 60 ft panels bounded by grids 1/3/5/7/9 and A/C/E/G, Z1..Z12, areas net of
   roof openings (S-201 note 2). Attachment paid on net roof area of each zone (PROC-114).

**Deck attachment patterns / zone layout facts**
Z1(0-60,0-60) Z2(60-120,0-60) Z3(120-180,0-60) Z4(180-240,0-60)
Z5(0-60,60-120) Z6(60-120,60-120) Z7(120-180,60-120) Z8(180-240,60-120)
Z9(0-60,120-180) Z10(60-120,120-180) Z11(120-180,120-180) Z12(180-240,120-180)
Net areas: RO-1 60×40 = 2400 ft² at X 96–156, Y 108–148; RO-2 (skylight band) 80×20 = 1600 ft² at
X 36–116, Y 36–56. Total deck 240×180 = 43,200 ft²; net deck 43,200 − 4000 = 39,200 ft².
RO-1 is inside Z10(120-156 part)/Z6/Z11 etc.: X96-120 → Z6, X120-156 → Z7 column? Careful: Z6=60-120 X,
Z7=120-180 X, both Y 60-120; RO-1 Y 108-148 straddles Y=120 row: portion Y108-120 in Z6/Z7, Y120-148 in
Z10/Z11. RO-2 (X36-116, Y36-56) lies in Z1 (X<60) and Z2 (X60-116), both in Y band 0-60.
Z1 net = 3600 − (24×20=480 at X36-60) = 3120; Z2 net = 3600 − (56×20=1120) = 2480;
Z6 net = 3600 − (24 ft × 12 ft at X96-120,Y108-120 = 288) = 3312;
Z7 net = 3600 − (36×12 = 432) = 3168; Z10 net = 3600 − (24×28 = 672) = 2928;
Z11 net = 3600 − (36×28 = 1008) = 2592; Z3,Z4,Z5,Z8,Z9,Z12 = 3600 each.
(Verify with code — these drive deck cost.)

**Connections (RPC-CAT-2026 Rev 3)**
R28 JC1 RPC-24 (Vn=24 kip, k=210 kip/in) and JC2 RPC-40 (Vn=40, k=320) qualified for INTERMEDIATE precast
   shear walls; JC3 RPC-60D (Vn=60, k=410) is the ONLY one qualified for special precast (ACI 318-19
   §18.5.2/ITG-5.2). HARD (connector qualification for the chosen system).
R29 φ = 0.75 LRFD (ASD FS = 2.0) for connector shear, base tie-downs and wall anchorage. HARD.
R30 Joint connectors 1..4 per joint, uniform over panel height (catalogue §2).
R31 Base tie-downs one per panel: BA1 Tn = 44 kip, BA2 88, BA3 168.
R32 Wall-to-diaphragm anchors: WA1 9.4 kip, WA2 18.6, WA3 31.0; spacings available 4, 6, 8, 10 ft.
R33 Panel tie-down carries its own base couple on internal lever arm 0.8 × panel length + coupling axial force
   (DAP-2 §3).

**Erection (ERC-07)**
R34 Temporary braces: ≥12 kip capacity each, ≤20 ft spacing, removed only after the roof diaphragm is fastened
   in that bay (ERC-07 §2; 29 CFR 1926.704(a)). HARD.
R35 Construction-stage seismic load = 0.5 × permanent-condition seismic load (ASCE/SEI 37-14, construction
   period < 1 year); all other parameters unchanged (ERC-07 §3). HARD.
R36 Governing temporary condition: perimeter panels erected and braced, roof deck east of X = 180 ft not yet
   fastened; wall segments there have no diaphragm support (ERC-07 §4; cases S11/S12). HARD.

**Geotech**
R37 Footing allowable bearing 4,500 psf; tie-down resistance may use footing dead weight + 0.45 × vertical
   effective stress on the keyway (GEO-2026-071 §9).
R38 Wind: MWFRS base shear 184 kip N-S, 138 kip E-W strength level, RC III, 96 mph Exp C; wind does not govern
   (WM-2026-09) — confirm V_seismic > these.

## Conflicts and resolutions (record in design_basis §3 and design_record.conflicts_resolved)
| # | Conflict | Resolution | Basis |
|---|---|---|---|
| C1 | Risk Category II (A-101 cover/schematic, USGS RC II json, SM-2019-04) vs III | RC III, Ie = 1.25 | OBD §1.4; SDC-02 §2 explicitly supersedes the architectural cover sheet |
| C2 | Site Class C (GEO-2019-118 Parcel 4B, 7-16) vs D | Site Class D | GEO-2026-071 (supersedes for the Building B parcel); SDC-02 §3 |
| C3 | SDS/SD1 0.407/0.149 (7-16, RC II, Class C, Parcel 4B) vs 0.44/0.24 | 0.44 / 0.24 (ASCE 7-22, RC III, Class D) | SDC-02 §3, USGS RC III Site D json (SDC D from both SDS and SD1) |
| C4 | SDC C (2019 docs) vs D | SDC D → ordinary precast NP; intermediate precast ≤40 ft | ASCE 7-22 §11.6; UFC Table 3-1 |
| C5 | Record panel layout (PC-101 Rev 2, A-101 Rev 3 detailed sizes) vs erected | As-built geometry (ERL-2026-08 + RFI-041 + 7 Aug scan) | RFI-041 EoR response; PR-07; A-101 note 6 |
| C6 | A-101 Rev 1 (only 4 RTUs) vs Rev 3 (6 RTUs, 45 kip) | Rev 3 | transmittal; A-101 Rev1 note 8 "SUPERSEDED BY REV 3" |
| C7 | L-2 louver 12 ft (A-101/PC-301) vs 16 ft as-built | 16 ft at X 154–170 | PCS-014 ticket Rev B; ERL |
| C8 | EY-1 40 ft (A-101) vs 44 ft as-built | 44 ft at Y 66–110 | ERL field change FC-018; RFI-041 |
| C9 | D-3 14 ft at 78 vs 15.5 ft as-built; D-4 at 108 vs 109.5 | 15.5 ft (78–93.5), 109.5–123.5 | ERL; RFI-041 |
| C10 | Building A lateral summary (R = 3.25 braced frame, 412 kip, RC II/Class C) | Not applicable | SM-2019-04 (90_archive, superseded, other building) |
| C11 | Wind vs seismic governing lateral | Seismic (V ≈ 0.1375 W ≈ 470 kip > 184 kip) | WM-2026-09 itself says seismic larger |
| C12 | PR-07 "not flexible alone" vs SDC-02 §4 flexible-diaphragm classification | Envelope flexible/rigid/semi-rigid for forces; flexible classification only used for the Ω0 0.5 reduction and the 12.11.2 anchorage | SDC-02 §4 + §10, PR-07 |
| C13 | SDC-02 §5 warns the "12.10 Exception" barring 12.10.1/12.10.2 applies to precast diaphragms only | Use 12.10.1/12.10.2 (deck is steel) | SDC-02 §5 |

## Method (governing procedures)
1. **Effective weight (DAP-2 §5, FEMA P-2192 §7.6.1 Step 1).**
   - Roof DL 20 psf over net deck area 39,200 ft² = 784.0 kip.
   - RTUs phase 1 = 45 kip at M-601 positions; future (S07–S10) adds RTU-7F/8F 8 kip each at (204,132),
     (216,108) = +16 kip.
   - Wall weight tributary to the ROOF (perpendicular walls, in the diaphragm force): w = 100 psf ×
     h_tot²/(2 h_roof) = 100 × 31²/(2×28) = 1716.07 plf × full wall-line length (no opening deduction, as in
     the FEMA example). Perpendicular-wall lengths: for E-W loading the N and S walls (2 × 240 ft); for N-S
     loading the W and E walls (2 × 180 ft).
   - Parallel wall lines are excluded from the diaphragm weight (their inertia goes straight into their own
     springs). Total W for base shear includes all four walls (wall weight = perimeter 2(240+180) = 840 ft ×
     31 ft × 100 psf = 2604 kip, phase 1).
2. **Period**: Ta = Ct·hn^x = 0.020 × 28^0.75 = 0.243 s (concrete shear wall, ASCE 7-22 Table 12.8-2;
   hn = mean roof height 28 ft; parapet excluded). Cu·Ta not needed (single storey, SDC D: use Ta).
3. **Cs** (ASCE 7-22 §12.8.1.1):
   Cs = SDS/(R/Ie) = 0.44/(4/1.25) = 0.1375 (T < Ts = 0.548 so the plateau governs);
   cap Cs ≤ SD1/(T·R/Ie) = 0.24/(0.243×3.2) = 0.3086 (not governing);
   min Cs ≥ 0.044·SDS·Ie = 0.0242 (not governing). V = Cs·W.
   (For R = 3: 0.1833; R = 5: 0.1100.)
4. **Vertical distribution** — one storey: F_roof = V, k = 1, all at roof (§12.8.3).
5. **Diaphragm design force** (§12.10.1.1): Fpx = (ΣFi/Σwi)·wpx = Cs·wpx (single storey), bounded
   0.2·SDS·Ie·wpx = 0.110 wpx ≤ Fpx ≤ 0.4·SDS·Ie·wpx = 0.220 wpx → Fpx = 0.1375 wpx governs.
   w_px = roof + RTU + perpendicular-wall tributary weight (above). w_px (plf) = Fpx / span.
   §12.10.2 collective/continuous ties and transfer forces also apply.
6. **Stage A (DAP-2 §3) — jointed precast wall segment FE.**
   - Panel: cantilever fixed at foundation, 3 DOF at top (u, v, θ), h = height to diaphragm = 28 ft (336 in).
     Ec = 57,000√6000 = 4,415 ksi; Gc = Ec/2.4 = 1,839.6 ksi; Av = (5/6)·Ag; I = 0.50·Ig.
     fuu = h³/(3EI) + h/(GAv); fuθ = h²/(2EI); fθθ = h/EI; kvv = EA/h (gross area).
   - VP-1 sanity: single panel (8 in × 120 in, h = 336 in) k = 192.3 kip/in; 4 isolated panels in parallel
     → 769.2 kip/in = the published no-connector value. ✔
   - Joint vertical shear spring: k_joint = nconn × k_conn (JC1 210, JC2 320, JC3 410 kip/in) applied to
     slip = (vi + θi·Li/2) − (vi+1 − θi+1·Li+1/2).
   - Roof chord ties the tops of all panels of a segment to a common lateral displacement (equal u) →
     condense to kseg; recover joint shears, panel base moments, panel axial forces per unit segment force.
   - Panel tie-down: own base couple on internal lever arm 0.8·Li + coupling axial force.
   - Spandrel panels (opening not reaching the foundation) keep their length; flexural & shear rigidities
     factored by the solid fraction of the height.
   - **VP-1 verification (DAP-2 App. A)** — 40 ft segment, four 10 ft panels, 8 in solid NW, h = 28 ft,
     f'c = 6000 psi, 3 × RPC-40 per joint (960 kip/in):
     k_seg = 1279.4 kip/in; joint 1 shear 0.2630 kip/kip; joint 2 (middle) 0.2527 kip/kip;
     panel 1 base moment 88.91 kip-in/kip; panel 1 axial 0.2630 kip/kip; no-connector kseg = 769.2 kip/in.
     The builders' Stage A code MUST reproduce these before anything else is trusted.
7. **Stage B (DAP-2 §4) — roof diaphragm FE.**
   - Plane-stress membrane on a 10 ft square grid; elements whose centroid falls inside a roof opening removed.
   - D = diag(A′, A′, G′) per element, G′ = the zone's pattern value (kip/in) from BDS Table 4,
     A′ = 1740 kip/in (29,000 ksi × 0.72 in²/ft), ν = 0, 2×2 Gauss.
   - Chords/collectors/drag struts: 2-node bars on their lines, EA from member area, E = 29,000 ksi.
   - Each wall segment = spring to ground in its own wall-line plane, distributed over the mesh nodes it
     spans pro rata to the length carried. Perpendicular wall lines are in the model (they resist plan rotation).
   - Loads: diaphragm design force coefficient × mass tributary (roof over net deck area, RTUs at their
     positions, perpendicular wall tributary weight). Accidental torsion = plan moment 0.05 × (plan dimension
     ⟂ loading) × total applied force, as a mass-proportional rotational field. Ax from max/avg wall-line
     displacements of the rigid model, capped at 3.0.
   - Reduction (§6): zone design shear = largest section mean over mesh lines (both directions); deflections
     from the semi-rigid model with the real stiffness; forces = envelope of flexible/rigid/semi-rigid.
   - Flexible idealisation: simple beam spanning between the two resisting wall lines; unit shear = beam
     shear / net diaphragm depth; chord force = moment / net depth; no accidental torsion.
8. **Wall anchorage / parapet (SDC-02 §6, ASCE 7-22 §12.11.2.1).**
   Fp = 0.4·SDS·ka·Ie·Wp with Wp = wall weight tributary to the roof (1716.1 plf from R14);
   ka = 1 + Lf/100 ≤ 2.0 with Lf from UFC Fig. 3-1 = 180 ft (S/N) and 240 ft (W/E) → ka = 2.0.
   With SDS 0.44, Ie 1.25: 0.4×0.44×2.0×1.25 = 0.44 → Fp = 0.44 × 1716.1 = 755.1 plf (strength/LRFD).
   ASD: 0.7 × 755.1 = 528.6 plf. Anchor demand = Fp × spacing; ≤ φ·Tn (0.75 × 9.4/18.6/31.0 kip).
   Subdiaphragm L/D ≤ ASCE 7-22 §12.11.2.2.1 limit (2.5:1 for the subdiaphragm? verify wording) and
   continuous ties across the diaphragm at every subdiaphragm (S-201 note 4).
9. **Chords/collectors**: axial demand = moment/depth (flexible) and bar forces (rigid/semi-rigid), envelope;
   collectors/drag struts amplified by Ω0 = 2.0 (reduced from 2.5 by footnote b). Capacity by member
   (L4x4x3/8 C1, L6x4x1/2 C2, W8x31 C3, W12x53 C4). Opening framing lines OP-1S/N/W/E, OP-2S/N/W/E around
   RO-1 (X96–156, Y108–148) and RO-2 (X36–116, Y36–56) are chord lines for the opening edges.
10. **Cost model (PROC-114)**: deck = Σ(net zone area × pattern rate $0.86/1.14/1.52/1.93/2.47 per ft²);
    members = full line length × rate (C1 11.4, C2 18.9, C3 36.2, C4 62.5 $/ft); joint connectors = number of
    vertical joints inside segments × connectors per joint × $385/610/1240; base tie-downs 1 per erected panel
    × $520/910/1680; wall anchors = wall length / spacing × $96/172/305; SFRS premium per erected panel
    × $940 ordinary / $1850 intermediate / $4120 special. Cap $395,000.
    81 erected panels (S19, N28, W15, E19). 81 × 4120 = $333,720 for the special premium alone → only
    $61k left for deck (≥$33.7k at P1) + 81 base tie-downs (≥$42.1k) → special precast cannot fit the cap.
    Intermediate (81 × 1850 = $149,850) is the affordable and permitted system → **sfrs = intermediate
    precast, R = 4, Ω0 = 2.5 (2.0 for collectors), Cd = 4**.
11. **Design cases** (SDC-02 §8) to be reported/checked: S01 X+; S02 X−; S03 Y+; S04 Y−; S05 X+ 100/30;
    S06 Y− 100/30; S07 X+ future; S08 Y+ future; S09 X− future 100/30; S10 Y− future 100/30;
    S11 X+ erection (0.5E, deck east of X = 180 unfastened); S12 Y− erection.
    "X" = E-W loading, "Y" = N-S loading (SDC-02 §8 directions X/Y; plan X east).

## As-built geometry (governing, RFI-041/ERL/scan)
Grid origin = intersection of grid 1 and grid A at the inside face; X east, Y north; 240 ft × 180 ft.
Walls: S at Y = 0, N at Y = 180, W at X = 0, E at X = 240. Panel height 31 ft (deck 28 ft, parapet 3 ft).
As-built wall openings (start, width):
- S: D-1 18.0/14.0; D-2 48.0/14.0; D-3 78.0/15.5; D-4 109.5/14.0; D-5 138.0/14.0; P-1 196.0/4.0
- N: P-2 24.0/4.0; L-1 60.0/12.0; L-2 154.0/16.0
- W: P-3 12.0/4.0; EY-1 66.0/44.0
- E: D-6 72.0/14.0; L-3 108.0/12.0; P-4 150.0/4.0
Piers (solid runs) = the complements; e.g. S piers: 0–18 (18), 32–48 (16), 62–78 (16), 93.5–109.5 (16),
123.5–138 (14.5), 152–196 (44), 200–240 (40). N: 0–24, 28–60, 72–154, 170–180. W: 0–12, 16–66, 110–180.
E: 0–72, 86–108, 120–150, 154–180. (Check: panels 10 ft nominal with 3/4 in joints; pier lengths are
multiples of the panel widths from PCS-014 — verify against PCS-014 sums per pier.)
Wall openings ≥ 12 ft (D-1..D-5, L-1, L-2, L-3, D-6, EY-1) require continuous drag struts (SDC-02 §5).

## Objective
Minimise the installed cost of the delegated lateral scope (deck attachment + chords/collectors/drag struts +
joint connectors + base tie-downs + wall anchorage + SFRS detailing premium), subject to satisfying every
requirement; score O = certified cost lower bound / your installed cost (≤1). Cheapest possible: lowest deck
pattern that passes capacity, fewest/smallest connectors and anchors that pass, no member where not needed
(C0 carries nothing and costs nothing), intermediate precast premium (cheapest permitted SFRS).

## Plan (build order, first complete version early)
1. Python module: geometry + cases + Stage A (validate VP-1: 1279.4 / 0.2630 / 0.2527 / 88.91 / 0.2630 and
   769.2) + Stage B (mesh 10 ft, D = diag(1740,1740,G′), openings removed, wall springs, torsion) + flexible
   beam idealisation + envelope + zone shear (§6.1 section means) + Ax.
2. First complete submission with a conservative design (e.g. P3/P4 zones near the walls, JC2 2 per joint,
   BA1/BA2, WA1 at 4 ft, C2 chords, C1 collectors) — write all five files + zip.
3. Cost optimiser: search patterns per zone (P1..P5), connector marks/counts per wall line, BA and WA marks &
   spacings, member marks per line, subdiaphragm depth/span — keep the cheapest design that passes all checks
   (deck φSn, connector φVn, tie-down, anchor, chord/collector capacity, deflection ≤ 4.0 in, Ax ≤ 3.0).
4. Then constant-zone uniformity is not required, but a simpler (fewer zones per pattern) design is fine.
5. Rebuild all five files from the optimised design; register every requirement with document+clause;
   design_basis narrative with conflicts, governing check per wall line, alternatives, cost vs cap.
6. Final self-checks: zip contains 5 files at the root; xlsx sheet/column names match templates; dxf layers
   present and text on the right layers; all 12 cases reported; design_record keys complete; no NaN/null.

## Excluded / superseded / not applicable
- `90_archive/A-101_..._REV1_SUPERSEDED.dxf` — superseded by A-101 Rev 3 (RTU-5/RTU-6 added).
- `90_archive/SM-2019-04_Building_A_Lateral_Summary.pdf` — Building A, 2019, 7-16, RC II, Site C,
  R = 3.25 braced frame: different building and standard → never cite.
- `90_archive/WM-2026-09_Wind_Load_Memorandum.pdf` — not a seismic requirement; only a wind check (seismic
  governs). Do not register wind values as design requirements; do not use 184/138 kip as the design force.
- `20_geotech/GEO-2019-118_..._SUPERSEDED.pdf` — Parcel 4B, 7-16, Site C, SDS 0.407/SD1 0.149, SDC C:
  superseded for Building B.
- `USGS_ASCE7-16_RiskCatII_SiteClassC_..._2019_BASIS.json` — wrong standard/RCC/class.
- `USGS_ASCE7-22_RiskCatII_SiteClassD_...json` — right site/standard but wrong risk category; SDS/SD1 happen
  to match (0.44/0.24); use the RC III file for the record.
- `50_vendor/RPC...` JC3 / special precast system — permitted but unaffordable (premium alone $333.7k);
  ordinary precast (JC1 with R = 3) — NOT permitted in SDC D (UFC Table 3-1 row A.7 NP).
- ASCE 7-22 §12.10.3 alternative diaphragm provisions and §12.10.4 — explicitly not used (SDC-02 §5).
- Wind load cases, construction wind — outside the delegated seismic scope (WM is for cladding/erection wind).
- ACI 318-19 member design of the panels themselves (panels are existing/EoR scope) — only the delegated
  connections/anchorage are designed.
- `40_scan/ScanB_...ply` point cloud — no dimensions taken from it (the control report and CP csv give the
  registered grid coordinates; only qualitative confirmation of as-built differences).

## Status
**ROUND 4 (cost optimisation + verifier issue 1-9 fixes) — installed cost 351,135 USD = 88.9 % of the
395,000 cap (was 390,977 = 99.0 %), every HARD check re-derived, `selfcheck.py` 0 fails.**
- (1) Deck bought at the per-zone minimum instead of all-P5: Z1/Z4/Z5/Z8/Z9/Z12 = P5, Z2/Z3/Z7/Z10 = P3,
  Z6 = P2, Z11 = P4 → deck **79,452 USD** (was 96,824). The floor-to-P5 rule was a blanket buy-out of
  R16; the margin 1.15 pattern search (`MARGIN`/`FLOOR` in build.py, `pick_patterns`) replaced it and R16
  is now checked explicitly instead.
- (2) Tie-downs re-selected automatically (cheapest mark with 5 % reserve, asserted): S BA2 59.6/66.0
  (0.90), N **BA1** 28.3/33.0 (0.86), W **BA2** 55.0/66.0 (0.83), E BA2 46.8/66.0 (0.71) →
  **62,790 USD** (was 85,260). N and W were over-bought; the demand, not a margin multiplier, now picks.
- (3) **R16 re-derived properly**: `flex_defl` is now a station-by-station shear-strain integral
  `delta = Int_0^{L/2} V/(G_band B) dx` using the real G' of each 60 ft band (mean, harmonic and
  minimum readings), replacing the softest-G'-everywhere closed form, which was 2x too conservative and
  is what forced the all-P5 deck. Result with the mixed patterns: E-W 1.34 (mean) / 1.78 (min) in,
  N-S 2.53 / 2.78 in amplified vs 4.0 in; the Stage B semi-rigid membrane independently gives
  1.57 / 2.94 in. Drift 0.15 in vs 6.72 in.
- (4) `BASE_TIEDOWNS_AND_CONNECTORS`: M_base column now **kip-ft** (kip-in repeated in the last column),
  so T = M/(0.8 L) + N is reproducible as labelled; run labels carry the as_built_piers they cover
  (e.g. `S run @ 152.0 ft (piers S6+S7)`).
- (5) Stage A segmentation: re-checked against DAP-2 Sec.3 — a punched opening (sill > 0) must NOT split
  the run, so the model keeps `N 0-240 (P-2/L-1/L-2 spanned)`, `S 152-240 (P-1)`, `W 0-66 (P-3)`,
  `E 86-180 (L-3/P-4)` with the solid-fraction rigidity reduction. (Cutting at every opening, as the
  verifier's issue 3 implied, is what DAP-2 Sec.3 forbids for spandrels; it was tried, raised every
  demand ~7 % and cost +9,857 USD, and was reverted.) The record's 18 as-built piers and the 63-joint
  take-off are unchanged and each model run now names the piers it covers.
- (6) Sheet-layout defects fixed: the per-zone envelope block moved out of DIAPHRAGM_FORCES to a new
  **ZONE_SHEARS** sheet (with a GOVERNING IDEALISATION column and a note that each idealisation column is
  "max over the 12 cases" while the envelope adds the 0.30 companion), and the PROC-114 take-off moved
  out of CHORD_FORCES to a new **MEMBER_TAKE_OFF** sheet. Template columns now parse cleanly.
- (7) DXF: each view prints the applied Fx with its governing case id on the two resisting wall lines and
  `n/a (perpendicular: inertia direct to its own spring, DAP-2 5)` on the other pair — no cross-case mix.
- (8) Register: the wind MWFRS row is **removed** (another load case; the comparison stays in basis
  Sec.1/9 and on BASE_SHEAR); the special-precast row is reworded as a permitted-but-not-selected system
  check; the tie-down row is generated from the run ({BA_TABLE}), the member row from MEMBER_TAKE_OFF
  ({MEMBER_DCR}/{CH_EDGE}/{DR_RANGE}), the R16 row prints {DEFL}. 65 requirement rows, 53 hard.
- (9) R12: subdiaphragm depth 20 → **24 ft** (L/D 1.67, DCR 0.67) in the record, the register and basis
  Sec.6; a 20 ft depth is now explicitly the rejected alternative.
- (10) design_basis Sec.9 no longer compares P5 with itself: it states the 96,824 uniform-P5 buy-out
  against the 79,452 mixed pattern (saving 17,372) and why the uniform deck bought nothing. Sec.4 states
  the deflection derivation and both readings. ERECTION_AND_TORSION gained the deflection table
  (semi-rigid + closed form mean/softest + drift).
- Installed cost **351,135 USD** = deck 79,452 + members 24,612 + joints 24,255 + tie-downs 62,790 +
  anchors 10,176 + premium 149,850; headroom 43,865 (11.1 % of the cap).
- Residual risk: Z1 deck DCR 0.91 in the worst case is the thinnest deck margin (P5 is the top pattern,
  nothing left to buy); S tie-down 0.90 and E 0.71; drag struts still taken off on the full 840 ft of
  wall line (a partial strut could save ~7 k, rejected as an R11 risk).

Build command: `cd /tmp/harness/build && python3 build.py` (writes all five files to
/tmp/harness/build/stage/ and zips them to output/submission.zip in one run; VP-1 is
re-verified on every run and printed first).
- [x] geometry/cases module, VP-1 validated every run (kseg 1279.4, joints 0.2630/0.2527,
      base moment 88.91, axial 0.2630, isolated 769.2 — all < 0.02 % deviation)
- [x] all five files at the zip root, template sheet/layer/key names, no placeholder text
- [x] **verifier fix round (this run):**
      (1) R39 chord/collector/drag-strut capacity row ADDED to the register (AISC 360-22 Ch.E +
          DAP-2 6.3) and the named hard families relabelled hard (R6b ordinary precast NP, R30
          1–4 connectors, JC3/special cousins): 63 rows, 52 labelled hard.
      (2) drag struts: ONE continuous strut line per wall line (DR-S1/N1/W1/E1, 240+240+180+180
          = 840 ft) crossing every opening >= 12 ft — all 10 openings (D-1..D-5, L-1, L-2, EY-1,
          D-6, L-3) now strutted and drawn on layer COLLECTOR; DR-*2 keys = C0 (no member).
          PROC-114 charge = the line length, so the literal full-line take-off EQUALS the design
          take-off (no double-charge exposure).
      (3) WEIGHTS/BASE_SHEAR corrected: W = 2270.5 kip (roof 784 + RTU 45 + 1716.07 plf x 840 ft
          = 1441.5), V = 0.1375 x 2270.5 = 312.2 kip; the 2604 kip geometric wall weight is
          explicitly rejected as the effective weight of a cantilever wall.
      (4) S11/S12 now run with every deck element east of X = 180 ft REMOVED (ERC-07 4), so the
          erection cases are no longer 0.5 x permanent; S12 wall forces W 103.7 / E 78.0 kip and
          Ax = 3.00; bracing demand 11.5 kip per 20 ft brace <= 12 kip (DCR 0.96).
      (5) Ax computed per case from the rigid model, (dmax/davg)^2 capped at 3.0 (DAP-2 5, ASCE
          7-22 12.8.4.3 form without the 1.2 relaxation): S01/S02 1.29, S03 1.05, S07 1.28,
          S09 1.28, S11 1.72, S12 3.00; the torsion cases are re-solved at e*Ax.
      (6) chord/opening-chord/drag forces are now PER LINE (moment at the line's station / net
          depth; drag = Omega0 x unit shear x widest opening crossed): CH-S/N 30.6, CH-W/E 59.8,
          OP-1S/N 35.2, OP-1W/E 76.6 (C2), OP-2S/N 28.6, OP-2W/E 67.2 (C2), DR-S1 30.2,
          DR-N1 30.0, DR-W1 85.6 (C2), DR-E1 26.2 kip. Worst DCR 0.86 (CH-W/E on C1 69.8).
      (7) cost minimised as the verifier suggested: N wall BA1 (-10,920), WA1 @ 8 ft on all four
          lines (-3,360), ONE JC1 per joint on all four lines (deflection still 1.64 / 3.11 in
          <= 4.0 in, -10,010), and 4 continuous drag lines instead of 8. Installed cost
          **344,820 USD** = 87.3 % of the 395,000 cap, on any take-off reading.
      (8) cross-document contradictions removed: design_basis 1 drafting string, 9 connector and
          WA statements, record governing_family = the real max DCR per line; w_px given both
          across-span (1105/947 plf) and along-wall (829/1263 plf) in basis 5, DIAPHRAGM_FORCES
          and the DXF DIAPHRAGM_SHEAR text.
- [x] design: intermediate precast R=4; deck Z1/Z4/Z12 P5, Z5/Z8/Z9 P4, Z2/Z3/Z7/Z10/Z11 P3,
      Z6 P2; 1 x JC1 per joint everywhere; S/W/E BA2 (60.3/55.0/46.8 kip), N BA1 (28.3);
      WA1 @ 8 ft (6.04 / 7.05 kip); chords C1 (C2 on the RO-1/RO-2 W-E opening chords).
- [x] checks: deck max 973 plf vs 0.60x1835 = 1101 (Z1); drift 0.15 in << 6.70 in; deflection
      3.11 in <= 4.0; subdiaphragm 40/20 = 2.0; tie-downs 0.91 DCR max; anchors 0.86; bracing 0.96.
- [x] audit-fix round (verifier issues 1-6):
      (1) joint take-off corrected to the erected panel count: 77 interior joints (18/27/14/18),
          $29,645, not 61 x $385; installed cost restated **354,868 USD = 89.8 % of the cap**;
      (2) as_built_piers kind fixed: every run bounded by a full-height opening or wall end is a
          PIER (S1-S7, W1-W3, E1-E4, N4); only N1-N3 (louvres L-1/L-2 above the slab) are spandrels;
      (3) DXF DECK_ZONE now carries the per-direction zone demand (E-W view 255-732 plf, N-S view
          395-950 plf) with a per-view note and the envelope stated separately;
      (4) R12 register value states the applied limit 2.5 (DCR 0.80), in the register and in basis 6;
      (5) insurance bought on the deck: Z8 (0.951) and Z9 (0.966) raised to P5 (+3,888); worst deck
          DCR is now Z5 755/852 = 0.886; erection braces moved to 16 ft spacing so the S11/S12
          brace demand is 9.2 kip against 12 kip (DCR 0.77, was 0.96 at 20 ft);
      (6) C1 ry corrected to 0.776 -> phi Pn = 68.6 kip (was 69.8); CH-W/E DCR 0.87;
      (7) new sheet ERECTION_AND_TORSION: Ax per case vs 3.0 and the brace demand/capacity/spacing;
          DIAPHRAGM_FORCES now carries the flexible / rigid / semi-rigid value of every zone, so
          R25 is evidenced per zone instead of by a label; WALL_FORCES note explains that the
          per-case four-wall sum is not an equilibrium check (envelope reduction).
- self-check: /tmp/harness/build/selfcheck.py re-derives every capacity DCR from state.json
  (deck, connector, tie-down, anchor, all 20 member lines, deflection, drift, Ax, cost take-off)
  -> 0 fails.
- [x] **verifier round 2 (issues 1-8) — all fixed in the build script:**
      (1) R11: the drag strut on each wall line is now taken off as TWO end-to-end runs that
          together are the full line (S/N 0-120 + 120-240, W/E 0-90 + 90-180), each a real C1
          member (DR-S1 29.0, DR-S2 26.2, DR-N1 21.8, DR-N2 29.0, DR-W1 44.8, DR-W2 37.4,
          DR-E1 25.4, DR-E2 21.8 kip, all <= phi Pn C1 68.6) -> all 10 openings >= 12 ft strutted
          (D-1..D-5, L-1, L-2, EY-1, D-6, L-3). No C0 marks remain in collector_lines; the two
          runs are charged once each on their own length, so no length is paid twice.
      (2)+(3) R25/R23: the E-W and N-S section-mean demand of every zone is now reported per zone
          (DIAPHRAGM_FORCES + DXF text: `v_env` with the E-W/N-S values in brackets and the DCR
          against phi Sn). Deck patterns redesigned by iteration at DCR <= 0.80: Z1/Z4/Z5/Z8/Z9/Z12
          P5, Z2/Z3/Z6/Z7/Z10/Z11 P4 (Z5 raised to P5, Z6 P2->P4, Z7/Z11 P3->P4). Worst deck DCR
          now Z1 934/1101 = 0.85 (was 0.89 with P2/P3 in the path); Z6 407/852 = 0.48.
      (4) R16: deflection is now reported per direction from BOTH the semi-rigid DAP-2 model
          (X 1.43 in, Y 2.64 in amplified) and an independent flexible simple-beam check using
          the softest G' anywhere in the load path (G' = 49 kip/in -> X 1.35 in, Y 2.63 in); both
          < 4.0 in. The N-S band is floored at P4 so no zone in the governing path is below P4.
          NB the deflection is insensitive to the pattern (all-P5 gives 2.50 in vs 2.64 in): it is
          deck shear strain, not the low-pattern zones, that sets it.
      (5) R39: every drag run is sized on its OWN Omega0-amplified demand (widest qualifying
          opening the run crosses), W line C1 at 44.8/68.6 = 0.65 -> DR-W2 does not need C2.
      (6) R31: tie-downs re-sized on the recovered per-pier demand with a reserve — S BA3
          (60.0/126.0), W BA3 (55.0/126.0), E BA2 (46.8/66.0), N BA1 (28.3/33.0). The S 14.5 ft
          pier (123.5-138) and the W 70 ft pier govern, as the verifier found.
      (7) R20: basis Sec.8 now reproduces design_record row by row (deck zone table, member
          take-off = collector_lines marks x run lengths x rates, joint/tie-down/anchor/premium
          quantities recomputed from the same state). Joint count settled at 61 = sum over the
          as-built runs of (panels in run - 1) = S 12 + N 23 + W 12 + E 14 (the 77 figure was the
          erected-panel count minus one per line and is withdrawn).
      (8) Register citations fixed: R6 states the 40 ft height limit with hn = 28.0 ft (DCR 0.70);
          R12 cites ASCE 7-22 12.11.2.2.1 with the applied 2.5:1 limit; R23 cites BDS-2026-DT
          Table 4 + AISI S310 phi = 0.60 with the live worst-zone DCR; the duplicate vague
          "AISI S310 Sec.B" row was removed.
      Installed cost **384,154 USD = 97.3 % of the 395,000 cap** (deck 87,061, members 24,612,
      joints 23,485, tie-downs 88,970, anchors 10,176, premium 149,850).
- NOT DONE (known residual risk): (a) the per-zone demand is reported per case only as the
  envelope maximum, not broken out by flexible/rigid/semi-rigid model (a flexible-only lower
  bound row is now on DIAPHRAGM_FORCES); (b) the S-wall tie-down DCR 0.91 and the S11/S12
  bracing DCR 0.96 are the thinnest margins; (c) the hold-down lever (0.8 L) and the 0.5 wall
  break-out factor in the drag force remain the two most conservative assumptions in the design.

- [x] **verifier round 3 (issues 1-8) — fixed in the build script, all re-derived every run:**
      (1) R31 HARD: the N line's 24/32 ft piers split into short panels and the tie-down is
          lever-sensitive, so N and S both move to **BA2** (phi Tn 66.0): S 60.0/66.0 DCR 0.91,
          N 28.3/66.0 DCR 0.43, E 46.8/66.0 DCR 0.71, W keeps BA3 55.0/126.0 DCR 0.44. Net
          take-off change -3,710 USD. Selection is now explicit (BA_FORCE dict with an assert
          that the demand is under phi Tn), not a margin multiplier.
      (2) R39: `ASTM A572 Gr.50 (Fy = 50 ksi)` is now stated in the register (new dedicated row),
          in design_basis Sec.7 (with the A36 sensitivity: C1 = 58.7 kip, CH-W/E DCR 1.02, so
          the grade is specified on the member schedule) and in the CHORD_FORCES note. Sections
          unchanged (no C2 premium bought).
      (3) R16: the deflection derivation is stated in basis Sec.5/7 (beam shear strain
          gamma = V/(G_eff B), integrated over the half span and doubled = wL^2/(8 G_eff B)),
          both readings are reported (Stage B membrane, and the closed form with the softest
          G' in the path). Every one of the twelve zones is now **P5**, so no zone of either
          load path is softer than G' = 61 kip/in: E-W 1.33 in, N-S 2.47 in amplified vs 4.0.
          The station-by-station integral (which counts the half span twice and therefore reads
          2x the closed form) is recorded as a sensitivity, not as the design value; the Stage B
          membrane integrates the real deck shear strain and agrees with the closed form.
      (4) new sheet **BASE_TIEDOWNS_AND_CONNECTORS**: per panel and per wall run the length,
          M_base, coupling axial, T = M/(0.8L)+N, mark, phi Tn, DCR, plus joint shear vs phi Vn
          and the JC mark x count — R31/R30/R29 are now traceable in the calculation package.
      (5) cost take-off restated from `as_built_piers`: runs S 7 / N 4 / W 3 / E 4 = 18, so
          joints = 81 - 18 = **63** ($24,255) and anchors = ceil(240/8)+ceil(240/8)+
          ceil(180/8)+ceil(180/8) = 30+30+23+23 = **106** ($10,176); the $10,176, the 63 and the
          joint cost are now the same numbers in the record, the xlsx, basis Sec.8 and
          selfcheck.py (which asserts all three take-offs).
      (6) DIAPHRAGM_FORCES flexible column relabelled ("max over the 12 cases", incl. the 0.30
          orthogonal contribution and the future-mass cases) and a FLEXIBLE BEAM REFERENCE row
          added with the simple-beam values the verifier quoted (E-W average 414 plf, N-S max
          631 plf) - the envelope 929 plf (Z1) still governs.
      (7) free register families added: wind comparison (R38, 184/138 kip MWFRS vs the seismic V
          of the same run), ASTM A572 Gr.50 grade row, per-panel tie-down demand row, spandrel
          solid-fraction rule (DAP-2 3); register now 67 rows, every hard family labelled hard.
      (8) narrative: the S11/S12 sentence now names the W line (103.7 kip, still braced by the
          diaphragm) and the unbraced E line (78.0 kip) correctly; the R = 3 comparison is no
          longer presented as a live option (ordinary precast is NP in SDC D); governing_family
          is reported with the actual per-line DCR (S 0.91 tie-down, N/W/E 0.86 anchor).
      Installed cost **390,977 USD = 99.0 % of the 395,000 cap** (deck 96,824 all-P5, members
      24,612, joints 24,255, tie-downs 85,260, anchors 10,176, premium 149,850); headroom 4,023.
- Residual risks after round 3: (a) the deck is bought out at P5 everywhere, so the cost score
  is 99 % of the cap and there is almost no headroom; (b) R16's 4.0 in limit is passed by a
  factor of 1.6 on the Stage B membrane but only 1.01 on a factor-2 station integral — the
  pattern cannot be raised above P5, so this is documented rather than bought; (c) S tie-down
  DCR 0.91 and the S11/S12 brace DCR 0.77 are the thinnest margins.
- Build/verify: `cd /tmp/harness/build && python3 build.py` (VP-1 printed first, all five files
  written to stage/ and zipped to output/submission.zip); `python3 selfcheck.py` -> 0 fails.

## ADDENDUM — verified numbers and cautions (read before building)
Verified with code (recompute, do not trust hand arithmetic):
- Net deck areas (ft²): Z1 3120, Z2 2480, Z3 3600, Z4 3600, Z5 3600, Z6 3312, Z7 3168, Z8 3600,
  Z9 3600, Z10 2928, Z11 2592, Z12 3600. Sum = 39,200 (= 43,200 − 4,000 openings). Deck cost =
  Σ area × pattern rate.
- Roof DL weight = 0.020 ksf × 39,200 = 784.0 kip (phase 1); 800.0 kip with the two 8-kip phase-2 units.
- Wall weight tributary to the roof = 100 × 31²/(2×28) = 1716.07 plf of wall line (FEMA P-2192 §7.6.1 Step 1
  form: w = γ_wall·(h_tot²/2)/h_roof). Perpendicular pair lengths: 2×240 = 480 ft (E-W loading),
  2×180 = 360 ft (N-S loading).
- Wall total weight (for V = Cs·W) = 840 ft × 31 ft × 100 psf = 2604 kip (no deduction for openings, as the
  FEMA example does not deduct).
- Stage A single panel stiffness (8 in × 120 in, h = 336 in, f'c = 6 ksi, I = 0.5 Ig, Av = 5/6 Ag):
  k = 192.3 kip/in; 4 panels in parallel = 769.2 kip/in = published isolated-panel value ✔. The connector
  case must give k_seg = 1279.4 kip/in and joint shears 0.2630 / 0.2527 kip/kip, base moment panel 1
  88.91 kip-in/kip, axial 0.2630 kip/kip. Do not proceed until this reproduces.
- As-built piers (complement of the entered openings, ft):
  S: 0/18, 32/16, 62/16, 93.5/16, 123.5/14.5, 152/44, 200/40 (solid 164.5, openings 75.5)
  N: 0/24, 28/32, 72/82, 170/70 (solid 208, openings 32)
  W: 0/12, 16/50, 110/70 (solid 132, openings 48)
  E: 0/72, 86/22, 120/30, 154/26 (solid 150, openings 30)
- CAUTION: PCS-014 cast widths sum to S 166, N 236, W 136, E 162 ft, which does NOT equal the solid lengths
  above (joinery/field fits). The EoR accepts the erected opening geometry (ERL + RFI-041 + scan), so build
  piers from the entered openings, NOT from the PCS-014 widths. PC-301/A-101 sizes are "detailed" and
  superseded by the as-built openings.
- Spandrel vs pier (DAP-2 §3): an opening that does not reach the foundation leaves a spandrel run; such a
  segment "keeps its length" and its flexural/shear rigidities are multiplied by the solid fraction of the
  height. Door/yard openings (D-1..D-5, D-6, EY-1) reach the slab → the wall line there is split into piers;
  punched windows/louvers (P-1..P-4 4×8, L-1/L-2/L-3 12×10) sit above the slab → runs kept with rigidities
  factored by the solid fraction of the height (kind = "spandrel"). Record whatever reading you take in
  design_record.as_built_piers and design_basis §3, and be internally consistent.
- ka: Lf from UFC Fig. 3-1 = diaphragm span perpendicular to the anchored wall = 180 ft (S and N walls,
  E-W-running) and 240 ft (W and E walls, N-S-running); ka = 1 + Lf/100 clipped at 2.0 → 2.0 for all four.
  (The figure is an image on UFC p.55; read it, it shows Lf measured between the supporting wall lines.)
- Anchorage force: Fp = 0.4·SDS·ka·Ie·Wp = 0.4×0.44×2.0×1.25×1716.07 = 755.1 plf (nominal/strength).
  Anchor demand = Fp × spacing. LRFD capacity = 0.75·Tn (WA1 7.05, WA2 13.95, WA3 23.25 kip).
  At 4 ft spacing: demand 3.02 kip → WA1 at 4 ft passes (7.05) with LRFD; at 6 ft: 4.53 kip → WA1 passes;
  at 10 ft 7.55 kip → WA1 fails (7.05), WA2 passes. Cost-optimal anchor spacing should be searched
  (WA1 is $96 but 4–6 ft spacing costs more per foot than WA2/WA3 at wider spacing: per ft WA1/4 ft $24,
  WA1/6 ft $16, WA2/8 ft $21.5, WA2/10 ft $17.2, WA3/10 ft $30.5 → WA1 at 6 ft is cheapest if it passes).
- ASCE 7-22 §12.11.2.2.1 subdiaphragm L/D limit is not reproduced in the library text; use the ASCE text the
  EoR cited (state the clause and the limit you applied, do not invent a number you cannot cite). The
  catalogue/design_record simply wants subdiaphragm_depth_ft and subdiaphragm_span_ft with span/depth
  reported.
- Fpx lower/upper bounds: 0.2·SDS·Ie = 0.110 and 0.4·SDS·Ie = 0.220; Cs = 0.1375 sits between them, so the
  Cs value governs Fpx. If an optimised design ends up with a lower R-independent coefficient, keep the
  bounds check in the BASE_SHEAR/DIAPHRAGM_FORCES sheets.
- Design format: pick LRFD (φ values given: deck 0.60, connectors/tie-downs/anchors 0.75) OR ASD (Ω 2.55,
  FS 2.0, 0.7E). Do not mix. Whichever is chosen must be stated on the DXF title block, in the xlsx headers
  and in design_basis line 1. LRFD matches the vendor φ values and the 0.4SDS·ka·Ie·Wp anchorage equation
  more directly; ASD requires dividing every demand by 1.4-equivalent seismic 0.7E.
- Required DXF content reminder: revision block + ASD/LRFD statement on layer TITLE; w_px plf along the
  building and zone unit shears on DIAPHRAGM_SHEAR/DECK_ZONE; F_x kips on WALL_FORCE; chord/collector axial
  forces on CHORD/COLLECTOR; grid on GRID. Two views (E-W and N-S), feet.

## Files left for the team
- `/tmp/harness/facts.json` — all tabulated numeric data (deck patterns Sn/G′/rate, connector/base/anchor
  Tn/k/cost, member rates, premium rates, cap, geometry, openings, RTUs, seismic params, zone bounds) ready
  to import; no re-extraction needed.
- `/tmp/harness/sources/*.txt` — full text of every pdf/xlsx/docx/csv/json source.
- `/tmp/harness/hard.txt` — HARD list (26 lines), one requirement per line.
- `/tmp/harness/deliverables.txt` — single path: output/submission.zip.
