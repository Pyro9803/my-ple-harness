# Building A2 — lateral package (wind diaphragm + shear walls): ORIENT notes

Task root: `/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind`
Deliverable: `output/submission.zip` (an archive) — see /tmp/harness/deliverables.txt.
All extracted text: `/tmp/harness/sources/*.txt` (pdf via pymupdf, docx, xlsx dumps, DXF dump
`dxf_dump.txt`, IFC dump `ifc_dump.txt`). Normative scan: `/tmp/harness/normative.txt`.

## Document set and governance

| # | document | status | governs |
|---|---|---|---|
| EOR-NDDC-A2-S01 Rev 2 (2026-08-14) | issued | **GOVERNING criteria** — analysis method DIAPH-MT, ASD 0.6W, limits |
| WT-2026-07 Boundary Layer Wind Study (final) + `Cp_by_azimuth.csv` | issued | Cp, GCpn parapet, patch bands, azimuth convention |
| TS-2026-02 Topographic Study | issued | Kzt = 1.19 (all azimuths, whole footprint) |
| NDDC-AHJ-014 AHJ letter (2026-06-11) | issued | V = 115 mph, Risk Cat III, Exposure C, Kd 0.85, semi-rigid required |
| ALTA-2025-77 Site Survey | issued | ground elevation 3940.0 ft (FF-A2) → Ke |
| NDDC-A2 Federated Model 2026 (IFC) | issued | **as-built panel geometry, thickness, top elevations, openings** |
| SR-2026-118 Roof Line Scan Report | issued | deck 28.00 ft; parapet 31.00 ft typ; screen wall 36.00 ft x=96–168 |
| A-101 Roof Plan Rev C, A-301 Elevations Rev C | issued | architectural extents, screen wall annotation |
| S-201 Roof Framing Plan Rev C | issued | deck zones, framing, chord (C-) and collector (K-/O-) lines |
| PC-S02 Precast Panel Elevations Rev 2 | issued | panel elevation views (concurs with IFC) |
| PC-S01 Precast Panel Schedule 2024 | **superseded by the federated model** (T-204 note 10) — do NOT cite | |
| CDS-B36 Diaphragm Design Manual | issued | deck strength, G', omega_d, span adjustment, cost |
| KRS-CH Chord & Collector Schedule | issued | plate sections, ASD allowables, $2.85/lb |
| KRS-CN Connection Vendor Data | issued | E1 embed 4.20 kip ASD, B1 base 1.40 klf, T1 88 kip |
| OBD-NDDC-A2 Rev 3 | issued | 0.55 in deflection, ≤4 deck types, $310,000 cost cap |
| Spec 01 33 00 | issued | deliverable form: workbooks/DXF layers/PDF/MD tables |
| SJ-201 Joist & Girder Schedule | issued | joist 26K9 @5 ft NS (A=2.4 in²), girder W24x62 @40 ft EW (A=4.0 in²), Z22 @4 ft |
| library UFC 3-301-01 (Table 2-1 deflection, Table 2-2 risk cat), 29 CFR 1926.704/.757 | public standards, adopted by OBD for limits | |
| EOR-…-S01 Rev 0 2024, A-101 Rev A, PC-S02 Rev 1 | **SUPERSEDED — wrong rows if cited** | |
| HallB_Lateral_Study_2023 (Building A1) | **other building — wrong row if cited** | |
| T-204 transmittal | defines issued/superseded status | |

Conflicts resolved (to write in design_basis.md):
1. PC-S01 2024 schedule: N108/N109 31 ft, S06/S08/S10/N107/N203 24 ft panels; no S14 opening; 10 in
   panels listed differently. IFC 2026 governs (criteria 5.3, T-204 note 10, scan report 5.2).
2. Screen wall: PC-S01 shows N108–N111 at 31 ft; scan + IFC show 36 ft (8 ft above deck).
3. Rev 0 criteria: V=105, Kzt=1.00, Ke=1.0, rigid distribution allowed; superseded by Rev 2 + AHJ + TS.
4. Rev 0 criteria assumed uniform 3 ft parapet; as-built parapet 3 ft (31−28) typ but 8 ft screen wall.
5. Hall B (A1) values (q_h 18.9 psf) not applicable.
6. AHJ Risk Cat III vs Rev 0 Cat II; AHJ governs.
7. PC-S02 Rev 2 openings vs IFC: IFC has field-cut opening in S14 not on any panel drawing.

## Geometry (as-built, from IFC; units ft)

Roof outline polygon (grid origin at SW corner, X east, Y north):
(0,0) → (240,0) → (240,140) → (180,140) → (180,180) → (0,180) → close.
Roof opening (mechanical well, open to below): rectangle (100,100)–(140,130).
Net diaphragm area = 240×180 − 60×40 (notch) − 40×30 (well) = 43,200 − 2,400 − 1,200 = **39,600 sf**.
Deck top elevation h = **28.00 ft** (scan 3, criteria 5.5). Parapet top 31.00 ft typical; screen wall
on north elevation x = 96…168 ft → top 36.00 ft (N108, N109, N110, N111 in IFC; note N110/N111 are
8 in thick but at 36 ft per IFC).

Wall lines (criteria 4.5), lengths and station start:
- S: y = 0, x 0→240, L 240, start at x=0 (panels S01…S17)
- E: x = 240, y 0→140, L 140, start at y=0 (E01…E11)
- N2: y = 140, x 180→240, L 60, start x=180 (N201…N204)
- E2: x = 180, y 140→180, L 40, start y=140 (E201…E204)
- N1: y = 180, x 0→180, L 180, start x=0 (N101…N112)
- W: x = 0, y 0→180, L 180, start y=0 (W01…W15)

Panels: 63 total, 8 in (203.2 mm) or 10 in (254 mm) thick, base 0, top 31 ft (or 36 ft for N108–N111
where 10972.8 mm). Panel extents from IFC StartStation/EndStation (ft):
S: S01–S05 12 ft each 0–60; S06 60–84 (t=10); S07 84–96; S08 96–120 (t=10); S09 120–132;
S10 132–156 (t=10); S11–S17 12 ft 156–240.
E: E01–E05 12 ft 0–60; E06 60–80 (8 in); E07–E11 12 ft 80–140.
N2: N201 180–192; N202 192–204; N203 204–228 (t=10); N204 228–240.
E2: E201–E204 10 ft each 140–180.
N1: N101–N106 12 ft 0–72; N107 72–96 (t=10); N108 96–120 (t=10, top 36); N109 120–144 (t=10, top 36);
N110 144–156 (t=8, top 36); N111 156–168 (t=8, top 36); N112 168–180.
W: W01–W15 12 ft each 0–180.

Openings (IFC Pset_OpeningCommon; stations ft from panel-line start, sill/head ft):
- S06-O1: 64.0–80.0 (16 ft wide), sill 0, head 14.0 (cast)
- S08-O1: 100.0–116.0, sill 0, head 14.0 (cast)
- S10-O1: 136.0–152.0, sill 0, head 14.0 (cast)
- **S14-O1: 194.5–202.5 (8 ft), sill 0, head 12.0 — "field-cut after erection"** → asbuilt_opening_panel = S14
- E06-O1: 64.0–76.0, sill 14.0, head 26.0 (cast; elevated window — no leg split, full-height strip is
  interrupted? It spans sill 14 to head 26 only, so the full-height strip is NOT cut: legs are full-height
  strips; an elevated opening does not divide the panel into full-height legs. Treat as no leg split;
  it only affects wall area/pressure, since pressures act on gross area incl. openings (criteria 6.3).)
- N203-O1: 208.0–224.0, sill 0, head 14.0 (cast)
- N107-O1: 76.0–92.0, sill 12.0, head 26.0 (elevated, no leg split)
- N108-O1: 100.0–116.0, sill 12.0, head 26.0 (elevated)
- N109-O1: 124.0–140.0, sill 12.0, head 26.0 (elevated)
- W04-O1: 40.0–44.0 (4 ft), sill 0, head 8.0 (cast)
- W12-O1: 136.0–140.0 (4 ft), sill 0, head 8.0 (cast)

Ground-level full-height openings that split a panel into legs: S06, S08, S10, S14, N203, W04, W12.
Legs < 2.0 ft neglected (criteria 5.4): W04 legs 0–4 (4 ft) and 4–12? No: W04 is 12 ft panel 36–48, opening
40–44 → legs 4 ft and 4 ft (both ≥2). W12 12 ft panel 132–144, opening 136–140 → legs 4,4. S14 panel
192–204, opening 194.5–202.5 → legs 2.5 and 1.5 → the 1.5 ft leg is **neglected**.
S06 60–84, opening 64–80 → legs 4 and 4. S08 96–120, op 100–116 → 4 and 4. S10 132–156 op 136–152 → 4,4.
N203 204–228 op 208–224 → 4,4.

Panel/pier set (verified against IFC props): 63 panels → **69 piers**. Split panels (6): S06 (4+4),
S08 (4+4), S10 (4+4), N203 (4+4), W04 (4+4), W12 (4+4). S14 has a field-cut opening 194.5–202.5 ft so
its legs are 2.5 ft and 1.5 ft → the 1.5 ft leg is neglected → **one pier, 2.5 ft wide** (k ≈ 5.7 kip/in).
Elevated openings (E06 sill 14, N107/N108/N109 sill 12) do NOT split the panel into full-height legs.
Pier stiffness examples (h = 336 in, Ec 4030, G 1612): 12 ft × 8 in → k = 557.6 kip/in; 24 ft × 10 in →
4090.6 kip/in; 10 ft × 8 in → 335.1; 4 ft × 10 in → 28.9; 2.5 ft × 8 in → 5.7. Sum over 69 piers ≈ 30,000
kip/in. **Units pitfall: L and t in INCHES inside k, I, A (12 ft → 144 in); width_ft stays in feet in the
Piers schedule only.**

## Wind parameters (computed, code-verified)

V = 115 mph, Exposure C, Kd = 0.85, Risk Cat III, Kzt = 1.19, Ke = exp(−0.0000362 × 3940) = **0.86708**.
Kz(z) = 2.01 (z/900)^(2/9.5), z ≥ 15 ft.
- z = 28 ft: Kz = 0.9681 → q_h = 0.00256·0.9681·1.19·0.85·0.86708·115² = **28.75 psf**
- z = 31 ft (typical parapet top): Kz = 0.9891 → q_p = **29.37 psf**
- z = 36 ft (screen wall top): Kz = 1.0207 → q_p = **30.31 psf**
ASD quantities = 0.6 × strength-level (criteria 3.3): p_asd = 0.6·q·Cp.
Internal pressure GCpi = ±0.18 excluded from net lateral (criteria 4.1).

Patches: panel mark + band B1 0–7, B2 7–14, B3 14–21, B4 21–28, P = parapet strip (deck→top).
Cp file: 2520 rows = 63 panels × 5 bands × 8 azimuths (columns patch_id, azimuth_deg, cp).

Roof-level line load per wall line: for each patch, p = q·Cp (or q_p·GCpn for P), area A = patch width
(panel length) × band height (for P: panel width × (top_panel − 28)), centroid z, then
R_roof = p·A·z/28 to the deck and R_base = p·A·(1 − z/28). Line load = Σ R_roof / line length (plf),
acting inward normal. Parapet/screen patches with z > 28 deliver z/28 > 1 → amplified roof load.

Scenarios: W01…W08 azimuths 0,45,…,315 (case 1 full pressure); W09/W10 = 0° ±0.15B, W11/W12 = 90° ±0.15B
(case 2: all line loads × 0.75 + torsional moment M_T = e·B·|F|, B = 240 for N/S wind, 180 for E/W wind;
torsion applied as nodal in-plane forces ∝ tributary area × radius, ⊥ radius, moment = M_T).

## Deliverables (exact structure)

`output/submission.zip` containing EXACTLY five files:
1. `lateral_schedule.xlsx` — 9 sheets, exact headings (template `templates/lateral_schedule_template.xlsx`,
   add rows never rename):
   - `DeckZones`: zone_id, deck_code, G_prime_used_kip_per_in, capacity_asd_plf, area_sf, cost_usd
     (G' actually used incl. 1.15 span adjustment; capacity ASD = nominal/2.35; 12 zones Z11…Z43)
   - `ChordSchedule`: chord_id, section_code, length_ft, cost_usd
     IDs from S-201: C-S, C-N1, C-N2, C-E, C-E2, C-W, K-N2, K-E2, O-S, O-N, O-W, O-E (12 lines)
   - `Piers`: pier_id, panel, line, s0_ft, s1_ft, width_ft, thickness_in, top_z_ft, k_kip_per_in,
     embeds, tiedown
   - `ShearWalls`: scenario, line, line_load_plf, reaction_kips (12 × 6 = 72 rows)
   - `Diaphragm`: scenario, line, station_frac, unit_shear_plf (12 × 6 × 3 = 216 rows; fractions
     0.25/0.50/0.75 of line length from line start)
   - `Chords`: scenario, chord_id, force_kips (12 × 12 = 144)
   - `Drift`: scenario, direction, deflection_in (12 × 2: X and Y)
   - `Convergence`: level, mesh_size_ft, elements, max_unit_shear_plf, key_reaction_kips
     (L1 10.0, L2 5.0, L3 2.50; key = reaction of line W in scenario W01)
   - `Cost`: item, quantity, unit_cost_usd, total_usd — one row per cost item, total = installed cost
   Magnitudes only (no signs). No blank cells / TBD.
2. `diaphragm_plan.dxf` — grid feet; layers exactly S-DIAP-SHEAR, S-DIAP-ZONE, S-WALL-REAC, S-CHRD,
   S-COLL, S-ANNO-TEXT, S-GRID; diaphragm unit shears on S-DIAP-SHEAR, zone boundaries on S-DIAP-ZONE,
   reactions on S-WALL-REAC, chords S-CHRD, collectors S-COLL, grid S-GRID, all text S-ANNO-TEXT;
   BOTH "TRANSVERSE" and "LONGITUDINAL" drawn and labelled; face note "LOADS SHOWN ARE ASD".
3. `constraint_register.xlsx` — sheet `Register`, columns document, clause, requirement, value, units, items.
4. `calculations.pdf` — 8-1/2 × 11 portrait; sections per criteria 11.1: wind pressures; parapet cantilever
   transfer; diaphragm reactions; diaphragm shears; chord forces; shear wall loads; design basis
   (+ ASD statement, VE-1 verification, convergence).
5. `design_basis.md` — table of `| item | value | source |` with exactly the items Kzt, Ke, q_h_psf,
   screen_wall_top_ft, asbuilt_opening_panel, asd_combination, omega_d, analysis_method, mesh_level;
   second table `| line | governing scenario |` per wall line; prose on every conflict resolved.

## Grading (verbatim key statements)

- `score = 0.4*p + 0.6*[h=1]*O`; p = fraction of 36 constraint families both satisfied AND registered;
  h = fraction of 22 hard families both satisfied and registered; O = certified cost bound / installed cost
  (≤1); a hard miss zeroes O; mean over held-out subset of the twelve scenarios.
- Families cover set-out and take-off from as-built geometry, deck, chord, collector and connection
  design, acceptance limits, agreement of every reported quantity with the Engineer's re-analysis of
  YOUR design, and the design basis.
- Register: one document per row; ≤3 clauses and ≤8 numbers per row; wrong row if document not in
  corpus, clause not in that document, or number contradicts the clause; superseded revision or other
  building's study = wrong row; genuine-but-unindexed clause = neutral; precision = 1 − wrong/claimed;
  precision < 0.60 voids the register; ≤150 rows judged.
- Agreement tolerance (criteria 11.3): within 7.5 % or 25 plf / 2 kips / 0.05 in, whichever is larger.

## Objectives

Minimise installed cost of the lateral package (deck + chords/collectors + E1 embeds + T1 tie-downs)
subject to all capacity/deflection/drift/convergence limits and ≤4 distinct deck types, cost ≤ $310,000.
Cost items: deck area × $/sf per zone (CDS-B36 Note 5); chord weight (plf) × length × $2.85/lb;
embeds × $185; T1 × $2,450 per panel served.

## Method (step by step)

1. Read design params: V 115, Kzt 1.19, Ke 0.86710, Kd 0.85, Exposure C, Risk III, h = 28, q_h = 28.75 psf.
2. Build panel/pier model from IFC: panels (line, s0, s1, t, top), full-height ground openings → legs ≥2 ft.
3. Pier stiffness k = 1/(h³/(3EcI) + 1.2h/(GA)), Ec = 4030 ksi, G = 0.40Ec, I = tL³/12, A = tL (inches).
4. Wind patches: Cp per (panel, band, azimuth); band heights B1..B4 7 ft each up to 28; P from 28 to top.
   p = q_h·Cp (walls) or q_p·GCpn (parapet). Roof/base reactions per 6.4; line load per foot of line.
5. Scenarios W01–W08: line loads at full; W09–W12: 0.75 × line loads + M_T = ±0.15·B·|F| as nodal forces.
6. Mesh DIAPH-MT: square H over bounding rectangle, origin at grid origin, cells whose centre is inside
   roof polygon and outside the well. Q4 bilinear membrane, 2×2 Gauss. Nx = EAx εx, Ny = EAy εy,
   Nxy = Ghat γ, Ghat = 12 G' [kip/ft]. EAx (E-W girders) = 4.0 in²/40 ft × 29,000 = 2,900 kip/ft;
   EAy (N-S joists) = 2.4/5 × 29,000 = 13,920 kip/ft (Z22: 4 ft spacing → 2.4/4×29000 = 17,400).
7. Chords/collectors: 2-node bars, A from KRS-CH, Es 29,000, one bar per mesh interval on their lines.
8. Supports: each pier spring k in plane of its wall at nearest node to leg mid-point; sum if coincident.
9. Loads: consistent nodal loads of piecewise-linear hat functions along wall lines.
10. Solve; recover unit shear at element centre = Ghat·γ; station value = element with an edge on the wall
    line whose centre is nearest the station; line reaction = Σ pier spring forces; chord force = max bar
    force on the line.
11. Convergence: |R_W(L3) − R_W(L2)| / R_W(L2) ≤ 5 % in W01. Report quantities at L2.
12. VE-1 check: 100×60 ft, H=5, G'=30, EAx=2900, EAy=13,920, chords A=3.0 all edges, 12 piers k=500
    (4 at y=0 and 4 at y=60 x=12.5,37.5,62.5,87.5 resisting X; 2 at x=0 and 2 at x=100 y=15,45 resisting Y);
    loads 0.50 klf inward on y=0, 0.30 klf on y=60; expected 240 elements/273 nodes, resultant Y 20.00 kip,
    reactions 10.00/10.00 kip, max unit shear 185.2 plf, max chord bar force 2.57 kip, max Y disp 0.1669 in
    (strength level — no 0.6).
13. Design: choose one deck type per zone (capacity ≥ max zone shear, ≤4 types total, cheapest feasible);
    chords per line from max bar force vs allowable tension/compression; embeds = max(spacing 8 ft o.c.
    → ceil(len/8)+? (min 2 per panel), ceil(roof shear/4.20)); base B1 1.40 klf ≥ panel shear/foot;
    T1 tie-down where 0.6·W·L/2 < shear·28, capacity 88 kip at lever L.
14. Deflection: max nodal displacement along axis − stiffness-weighted mean pier displacement of piers
    resisting that axis, ≤ 0.55 in; pier drift = spring force/k ≤ h/400 = 0.84 in.
15. Check: unit shear ≤ ASD capacity per zone; total cost ≤ 310,000; ≤4 deck types.
16. Report all magnitudes; write workbooks, DXF, PDF, design_basis.md; zip 5 files.


## Plan

Ordered so a parseable complete package exists early:
1. Build the geometry/pier table from the IFC (63 panels, 69 piers, thickness, tops, legs) → `Piers`.
2. Wind: q_h, patches, p, R_roof per patch → line loads per wall line per azimuth (12 scenarios).
3. Solve DIAPH-MT and first validate VE-1 (must hit 240/273, 20.00 kip, 10.00/10.00, 185.2 plf, 2.57 kip,
   0.1669 in). Do not trust Building A2 results until VE-1 matches.
4. Run L1/L2/L3 for all 12 scenarios; check the 5 % convergence measure on W01 line W.
5. Size deck (cheapest feasible per zone, ≤4 types), chords/collectors, embeds, tie-downs, base-check.
6. Emit a FIRST complete zip: all nine sheets (values from step 4-5), DXF from the template layers, register
   from register_seed.csv, PDF with the seven required sections, design_basis.md with both tables.
7. Iterate: tighten cost, verify agreement of every reported quantity with the model, review register
   precision (drop any doubtful row), add drawing labels/ASD note, re-zip.

## Requirements matrix

| # | requirement | value | units | source | applies to | class |
|---|---|---|---|---|---|---|
| R1 | V = 115 mph (3-s gust) | 115 | mph | NDDC-AHJ-014 cl.2 | all wind pressures | HARD |
| R2 | Kzt = 1.19, all azimuths, whole footprint | 1.19 | - | TS-2026-02 cl.4; EOR Rev2 4.3 | q_h | HARD |
| R3 | Ke = exp(-0.0000362*3940) | 0.86708 | - | EOR Rev2 4.4; ALTA cl.1 | q_h | HARD |
| R4 | Kd 0.85; Exposure C; Risk Cat III | 0.85 | - | AHJ cl.2; EOR Rev2 4.1/4.2 | q_h | HARD |
| R5 | q_h = 0.00256 Kz Kzt Kd Ke V^2 at z=28 ft | 28.75 | psf | EOR Rev2 4.2 | pressures | HARD |
| R6 | ASD = 0.6 x strength-level W | 0.6 | - | EOR Rev2 3.3 | every reported quantity | HARD |
| R7 | R_roof = p A z / h; parapet z>h amplified, not omitted | - | kip | EOR Rev2 6.4 | line loads | HARD |
| R8 | Screen wall top of panel 36.00 ft, x 96-168 | 36.00 | ft | SR-2026-118 5.2; IFC N108-N111 | parapet patches N108-N111 | HARD |
| R9 | Legs < 2.0 ft neglected | 2.0 | ft | EOR Rev2 5.4 | Piers (S14 1.5 ft leg) | HARD |
| R10 | k = 1/(h^3/(3EcI)+1.2h/(GA)), Ec 4030, G 0.4Ec | - | kip/in | EOR Rev2 5.5, 5.2 | Piers | HARD |
| R11 | unit shear <= nominal/2.35 | 2.35 | - | EOR Rev2 7.2; CDS-B36 Note 2 | DeckZones | HARD |
| R12 | G' x 1.15 for 4 ft span (stiffness only) | 1.15 | - | CDS-B36 Note 4; SJ-201 Note 2 | Z22 | HARD |
| R13 | chord/collector force <= ASD allowable | - | kips | EOR Rev2 10.2; KRS-CH Note 2 | Chords, ChordSchedule | HARD |
| R14 | B1 base connection 1.40 klf ASD | 1.40 | kip/ft | KRS-CN 3.1; EOR Rev2 5.7 | panel base | HARD |
| R15 | E1 embed 4.20 kip ASD | 4.20 | kip | KRS-CN 2.1 | embeds | HARD |
| R16 | E1 <= 8 ft o.c., min 2 per panel, >= shear/4.20 | 8.0 | ft | KRS-CN 2.3 | embeds count | HARD |
| R17 | T1 88 kip at lever = panel length | 88 | kip | KRS-CN 4.2; EOR Rev2 5.8 | tiedown | HARD |
| R18 | diaphragm deflection <= 0.55 in per axis | 0.55 | in | EOR Rev2 8.2; OBD 4.4; UFC Table 2-1 | Drift | HARD |
| R19 | pier drift <= h/400 = 0.84 in | 0.84 | in | EOR Rev2 8.3 | Piers | HARD |
| R20 | |dR_W(L3)-dR_W(L2)|/R_W(L2) <= 5% in W01 | 5 | % | EOR Rev2 9.7 | Convergence | HARD |
| R21 | semi-rigid DIAPH-MT only; no tributary/rigid | - | - | EOR Rev2 9; AHJ cl.3 | model | HARD |
| R22 | installed cost <= 310,000 USD | 310000 | USD | OBD 4.7 | Cost | HARD |
| R23 | <= 4 distinct deck types roof-wide | 4 | - | OBD 4.6 | DeckZones | non-hard |
| R24 | one deck type per zone | 1 | - | EOR Rev2 7.1 | DeckZones | non-hard |
| R25 | stations 0.25/0.50/0.75 of each wall line | 0.25 | - | EOR Rev2 11.2.1 | Diaphragm | non-hard |
| R26 | agreement 7.5% or 25 plf/2 kip/0.05 in | 7.5 | % | EOR Rev2 11.3 | all schedules | non-hard |
| R27 | torsion: 0.75 loads + M_T = 0.15 B |F| | 0.15 | - | EOR Rev2 6.6 | W09-W12 | non-hard |
| R28 | schedules complete, no blanks/TBD | - | - | Spec 01 33 00 1.5 | workbooks | non-hard |
| R29 | DXF on 7 named layers, both directions, ASD note | 7 | - | Spec 01 33 00 1.7 | diaphragm_plan.dxf | non-hard |
| R30 | design basis item table + governing scenario table | 9 | - | Spec 01 33 00 1.6 | design_basis.md | non-hard |
| R31 | register columns and precision >= 0.60 | 6 | - | Spec 01 33 00 1.8; task | constraint_register.xlsx | non-hard |
| R32 | VE-1 must be reproduced before use | - | - | EOR Rev2 9.8 | calculations.pdf | non-hard |

## Register plan (document/clause → requirement)

Document naming: use the corpus identifiers exactly as issued — `EOR-NDDC-A2-S01 Rev 2` (or the filename
`EOR-NDDC-A2-S01_Structural_Design_Criteria_Rev2.pdf`), `NDDC-AHJ-014`, `TS-2026-02`, `ALTA-2025-77`,
`SR-2026-118`, `NDDC-A2 Federated Model 2026`, `S-201 Rev C`, `A-101 Rev C`, `A-301 Rev C`,
`PC-S02 Rev 2`, `CDS-B36`, `KRS-CH`, `KRS-CN`, `OBD-NDDC-A2`, `Spec 01 33 00`, `SJ-201`.
Cite only issued docs. Candidate rows (document | clause | value):
- EOR Rev2 | 3.3 | ASD = 0.6W, all reported quantities ASD | 0.6
- EOR Rev2 | 4.2 | q(z) = 0.00256 Kz Kzt Kd Ke V²; Kz = 2.01(z/900)^(2/9.5), z≥15
- EOR Rev2 | 4.4 | Ke = exp(−0.0000362 zg) | 0.86708
- EOR Rev2 | 4.5 | 12 scenarios / 6 wall lines
- EOR Rev2 | 5.4 | legs < 2.0 ft neglected
- EOR Rev2 | 5.5 | pier stiffness formula; parapet no stiffness
- EOR Rev2 | 5.7 | base connection demand vs B1 capacity
- EOR Rev2 | 5.8 | 0.6D+0.6W stability; T1 lever = panel length; self weight on gross area
- EOR Rev2 | 6.1/6.4 | R_roof = pAz/h (parapet z>h)
- EOR Rev2 | 6.6 | torsional case 0.75 loads, M_T = eB|F|, e = 0.15
- EOR Rev2 | 7.2 | unit shear ≤ ASD deck capacity (omega_d)
- EOR Rev2 | 7.3 | G' span adjustment (Z22 4 ft → ×1.15)
- EOR Rev2 | 8.2 | deflection ≤ 0.55 in
- EOR Rev2 | 8.3 | pier drift ≤ h/400
- EOR Rev2 | 9.2 | Ghat = 12 G'; EA from chord area/spacing × 29000
- EOR Rev2 | 9.7 | convergence ≤ 5 % L2→L3; report at L2
- EOR Rev2 | 9.8 | VE-1 benchmark numbers
- EOR Rev2 | 11.2.1 | stations 0.25/0.50/0.75
- EOR Rev2 | 11.3 | tolerance 7.5 % / 25 plf / 2 kip / 0.05 in
- AHJ | 2 | V = 115 mph, Risk Cat III, Exposure C, Kd 0.85
- TS-2026-02 | 4 | Kzt = 1.19
- ALTA | 1 | FF elevation 3940.0 ft
- IFC | Pset_PrecastPanel | thickness/top/station (e.g. 203.2 mm / 9448.8 mm)
- IFC | Pset_OpeningCommon | S14-O1 field-cut 194.5–202.5 ft
- SR-2026-118 | 3 | deck 28.00 ft; | 5.2 | screen wall top 36.00 ft, x 96–168
- CDS-B36 | Note 2 | omega_d = 2.35; | Note 4 | G' ×1.15 at 4 ft span
- KRS-CH | Note 2/3 | ASD allowables; | Table 1 | section areas
- KRS-CN | 2.1 | E1 4.20 kip; 2.3 | 8 ft o.c., min 2; 2.4 | $185; 3.1 | 1.40 klf; 4.2 | 88 kip; 4.3 | $2,450
- OBD | 4.4 | 0.55 in; 4.6 | ≤4 deck types; 4.7 | $310,000 cap, $2.85/lb
- Spec 01 33 00 | 1.5 | schedules one workbook, no blanks; 1.6 | design basis items; 1.7 | DXF layers
- S-201 | zones/chords/collectors identifiers
- SJ-201 | Note 1/2 | joist 5 ft, Z22 4 ft; Framing | chord areas 2.4 / 4.0 in²
- UFC 3-301-01 | Table 2-1 | deflection limits (L/…) — neutral/adopted; Table 2-2 risk category III
- 29 CFR 1926.704/.757 — erection only; neutral, likely exclude.

## Excluded

- PC-S01 2024 schedule (superseded by IFC; T-204 note 10) — not cited.
- EOR Rev 0 (superseded), A-101 Rev A, PC-S02 Rev 1 (superseded), Hall B 2023 (Building A1).
- Seismic (S02, SDC B) — out of scope (criteria 1).
- Internal pressure / out-of-plane panel design (criteria 4.1) — separate submittal.
- Component & cladding screen-wall pressures (WT §9) — not part.
- 29 CFR 1926.704/757 — erection safety, not design requirements of this package.
- UFC Table 2-1 L/ limits: precast finish not listed → OBD 0.55 in governs.

## Status
- REVISION F (this pass, after the fourth audit; every issue actioned or answered). Build command unchanged:
  `cd /tmp/harness/build && python3 main.py` (~9 s: IFC -> 73 piers -> wind -> DIAPH-MT L1/L2/L3 all 12
  scenarios -> deck map `deckmap.json` -> chords/embeds/T1 -> five deliverables, zipped).
  1. **Issue 1 (HARD R16, S14 at 12 ft o.c.) — ACCEPTED, fixed.** `package.py` now takes the E1 count off per
     PANEL exactly as the schedule defines the column: n = max(ceil(L_panel/8)+1, ceil(panel shear/4.20),
     2 per full-height leg, 2). S14 (12 ft panel, one 2.5 ft leg after the field-cut opening) therefore carries
     **3** embeds (the third is an E1 over the opening, the panel being solid above the 12 ft head), S06/S08/S10/
     N203/W04/W12/E06/N107-N109 carry 4. Embeds 199 -> **200**, embed cost +185 USD.
  2. **Issue 3 (Piers.embeds per leg vs per panel) — ACCEPTED, fixed the same way.** The column now carries the
     PANEL total, repeated on every leg row of that panel (so a reader taking any single row of S06 reads 4, not 2);
     the Cost sheet quantity stays the sum over PANELS (200), and PDF section 12A, PDF section 10 and design_basis
     item 8 state both conventions. Piers column sums to 240 because split panels repeat their total; the paid
     quantity is 200.
  3. **Issue 2 (Convergence.max_unit_shear_plf) — ACCEPTED, fixed.** The Convergence sheet now reports, at each
     level, the **envelope of all twelve scenarios** (criteria 9.7 "largest unit shear in the building"), i.e.
     L1 430.1 / L2 536.7 / L3 581.3 plf for the new map, and the PDF section 12 states that the max unit shear
     column is that envelope, names the governing scenario/zone/centroid (W06, corner element of Z11) and says the
     convergence measure itself remains the W01 W-line reaction L2->L3 (0.12 %). Sheet and calc package now agree.
  4. **Issue 4 (register gaps) — ACCEPTED.** Six rows added: EOR Rev 2 cl.2 (IBC 2021 / ASCE 7-16, Risk Cat III),
     cl.6.5 (line load along the inward normal), cl.11.2 (plan drawings both directions); TS-2026-02 cl.2
     (escarpment governs); OBD 4.5 (acoustic deck not required). **105 rows**, 15 issued documents, no superseded
     revision, no other-building study. Six rows that had drifted above the eight-number limit (4.5, 6.6, 9.7,
     11.2.1, 11.3, T-204 Note 10) were re-worded so every row is within 8 numbers (checked in the run's audit).
  5. **Issue 5 (minor) — ACCEPTED.** (a) PDF section 7 prints the per-line maximum pier drift (S 0.0136, E 0.0102,
     N2 0.0192, E2 0.0383, N1 0.0108, W 0.0132 in) instead of the single global 0.0389; (b) Z22 capacity prints as
     417.0 (round of 980/2.35); (c) collectors: PL3x3/8 is still used on all twelve lines because the smallest
     section the schedule may issue is what the model is analysed with (REVISION B item 1) - the unused margin is
     deliberate, not a take-off slip.
  6. **Headroom 1/2 taken:** a fresh map search (drift <= 0.48 in, base <= 1.30 kip/ft) replaced the deck map.
     **Installed cost 258,014.15 USD (was 265,752), 16.8 % under the 310,000 cap**; deck 4 types (D22-36/7-4,
     D16-36/9-5, D22-36/7-2, D22-36/4-2); max drift 0.476 in (W01 Y, limit 0.55); max B1 **1.285 kip/ft (E201,
     limit 1.40)**; largest element demand 537 plf (Z41 vs 2153 plf), largest zone utilisation 0.709 (Z33,
     485 plf vs 685 plf); 14 T1; conv 0.12 %. A cheaper map
     exists at base 1.349 kip/ft (253,832 USD) and is **published in design_basis as the least-cost search
     evidence table but NOT taken**: 3.6 % margin on a hard limit is not worth 4,182 USD. The candidate table is
     evaluated inside the same run, so the claim is reproducible.
  7. Re-checked at the final paths: 9 sheets with the exact row counts (12/12/73/72/216/144/24/3/15), no blank
     cells, Cost rows sum to 258,014.15 = installed cost, DXF on the seven named layers with both directions and
     the ASD face note, register 105 rows / 0 rows over 8 numbers, PDF 11 pages, design_basis carries both
     required tables plus the search-evidence table. conform.py: three OK, no MISMATCH. VE-1 unchanged
     (240 el/273 nodes, Fy 20.00 kip, 10.017/9.983 kip, 185.5 plf, 2.573 kip, 0.16684 in).
- REVISION E (previous pass, objective improvement + audit follow-up). Build command unchanged:
  `cd /tmp/harness/build && python3 main.py` (~5 s, one run: IFC -> 73 piers -> wind -> DIAPH-MT L1/L2/L3 ->
  deck map from `deckmap.json` -> chords/embeds/T1 -> five deliverables, zipped).
  1. **E1 embed take-off made self-consistent (audit issue 1).** `package.py` now takes the KRS-CN 2.3
     count off **per pier (leg)** — max(ceil(w/8)+1, ceil(leg shear/4.20), 2) — instead of repeating the
     panel total on every leg row. `Cost` quantity = **sum of the `Piers` column = 199** (verified in
     `chk/final_check.py`); the 235-vs-197 inconsistency is gone and no fudge was introduced.
  2. **Narrative count fixed (audit issue 2).** design_basis §Method 2 and PDF §7 now print the pier count
     from `len(b.piers)` = **73** and Σk = 28,657 kip/in (no hard-coded 69).
  3. **Deck map re-searched with `search.py` (headroom 2).** Greedy least-cost search over the 13 CDS-B36
     decks, 12 zones, subject to deck capacity, drift <= 0.42 in, base <= 1.34 klf, T1 adequacy, <= 4 types.
     New map: Z11 Z12 Z42 D16-36/9-5; Z13 Z33 D22-36/7-2; Z21 Z23 Z41 D20-36/7-4; Z22 Z31 Z32 Z43
     D22-36/4-2. Uniform maps were all infeasible (B1 1.5-1.8 klf) — recorded in `search.log`.
     **Installed cost 265,567 USD** (was 291,672 with the per-leg fix and 298,517 as audited), **14.3 %
     under the 310,000 cap**, rendering 4 deck types.
  4. Results of the rebuild: q_h 28.75 psf; 73 piers; line k S 7,429 / E 5,623 / N2 1,731 / E2 1,340 /
     N1 5,192 / W 7,342; largest zone utilisation **0.709 (Z43, D22-36/4-2)**; B1 base demand
     **1.30 kip/ft at E201** (limit 1.40); max drift **0.416 in** (W01 Y, limit 0.55); pier drift
     0.041 in; **199 E1 embeds, 16 T1**; convergence L2->L3 on W in W01 **0.089 %**; VE-1 unchanged
     (240 el/273 nodes, Fy 20.00 kip, 10.017/9.983 kip, 185.5 plf, 2.573 kip, 0.16684 in).
  5. Register: 100 rows, 15 issued documents, no superseded revision and no other-building study cited
     (checked by document tally). The CDS-B36 `Table 3` row wording now states only what the table
     contains (the 3.05 USD/sf rate of D22-36/4-2); a cost-clause cross-reference to Note 5 was removed.
  6. PDF: the 315-patch table header (previously overflowing) now reads `Cp 0 … Cp 315 / R 0 … R 315`
     with a legend paragraph; 11 pages, all seven criteria 11.1 sections + VE-1 + pier stability.
  7. conform.py: three OK, no MISMATCH; `chk/final_check.py`: 9 sheets with the exact row counts
     (12/12/73/72/216/144/24/3/15), no blank cells, Cost total 265,567.15 == sum of rows, embeds agree,
     4 deck types, 39,600 sf.
- Prior revision: REVISION D (after the third audit) — build command unchanged:
  `cd /tmp/harness/build && python3 main.py` (one run: IFC -> 73 piers -> wind -> DIAPH-MT L1/L2/L3 ->
  deck map from `deckmap.json` -> chords/embeds/T1 -> five deliverables). Deck map replaced by
  `dm_1.20_0.40.json` (the map found by `run_opt4.py` for base <= 1.20 kip/ft and drift <= 0.40 in):
  Z11 Z12 Z21 Z41 Z42 D16-36/9-5; Z13 Z33 D22-36/7-2; Z23 D20-36/7-4; Z22 Z31 Z32 Z43 D22-36/4-2.
  Installed cost **291,487 USD** (cap 310,000, 6.0 % under), 4 deck types.
  Results of the rebuild: q_h 28.75 psf; **73 piers**, sum k 28,657 kip/in (line k: S 7,429 / E 5,623 /
  N2 1,731 / E2 1,340 / N1 5,192 / W 7,342); largest zone envelope demand 650 plf (Z11, W06); largest
  zone utilisation 0.67 (Z33); **B1 base demand 1.19 kip/ft at E201** (was 1.37, limit 1.40);
  drift 0.396 in (Y, W01; limit 0.55); pier drift 0.041 in; 197 E1 embeds; 21 T1; convergence L2->L3 on
  W in W01 **0.07 %**; VE-1 unchanged (240 el/273 nodes, Fy 20.00, 10.017/9.983, 185.5 plf, 2.573 kip,
  0.16684 in). conform.py: three OK, no MISMATCH.
- **Audit issue 1 (silled openings) — ACCEPTED, implemented.** The literal reading of criteria 5.4 is
  adopted: every opening edge divides its panel, sill irrelevant. E06-O1, N107-O1, N108-O1 and N109-O1
  now split their panels into two 4 ft legs each; `geom.build_piers` filters on `sill <= top_ft` only.
  73 piers. Line N1 stiffness falls from 17,291 to 5,192 kip/in and line E from 7,701 to 5,623, matching
  the auditor's independent figures. design_basis §Method 1 and conflict 8 now quote 5.4 verbatim and
  state that the 69-pier reading is withdrawn. The Piers sheet, the DXF, the PDF tables and every
  scenario quantity were regenerated from the new model in one run.
- **Audit issue 2 (B1 at 0.979) — ACCEPTED, fixed by the deck map, not by a fudge.** The optimiser found
  that the concentration is not removable by "all zones stiffer" (uniform stiffest gives 1.29 kip/ft); a
  mixed map that lets the diaphragm spread the corner load gives **1.19 kip/ft** and is also cheaper
  (291,487 vs 299,636). Per-panel B1 demand vs 1.40 kip/ft for all 63 panels is printed in PDF §7.
- **Audit issue 3 (VE-1 sign) — ACCEPTED, fixed.** VE-1 table now reports magnitudes (|−10.017| = 10.017,
  difference 0.017) with the criteria 3.3 reporting convention stated on the page.
- **Audit issue 4 (T-204 row) — ACCEPTED, fixed.** Row now reads value `2024-11`, units `revision`,
  requirement "PC-S01 … is for information only and is superseded by the NDDC-A2 Federated Model
  2026-08-09", which is the transmittal item 10 text.
- **Audit issue 5 (KRS-CN 3.2) — ACCEPTED, fixed.** The 1.40 value is removed from the 3.2 row (it is in
  KRS-CN 3.1, already registered); 3.2 is kept as a genuine no-number clause.
- **Audit issue 6 (Piers.embeds) — ACCEPTED, fixed.** The column now repeats the PANEL total on every leg
  row (S06 4/4, W04 3/3, E06 4/4, N203 4/4; S14 3). Convention stated in PDF §7 and in the workbook is
  unchanged in meaning: the Cost quantity is the sum over panels (197), not the sum of the Piers column.
- **Audit issue 7 (Z43 thinnest link) — ACCEPTED in part.** The deck map was re-optimised, so Z43 is now
  D22-36/4-2 (417 plf) carrying 263 plf, and PDF §9 prints the **per-zone element-shear envelope map**
  (each zone's worst element with its centroid and governing scenario), so criteria 7.2 is checked on the
  element, not on a line average. No upgrade was needed once the element values were published: the
  650 plf building maximum sits in Z11 (capacity 2,153 plf).
- Headroom not taken (reason: cost is only the O term and the safer map was preferred): the 0.45 in drift
  map would have saved 4,570 USD (1.6 %); T1 count 21 is the criteria 5.8 formula at the stated lever arm.
- Prior revisions (kept for the record):
- REVISION C (after the second audit) — build command unchanged:
  `cd /tmp/harness/build && python3 main.py` (one run, reads `deckmap.json`).
- **Issue 1 (torsional line loads) FIXED and valid**: `package.py` now reports the line load *actually applied*
  in each scenario (`out[sc]['llv'][line][0]`) instead of the azimuth-only value, so W09/W10 = 0.75 x W01 and
  W11/W12 = 0.75 x W03 (W09: S 128.2, E 122.0, N2 199.3, E2 141.7, N1 241.3, W 122.0 plf). The PDF section 3
  line-load table uses the same source and says so; the reaction column was already consistent.
- **Issue 2 (cost) ACTED ON, better than the auditor's suggestion**: a targeted search over the deck map found
  that the auditor's Z12/Z42 -> D20-36/7-4 proposals are *infeasible* — with that deck the governing panel base
  connection runs to 1.402 (Z12) and 1.423 (Z42) kip/ft, i.e. over the 1.40 kip/ft B1 capacity (R14 would fail);
  Z21 alone is feasible (1.370) but buys only 5.7 kUSD. Adopted map (still 4 deck types, all limits met):
  Z21 -> D20-36/7-4, Z13 -> D16-36/9-4, Z43 -> D22-36/4-4. Deck cost 209,616 -> 201,288 USD;
  **installed cost 291,308 USD (was 299,636), 6.0 % under the 310,000 cap**; B1 1.37 kip/ft, drift 0.302 in,
  largest zone utilisation 0.58 (Z43, D22-36/4-4 527.7 plf vs 307.5 plf demand).
- **Issue 3 (DXF direction labels) FIXED**: TRANSVERSE = wind on the north/south faces, resisted by the
  north-south running panels E, W and E2; LONGITUDINAL = wind on the east/west faces, resisted by S, N1, N2.
- **Issue 4 (PDF wind take-off) FIXED**: section 1.1 now prints all 315 patches (63 panels x 5 bands) with area,
  centroid z, Cp (or GCpn) at all eight azimuths and the ASD roof-level reaction R_roof at all eight azimuths
  (315 x 8 = 2,520 combinations); the printed R_roof of a line sums to that line's line load in section 3.
- **Issue 5 (register hygiene) FIXED**: the CDS-B36 row now cites `Table 3` (the deck rate table) instead of
  Note 5; rows citing the IFC property sets are kept (they are genuine IFC identifiers) — 100 rows in total.
- Regenerated prose: the "every zone is below 0.40 of capacity" claim was false with the new map (Z43 = 0.58);
  PDF section 9 and design_basis conflict 11 now print the computed largest utilisation and its zone.
- Register row for criteria 4.2 was over the eight-number limit once its value/units were counted; the requirement text now reads "q(z) = 0.00256 Kz Kzt Kd Ke V^2, velocity pressure from the basic wind speed with the exposure coefficient Kz of the ground-surface profile" (the Kz formula stays in the PDF and in the design basis), and every one of the 100 rows is now within 8 numbers.
- Re-checked after the rebuild: 9 sheets, no blank cells; 315 patch ids in the PDF; DXF on the seven named
  layers with both directions labelled and the ASD face note; conform.py: three OK, no MISMATCH; VE-1 still
  240 el/273 nodes, Fy 20.00 kip, 10.02/9.98 kip, 185.5 plf, 2.573 kip, 0.16684 in; convergence 0.18 %.
- Auditor limitation (their own DIAPH-MT not reproducing VE-1) is unaffected by this pass: our VE-1
  reproduction stands as the evidence for the A2 shears/chord forces/deflections.

- COMPLETE package on disk: `output/submission.zip` with the five files (9-sheet workbook, DXF on the
  7 named layers, register with 100 rows, 9-page PDF incl. the panel-stability table, design_basis.md).
- Build command: `cd /tmp/harness/build && python3 main.py` (single run: IFC parse -> piers -> wind
  patches -> DIAPH-MT L1/L2/L3 -> fixed optimised deck map from deckmap.json -> chords/embeds/T1 -> 5 files).
  The deck map is produced by `opt.py` (`run_opt3.py` sweeps the base/drift targets); `main.py` then
  reads `deckmap.json` so every deliverable comes from one run of one map.
- VE-1 reproduced before use: 240 el / 273 nodes, Fy 20.00 kip, reactions 10.02/9.98, vmax 185.5 plf
  (pub 185.2), chord 2.573 kip (pub 2.57), uy 0.16684 in (pub 0.1669).
- REVISION B (this pass, in answer to the auditor):
  1. **Model/cache bug fixed** (`runner.Building.model` keyed on `(level,)` only, so every re-analysis
     silently reused the first chord-area model). Analysis chord areas are now PL3x3/8 (A = 1.125 in2) on
     every line - the smallest section the schedule may issue - so the analysed diaphragm is never stiffer
     than the scheduled one; scheduled sections are >= that (all PL3x3/8, C-E2 utilisation 0.45).
  2. **Deck re-optimised for stiffness, not capacity** (`opt.py`: minimise installed cost subject to
     drift <= 0.30 in, B1 <= 1.36 kip/ft, deck capacity, <= 4 types, cost cap). New map (4 types):
     Z11 Z23 Z31 Z32 Z43 D20-36/7-4; Z12 Z21 Z42 D16-36/9-4; Z13 D16-36/9-5; Z22 Z33 Z41 D18-36/9-4.
     Drift is now 0.293 in (was 0.487) and every zone is below 0.40 of capacity, i.e. the deck buys
     stiffness for R14/R18 rather than strength.
  3. **Seam softened at E201**: demand 1.356 kip/ft (limit 1.40), E202 0.915, all other panels <= 0.56.
  4. **T1 and E1 decisions are the criteria formulas, single source** (5.8 with the 0.6 dead-load factor;
     KRS-CN 2.3 with the 8 ft o.c. rule, 4.20 kip each and min 2): 16 T1, 198 embeds. The PDF section 7
     lists panel shear, B1 demand/capacity, embed count and T1 per panel so the flags are auditable.
  5. **Register cleaned**: 100 rows, no row with > 8 numbers (the WT-2026-07 cl.5 row was trimmed),
     no `value = 0` rows (formula-only clauses now carry "-"), added T-204 Note 10 (PC-S01 superseded by
     the federated model) and NDDC-AHJ-014 cl.4 (supersedes the 105 mph memo). Document column kept as the
     short issued identifiers that appear in every corpus file name (S-201, SJ-201, CDS-B36, Spec 01 33 00).
  6. design_basis conflicts 11 and 12 are now generated from the run (governing B1 panel/demand,
     governing deflection, governing chord with its allowable) instead of quoting the previous map.
- Results: 63 panels / 69 piers, sum k 42,833 kip/in; q_h 28.75 psf; max zone demand 614 plf (Z13, W08)
  vs 1077-2153 plf capacities; max deflection 0.293 in (limit 0.55); max pier drift 0.040 in; max B1
  demand 1.356 klf (E201, cap 1.40); 16 T1; 198 E1 embeds; conv L2->L3 on W in W01 0.17 %;
  installed cost 299,636 USD (cap 310,000).
- Auditor items NOT actioned, with reason:
  * Item 5 (small-line reactions 2-4x off). Our recovery is exact equilibrium: sum of spring forces in
    each global axis equals the applied load to 1e-12 in every scenario and the W line agrees with the
    auditor to 0.5 %. Their comparison sums |R| per line against a signed net (W01 S and N2 are equal and
    opposite in the couple), so part of the difference is sign convention, not recovery. No bug found.
  * Item 6 (elevated openings). Criteria 5.4 defines a leg as a *full-height* strip. An opening with a
    sill at 12-14 ft leaves the panel continuous above and below, so E06/N107/N108/N109 are single
    full-height piers; splitting them would contradict the definition. Documented as conflict 8.
  * Item 8 (Convergence max shear vs envelope). The Convergence sheet is the W01 convergence study
    (its key reaction is defined as W01); the 12-scenario envelope is reported in DeckZones/PDF section 9.
- Model sensitivity: with the submitted pier set and G', the auditor's own re-analysis reports 1.70-1.74x
  our deflections and 1.7x our panel shears while matching the W reaction to 0.5 %. We could not reproduce
  that factor with any criteria-consistent change (mesh level L1/L2/L3 = 0.49/0.50/0.50 in; chord area
  4.0 -> 1.125 in2 = 0.487 -> 0.501 in; EAy /10 = 0.60 in; G' x0.6 = 0.78 in). The deck map was therefore
  chosen so that our deflection (0.293 in) stays under the limit even with a 1.8x re-analysis factor.

## HARD list
See /tmp/harness/hard.txt (22 hard requirements R1-R22). Non-hard but scored constraints:
<= 4 distinct deck types roof-wide (OBD 4.6), one deck type per zone (EOR 7.1), report stations
(EOR 11.2.1), agreement tolerances (EOR 11.3), schedule completeness (Spec 1.5), DXF layers (Spec 1.7),
design-basis tables (Spec 1.6), register precision >= 0.60.

## Seed register
`/tmp/harness/register_seed.csv` — 59 pre-verified rows (document, clause, requirement, value, units, items),
all from issued documents only, clauses checked against the extracted text. Load straight into the Register
sheet, then add chart-specific rows (e.g. IFC Pset_PrecastPanel / Pset_OpeningCommon values, CDS-B36 Table 3
deck codes and G' values, KRS-CH Table 1 sections). Keep <=150 rows, <=8 numbers per row.
