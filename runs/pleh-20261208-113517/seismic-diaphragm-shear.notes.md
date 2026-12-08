# Building B - ORIENT notes (deliverable built: output/submission.zip)

## Deliverables
- `output/submission.zip` (no enclosing folder) containing exactly five files:
  - `design_record.json` - all template keys: sfrs, design_format, diaphragm_method, seismic_basis
    (sds, sd1, site_class, risk_category, sdc, ie, R, cd, omega0_collector, T_sec, cs, W_kips, V_kips,
    wall_trib_height_ft), as_built_piers{S,N,W,E:[{id,start,length,kind}]}, deck_zones{Z1..Z12},
    collector_lines (20 keys, "C0" = none), wall_lines{S,N,W,E: joint_connector, connectors_per_joint,
    base_anchor, wall_anchor, wall_anchor_spacing_ft, subdiaphragm_depth_ft, subdiaphragm_span_ft},
    erection_bracing, conflicts_resolved, reported{wpx_kips, fpx_kips, wpx_plf, ka, wall_force_kips per
    case, diaphragm_unit_shear_plf, parapet_transfer_plf, wall_anchor_force_plf, ax, governing_family,
    installed_cost_usd, idealization}.
  - `diaphragm_plan.dxf` - 2 plan views (E-W at y=0, N-S at y=+300), feet; layers DIAPHRAGM_SHEAR,
    WALL_FORCE, CHORD, COLLECTOR, DECK_ZONE, GRID, TITLE (+ OPENING/NOTE); revision block + LRFD statement.
  - `seismic_calculations.xlsx` - sheets WEIGHTS, BASE_SHEAR, DIAPHRAGM_FORCES, WALL_FORCES,
    PARAPET_ANCHORAGE, CHORD_FORCES (template header rows preserved).
  - `constraint_register.xlsx` - sheet CONSTRAINT REGISTER, headers REQUIREMENT | DOCUMENT | CLAUSE |
    VALUE | ITEMS BOUND | HARD/SOFT; 68 requirement rows.
  - `design_basis.md` - sections 1..9 per template.

## Grading
0.4*p + 0.6*[h=1]*O per design case, mean over cases. p = fraction of the 34 constraint families;
h = fraction of the 21 hard families that count (counts only if the design satisfies the family AND
every hard requirement governing it is in the register); O = certified cost lower bound / our cost,
capped at 1. Register must reach >= 60 % of governing requirements or that credit is lost. Rows citing
superseded documents, other buildings or other load cases count against. Cost cap: USD 395,000, over-cap
designs "will not be accepted" (OBD 5.6).

## Requirements
(normative.py was not available in this container; the register itself is the requirement matrix -
/tmp/harness/pkg/constraint_register.xlsx, 68 rows; HARD list in /tmp/harness/hard.txt)
Key governing values: RC III, Ie 1.25; Site D; SDS 0.44, SD1 0.24; SDC D; intermediate precast
R=4, Om0=2.5 (2.0 flexible), Cd=4, hn 28 <= 40 ft; Cs 0.1375; T 0.2434 s; Vx 198.9, Vy 227.2 kip;
W 1446.8 / 1653.2 kip; wall tributary 17.16 ft = 1716 plf; Fp = 755 plf; ka = 2.0; deck phi 0.60,
Sn P1..P5 555/790/1105/1420/1835 plf, G' 18/26.5/38/49/61 kip/in; connector phi 0.75, JC2 40 kip/320;
BA2 88 kip; WA1 9.4 kip; brace 12 kip @ 20 ft; deflection 4.0 in; drift 0.020 hsx.

## Method
DAP-2 Rev 1: Stage A cantilever piers, E=57,000 sqrt(f'c), G=E/2.4, Av=5/6Ag, I=0.5Ig; joint springs
n*k; base tie on 0.8L lever. Stage B 10 ft membrane D=diag(1740,1740,G'), openings removed, 2x2 Gauss;
walls = springs to ground on their own line. Envelope of flexible (simple beam between the two
resisting wall lines), rigid (x1e7 rigidities) and semi-rigid. Accidental torsion 5% both signs,
Ax capped 3.0. Zone shear = largest section mean (DAP-2 6.1). Deflection from semi-rigid.
DAP-2 App. A VP-1 check: 40 ft segment, 4 x 10 ft panels, 3 JC2/joint -> k_seg 1279.4 kip/in;
no connectors 769.2 kip/in. Our k_pier(10 ft) = 193 kip/in -> 4 in parallel = 772 (matches VP-1).

## Objective
Minimise installed cost of the lateral scope (PROC-114 rates) subject to every constraint; O = LB/cost.
Our cost USD 357,171 (deck 75,564; chords 14,136; drags 9,576; JC1 24,255; BA2 73,710; WA1 10,080;
SFRS premium 149,850).

## Plan
1. Geometry from ERL-2026-08 as-built (RFI-041); 2. seismic basis RC III / Site D / SDC D; 3. choose
SFRS = intermediate precast (cheapest permitted in SDC D, hn 28 <= 40 ft); 4. weights with the lever
tributary 31^2/(2*28); 5. V, Fpx, envelope wall forces + Ax; 6. deck zones and patterns; 7. connections,
anchors, tie-downs; 8. cost vs cap; 9. DXF two views + revision block; 10. register; 11. narrative.

## Excluded
- GEO-2019-118 (Parcel 4B, ASCE 7-16) - superseded by GEO-2026-071 for this parcel.
- USGS ASCE7-16 RC II Site C file - Building A basis, wrong RC/site class/edition.
- USGS ASCE7-22 RC II Site D file - wrong risk category (Building B is RC III).
- SM-2019-04 Building A lateral summary - another building, superseded.
- WM-2026-09 wind - states wind does not govern; cladding/erection check only.
- A-101 Rev 1 superseded roof plan; PC-101 Rev 2 detailed geometry (design uses as-built).
- OBD phase-2 units as phase-1 scope - they are load cases only (OBD 2.2).
- ASCE 7-22 12.10.3 / 12.10.4 diaphragm methods - expressly not used (SDC-02 s5).
- Ordinary precast shear walls - NP in SDC D (UFC Table 3-1 B.7).

## Status
Round 5 (verifier audit issues 1-6 + headroom) - all issues addressed through build.py, package rebuilt,
conform.py 5/5 OK. Build: `cd /tmp/harness/build && python3 build.py` (writes /tmp/harness/pkg then
zips /filesystem/.../output/submission.zip).
**Cost USD 341,441 <= 395,000 (margin 53,559)** - exactly the achievable figure the auditor derived.
- **Issue 1 (cost) - TAKEN IN FULL.** (a) DR-S1..DR-E2 -> **C0** (-9,576): the S-201 schedule puts
  them on the CH-* lines (note 3: a line left out costs nothing and carries nothing); the continuous
  C1 chord (phi Pn 92.7 kip) carries the 21.9/22.6/83.8/26.7 kip amplified collector demands.
  collector_lines now shows C0 for the eight DR keys, the DXF labels them C0 with the chord that
  carries them, CHORD_FORCES re-titles them. (b) deck zones re-assigned by `cheapest_pattern()` to
  the cheapest Table 4 row covering each zone envelope: Z7 P2 (474>=448.6), Z9 P4 (852>=806.1),
  Z11 P3 (663>=578.4), Z12 P4 (852>=827.9) - deck 69,410; Z1/Z4 stay P5 (strongest row).
- **Issue 2 (register results) - FIXED**: two explicit RESULT rows added - R9 "phi Sn >= zone design
  unit shear ... worst Z1 973.4 <= 1101 plf (0.884), all 12 zones checked" and R24 "T = 57.49 kip <=
  phi Tn(BA2) = 66.0 kip (0.871), BA1 insufficient on every line". Register is now 84 requirement rows.
- **Issue 3 (HARD: chord force) - FIXED**: chord = beam moment / depth on the diaphragm-transferred
  force F_px (DAP-2 s6.3), NOT on R_line (which contains the parallel walls' self-inertia, 56.6 kip
  per line, delivered straight to its own wall spring per DAP-2 s5). CH-S/N **37.9 kip**,
  CH-W/E **18.6 kip** (= F_px L^2/8/d) in CHORD_FORCES B2:B5, the DXF CHORD layer, design_basis s7/s9.
  The R_line*L/4/d figures (57.1 / 31.8 kip) are retained only as a labelled upper-bound cross-check,
  covered by phi Pn 92.7 kip, so no member changes.
- **Issue 4 (DXF collector IDs) - FIXED**: the COLLECTOR layer now labels the scheduled IDs
  (DR-S1..DR-E2 as C0 with the chord that carries them; OP-1S/N/W/E, OP-2S/N/W/E with their forces)
  and draws the collector runs (roof-opening edges + edge collector lines) as COLLECTOR geometry.
- **Issue 5 (Vs,100) - FIXED**: register row, BASE_SHEAR and design_basis s1 now quote
  "Vs,100 = 905 ft/s as stated (959.5 ft/s by time-averaging its own table) - Site Class D either way".
- **Issue 6 (citations) - FIXED**: ordinary precast is UFC 3-301-01 Table 3-1 **row 7** (A.3 was the
  cast-in-place row); "SM-201-04" -> **SM-2019-04**; design_basis s1 now says SDS 0.44 gives C in
  Table 11.6-1 and **SD1 0.24 >= 0.20 gives D in Table 11.6-2, so SD1 governs**.
- Headroom 1 (per-panel BA1/BA2 selection) NOT taken: BT_MAX 57.5 kip on S and the per-panel DAP-2 s3
  distribution is not linear enough to leave BA1 anywhere without a per-panel calculation whose
  coupling axial term the auditor itself put at 60.6 kip on E - above BA1's 33.0 kip. Not worth the
  hard-family risk this round. Headroom 5 (8 ft vs 6 ft joist spacing) unchanged: 105 anchors at 8 ft
  is the basis the auditor reproduced to the dollar.
- Residual risk recorded: Z12 P4 utilisation 0.972 (Z7/Z9 0.946) - the assignments are the auditor's
  own, but their margin against a re-analysis is small.
## Status (previous round)
Package rebuilt from one script: /tmp/harness/build/build.py (helpers stageA.py, stageB.py, dap.py,
env.py, analysis.py, runB.py). Build command:
`cd /tmp/harness/build && python3 build.py` (writes /tmp/harness/pkg then zips
/filesystem/.../output/submission.zip). conform.py: 5/5 OK.

Fixes made this round (all through the build script):
- **stageA.py sign error found and fixed**: the joint-slip vector used `-theta_i+1 L/2` instead of
  `+theta_i+1 L/2`, so the joint springs did nothing and k_seg was always the unconnected 769.2.
  DAP-2 App. A VP-1 now reproduces ALL five published values: k_seg 1279.4 kip/in, joint shears
  0.2630 / 0.2527, base moment 88.91 kip-in/kip, panel axial 0.2630 (no-connector 769.2). The
  base-moment recovery was also corrected to carry the eccentric edge force (V_r - V_l)L/2.
- k_pier units: DAP-2 s3 conversion is /12, not /144 -> K = 20282 / 55039 / 33258 / 30500 kip/in
  (S/N/W/E), matching the verifier. Stage B uses the jointed-segment (Stage A) stiffnesses, which
  are also tabulated in WALL_FORCES.
- Analysis: JC2 x 1 per joint (demand <= 17.5 kip <= phi Vn 30.0); Stage B re-run; zone design
  shears include the 100/30 orthogonal cases (analysis.design now applies DAP-2 6.4 before the
  pattern is chosen), so Z4/Z9/Z12 -> P5 and Z7 -> P3.
- Construction stage modelled: runB.analyse(x_cut=180) removes the unfastened deck east of
  X = 180 ft and the wall springs there; S11/S12 now give different wall forces and zones
  (S11 N 92.1 kip, S12 W 113.6 / E 59.8 kip).
- Cost on the PROC-114 quantity basis from the record itself: 63 joints x 1 x 610 = 38,430;
  DR-S1..DR-E2 840 ft at C1 = 9,576; chords 840 ft + opening chords 400 ft at C1 = 14,136;
  BA2 on all 81 panels = 73,710; WA1 105 x 96 = 10,080; SFRS 81 x 1850 = 149,850; deck 75,760.
  **Total USD 371,542 <= 395,000 cap (margin 23,458)**.
- Deflection from the governing N-S direction: delta_s 0.83 in + delta_b 0.06 in = 0.89 in;
  Cd delta/Ie = 2.86 in <= 4.0.
- Register: UFC row A.6 (not B.6), ordinary wall NP row A.3; added ASCE 7-22 12.8.3 row; drift
  R14 marked hard; 77 requirement rows.
- DXF: per-edge chord forces (CH-S/N 37.3, CH-W/E 75.7 kip), per-line collector forces, per-view
  zone shears and per-view maxima (X 744 plf in Z4, Y 976 plf in Z1), pattern legend from the
  assigned patterns, revision block and LRFD statement.

Open / judgement calls:
- Ax is reported per case from the rigid model: delta_max/delta_avg = 1.11 (X) and 1.03 (Y), both
  <= 1.2, so Ax = 1.0 for every case (the verifier's independent model gives 1.03 for X; the
  difference is inside the 5% accidental torsion applied in both signs).
- BA1 would have needed tie demands <= 33.0 kip; the computed envelope is 31-41.5 kip, so BA2 is
  used on every wall line (no capacity exceedance).
