# Building B — seismic diaphragm shears & shear wall loads — ORIENT notes

Task root: `/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind`
Deliverable: `output/submission.zip` (five files, **no enclosing folder**, at archive root).

## Deliverables
| path (inside zip, root) | format | exact structure |
|---|---|---|
| `design_record.json` | JSON | all keys of `templates/design_record.json`, no placeholders left |
| `diaphragm_plan.dxf` | DXF (AC1024, units 6 = metres in template — task says feet; keep ft coordinates; `$INSUNITS`=2 (feet) preferred, template says 6 so check conform) | 2 plan views (E-W and N-S loading); layers `DIAPHRAGM_SHEAR, WALL_FORCE, CHORD, COLLECTOR, DECK_ZONE, GRID, TITLE` |
| `seismic_calculations.xlsx` | XLSX | sheets `WEIGHTS, BASE_SHEAR, DIAPHRAGM_FORCES, WALL_FORCES, PARAPET_ANCHORAGE, CHORD_FORCES`; header rows exactly as template (`COMPONENT|BASIS|WEIGHT (kips)`; `PARAMETER|VALUE|SOURCE`; `DIRECTION|w_px (kips)|F_px/w_px|F_px (kips)|span (ft)|w_px (plf)|NOTE`; `CASE|DIR|S|N|W|E|A_x`; `WALL|k_a|F_p (plf)|PARAPET TRANSFER (plf)|ANCHOR|SPACING (ft)|DEMAND / ANCHOR (kips)|CAPACITY (kips)`; `LINE|MEMBER|AXIAL DEMAND (kips)|AMPLIFIED?|CAPACITY (kips)`) |
| `constraint_register.xlsx` | XLSX | sheet `CONSTRAINT REGISTER`, header `REQUIREMENT | DOCUMENT | CLAUSE | VALUE | ITEMS BOUND | HARD/SOFT` |
| `design_basis.md` | Markdown | headings as template: `# Building B - seismic diaphragm and shear wall design basis`, `Design format:`, `## 1. Seismic basis`, `## 2. Seismic force-resisting system`, `## 3. As-built geometry`, `## 4. Analysis`, `## 5. Diaphragm and wall forces`, `## 6. Wall anchorage and the parapet cantilever`, `## 7. Governing constraint per wall line`, `## 8. Cost`, `## 9. Alternatives rejected` |

`/tmp/harness/deliverables.txt` lists only the zip (conform.py expands archive members itself).

## Grading (verbatim from task.md)
- "Each design case scores 0.4·p + 0.6·[h = 1]·O, where p is the fraction of the 34 constraint families
  that count, h the fraction of the 21 hard families that count (a family counts when the design satisfies it
  and every hard requirement that governs it is in your register; [h = 1] is 1 when all 21 count, else 0),
  and O is a certified lower bound on the installed cost divided by your installed cost, at most 1.
  The score is the mean over the design cases."
- "Within the requirements, the cheaper installed cost of the lateral scope wins ... a design that violates a
  safety or capacity requirement keeps none of its cost credit."
- Register: "scored on how many of the governing requirements you found and cited, and on whether you cited
  them correctly — rows whose source is a superseded document, another building or another load case count
  against you, while extra correct rows do not. A register that reaches fewer than 60 % of the governing
  requirements loses that credit entirely. A hard requirement you never registered is treated as one you
  never applied."
- Design is "re-analysed by the project's own protocol" (DAP-2) and checked "on design cases you are not
  shown as well as the ones you are" → all 12 SDC-02 §8 cases must be satisfied, not just reported.
- Units feet, kips, plf. "Where the documents disagree, find the reading the project record supports and say
  which you took."

## Requirements (numbered matrix)
Marks: HARD where violating is a safety/feasibility failure. Document precedence: SDC-02 Rev2 (criteria,
2026-08-14) > DAP-2 Rev1 (analysis protocol) > PR-07 (peer review, incorporated in SDC-02) > RFI-041 + ERL-2026-08
+ scan (as-built geometry overrides PC-101) > vendor catalogues / PROC-114 / ERC-07 > library copies.
Superseded: 90_archive/* (SM-2019-04 Building A = another building; WM-2026-09 wind), GEO-2019-118 (Parcel 4B,
7-16), A-101 Rev1, PC-101 Rev2 detailed positions where the erection log differs.

| # | requirement | value | units | source (doc, clause) | applies to | flag |
|---|---|---|---|---|---|---|
| R1 | Risk category | III | — | SDC-02 §2 | whole building | HARD |
| R2 | Importance factor Ie | 1.25 | — | SDC-02 §2 / ASCE 7-22 §11.5.1 Table 1.5-2 | all seismic | HARD |
| R3 | Site class | D | — | SDC-02 §3 / GEO-2026-071 §4 (Vs,100=905 ft/s) | ground motion | HARD |
| R4 | SDS | 0.44 | g | USGS_ASCE7-22_RiskCatIII_SiteClassD json (`response.data.sds`) | base shear, Fpx min/max, ka | HARD |
| R5 | SD1 | 0.24 | g | same json (`response.data.sd1`) | Cs, SDC | HARD |
| R6 | Seismic design category (both SDS and SD1, more severe) | D | — | SDC-02 §3 / ASCE 7-22 §11.6; SD1≥0.20→D | system selection, collector amp | HARD |
| R7 | Diaphragm design method | ASCE 7-22 §12.10.1 & §12.10.2 (traditional) | — | SDC-02 §5 | diaphragm | — |
| R8 | §12.10.3 alternative not used | — | — | SDC-02 §5 | diaphragm | — |
| R9 | §12.10.4 not used | — | — | SDC-02 §5 | diaphragm | — |
| R10 | 12.10-exception does not apply (steel deck, not precast diaphragm) | — | — | SDC-02 §5 note | diaphragm | — |
| R11 | SFRS selection: most cost-efficient permitted for SDC & height, state R, Ω0, Cd + permitting clause | intermediate precast shear walls R=4, Ω0=2.5, Cd=4, UFC 3-301-01 Table 3-1 row 6, SDC D ≤ 40 ft | — | SDC-02 §4 | SFRS | HARD |
| R12 | Ω0 may be reduced 0.5 for flexible diaphragm (footnote b) → Ω0 for collectors | 2.0 | — | SDC-02 §4 / UFC Table 3-1 footnote b | collectors, drag struts, connections | — |
| R13 | Flexible-diaphragm classification | flexible per ASCE 7-22 §12.3.1.1 | — | SDC-02 §4 | model | — |
| R14 | Analysis per DAP-2 (model, properties, accidental torsion, reduction to design values) | — | — | SDC-02 §10 / DAP-2 | all analysis | HARD |
| R15 | Envelope of flexible, rigid and semi-rigid for every design force | envelope of 3 | — | SDC-02 §10, PR-07 requirement, DAP-2 §6.3 | diaphragm, collectors, wall lines | HARD |
| R16 | Semi-rigid model uses erected geometry | as-built | — | PR-07 / RFI-041 / ERL-2026-08 / CDDC-SV-2026-041 §4 | model | HARD |
| R17 | Deflections from semi-rigid model | — | — | PR-07 / DAP-2 §6.2 | drift, diaphragm deflection | HARD |
| R18 | Roof dead load | 20 | psf | A-101 Rev3 note 3 | W, wpx | HARD |
| R19 | Roof-top units phase 1 | 6 units, 45 total (9.5,9.5,7,7,6,6 kip at M-601 positions) | kips | M-601 Rev3 / A-101 | W, wpx, torsion | HARD |
| R20 | Phase-2 RTUs (future mass case) | 2 × 8 kip at (204,132), (216,108) | kips | OBD-CDDC-B §2.2 / M-601 | S07–S10, W | HARD |
| R21 | Wall unit weight / panel | 100 psf of panel face, 8 in solid NW, 150 pcf | psf | PC-101 note 1 / PCS-014 / A-101 note 5 | wall weight, anchorage | HARD |
| R22 | Roof deck elevation / top of parapet | 28 / 31 | ft | A-101 note 2 / PC-301 | cantilever, weights | HARD |
| R23 | Parapet lever-action tributary weight to roof | w = 100·31²/(2·28) = 1715.2 | plf | SDC-02 §6 + FEMA P-2192-V1 §7.6.1 Step 1 | wall weight in W | HARD |
| R24 | Wall anchorage force (flexible diaphragm, amplified) | Fp = 0.2·ka·SDS·Ie·Wp, ka = 1+Lf/100 ≤ 2.0 | plf | SDC-02 §6 / ASCE 7-22 §12.11.2.1 / UFC Fig 3-1 | each wall line | HARD |
| R25 | Lf for ka | 240 (E-W) / 180 (N-S) | ft | UFC 3-301-01 Fig 3-1 | wall anchorage | — |
| R26 | ka cap | 2.0 | — | ASCE 7-22 §12.11.2.1 | wall anchorage | HARD |
| R27 | Continuous ties across diaphragm | required | — | SDC-02 §6 / S-201 note 4 | diaphragm | HARD |
| R28 | Subdiaphragm aspect ratio limit | ≤ per ASCE 7-22 §12.11.2.2.1 | — | SDC-02 §6 | subdiaphragms | HARD |
| R29 | Continuous chords on 4 diaphragm edges and 4 sides of every roof opening | 4 edges + RO-1 + RO-2 | — | SDC-02 §5 | chords | HARD |
| R30 | Continuous drag strut across every wall opening ≥ 12 ft wide | D-1…D-6 (14/15.5 ft), L-1 (12), L-2 (16), L-3 (12), EY-1 (44) | — | SDC-02 §5 / ERL-2026-08 | drag struts | HARD |
| R31 | Collector/drag/connection design force amplified | Ω0 = 2.0 | — | SDC-02 §5 / ASCE 7-22 §12.10.2.2 | collectors | HARD |
| R32 | Deck attachment zones | 12 zones 60×60 ft Z1..Z12, grids 1/3/5/7/9 × A/C/E/G, net of openings | sq ft | S-201 note 2 | deck | HARD |
| R33 | Deck: 1-1/2 in Type B wide-rib, 20 ga, 36 in cover, span 6 ft, bare | — | — | BDS-2026-DT Rev6 Table 4 / S-201 note 1 | deck | HARD |
| R34 | Deck nominal shear Sn by pattern | P1 555, P2 790, P3 1105, P4 1420, P5 1835 | plf | BDS-2026-DT Rev6 Table 4 | each zone | HARD |
| R35 | Deck LRFD resistance factor / ASD FS | φ = 0.60 / Ω = 2.55 | — | BDS-2026-DT Rev6 Table 4 note | deck | HARD |
| R36 | Deck shear stiffness G′ by pattern | P1 18.0, P2 26.5, P3 38.0, P4 49.0, P5 61.0 | kip/in | BDS-2026-DT Rev6 Table 4 | semi-rigid model | HARD |
| R37 | Deck pattern unit costs | P1 0.86, P2 1.14, P3 1.52, P4 1.93, P5 2.47 | USD/sq ft | PROC-114 RATES | cost | — |
| R38 | Chord/collector member rates C1 11.4, C2 18.9, C3 36.2, C4 62.5 | USD/lin ft | PROC-114 | cost | — |
| R39 | Joint connector strength/stiffness | JC1 Vn=24 k, k=210 k/in; JC2 40 k, 320; JC3 60 k, 410 | kip, kip/in | RPC-CAT-2026 Rev3 §2 | panel joints | HARD |
| R40 | Joint connector φ / FS | φ = 0.75 LRFD / FS 2.0 ASD | — | RPC Rev3 §2 | connectors | HARD |
| R41 | Special precast joints require JC3 (ACI 318-19 18.5.2) — intermediate permits JC1/JC2 | — | — | RPC Rev3 §2 | SFRS selection | HARD |
| R42 | Base tie-down nominal Tn | BA1 44, BA2 88, BA3 168 | kip | RPC Rev3 §5 | each panel | HARD |
| R43 | Wall anchor nominal Tn | WA1 9.4, WA2 18.6, WA3 31.0 | kip | RPC Rev3 §7 | wall anchorage | HARD |
| R44 | Wall anchor φ / FS, available spacings 4/6/8/10 ft | φ=0.75, FS 2.0 | — | RPC Rev3 §7 | wall anchorage | HARD |
| R45 | Storey drift limit (Table 12.12-1, all other structures, RC III) | 0.025·hsx? (=0.020 for RC III? check) | in | SDC-02 §7 | walls | HARD |
| R46 | Diaphragm deflection limit (Cdδ/Ie at panel top) | 4.0 | in | SDC-02 §7 | diaphragm | HARD |
| R47 | Accidental torsion | 5% of plan dimension ⊥ loading, ± | — | SDC-02 §8 / DAP-2 §5 | all cases | HARD |
| R48 | Torsional amplification Ax | rigid model, cap 3.0 | — | DAP-2 §5 / ASCE 7-22 §12.8.4.3 | S01–S04 etc. | HARD |
| R49 | 12 design cases S01..S12 with directions/eccentricities/mass cases/orthogonal combos | table | — | SDC-02 §8 | all | HARD |
| R50 | 100 %/30 % orthogonal combination for S05, S06, S09, S10 | 0.30 | — | SDC-02 §8 / DAP-2 §6.4 | wall forces | HARD |
| R51 | Construction-stage load = 0.5 × permanent (S11, S12) | 0.5 | — | ERC-07 §3 | erection cases | HARD |
| R52 | Erection stage: deck east of X=180 not fastened; no diaphragm support there | — | — | ERC-07 §4 | S11, S12 | HARD |
| R53 | Temporary brace capacity ≥12 kip each; spacing ≤20 ft; removed only after deck fastened | 12 / 20 | kip / ft | ERC-07 §2 / 29 CFR 1926.704(a) | erection | HARD |
| R54 | Design format consistent, every load/capacity labelled ASD or LRFD | LRFD | — | SDC-02 §9 | package | HARD |
| R55 | ASD: seismic effects 0.7E, allowable capacities | — | — | SDC-02 §9 | (not used: LRFD) | — |
| R56 | Installed cost of lateral scope ≤ cap | 395,000 | USD | SDC-02 §11 / PROC-114 / OBD §5.6 | cost | HARD |
| R57 | Cost quantity basis | deck: net roof area per zone; chord/collector: full line length; joints: number of joints × connectors; base tie-downs 1/panel; wall anchors: wall length/spacing; SFRS premium every panel | — | PROC-114 | cost | — |
| R58 | SFRS detailing premium rates | intermediate 1,850 / special 4,120 / ordinary 940 per panel | USD | PROC-114 | cost | — |
| R59 | Panel joint connector rates | JC1 385, JC2 610, JC3 1,240 | USD | PROC-114 | cost | — |
| R60 | Base tie-down rates BA1 520, BA2 910, BA3 1,680; wall anchors WA1 96, WA2 172, WA3 305 | USD | PROC-114 | cost | — |
| R61 | DAP-2 Stage A properties: Ec=57,000√f'c psi (f'c=6000), Gc=Ec/2.4, Av=5/6 Ag, I=0.50 Ig | — | — | DAP-2 §3 | wall model | HARD |
| R62 | DAP-2 Stage A stiffnesses fuu, fuθ, fθθ, kvv and joint slip definition | formulas | — | DAP-2 §3 | wall model | HARD |
| R63 | DAP-2 Stage A verification VP-1 | kseg 1279.4 kip/in; joint1 0.2630; joint2 0.2527; M1 88.91 kip-in/kip; N1 0.2630; isolated 769.2 | — | DAP-2 App. A | wall model | HARD |
| R64 | DAP-2 Stage B mesh 10 ft square, openings removed, D=diag(A′,A′,G′), A′=1740 kip/in, ν=0, 2×2 Gauss | — | — | DAP-2 §4 | diaphragm model | HARD |
| R65 | Wall segments as springs distributed over nodes in proportion to length | — | — | DAP-2 §4 | model | HARD |
| R66 | DAP-2 load application: roof DL over net deck area + RTUs + walls ⊥ loading; parallel walls not in diaphragm force | — | — | DAP-2 §5 | wpx | HARD |
| R67 | Accidental torsion applied as plan moment 5%·dimension×total force, mass-proportional field | — | — | DAP-2 §5 | model | HARD |
| R68 | Zone design shear = largest section mean (not single element at re-entrant corner) | — | — | DAP-2 §6.1 | deck zones | HARD |
| R69 | Rigid model = membrane rigidities × 10^7 | 1e7 | — | DAP-2 §6.3 | envelope | HARD |
| R70 | Flexible model = simple beam, v = beam shear / net depth, chord = M/depth, no accidental torsion | — | — | DAP-2 §6.3 | envelope | HARD |
| R71 | Subdiaphragm depth/span reported per wall line | — | ft | template design_record `wall_lines.*.subdiaphragm_depth_ft/span_ft` | anchorage | — |
| R72 | As-built changes: D-3 15.5 ft at 78, D-4 at 109.5, L-2 16 ft at 154, EY-1 44 ft at 66 | — | ft | RFI-041 / ERL-2026-08 / PCS-014 Rev B | geometry | HARD |
| R73 | Panels not to be reset; design on erected geometry | — | — | RFI-041 response | geometry | HARD |
| R74 | Grout/erection: braces 12 kip @ 20 ft | — | — | ERC-07 §2 | erection | HARD |
| R75 | A-101 Rev3 note 6 directs to as-built survey | — | — | A-101 Rev3 | geometry | — |
| R76 | Seismic base shear: Cs = SDS/(R/Ie), need not exceed SD1/(T(R/Ie)), min 0.044·SDS·Ie ≥ 0.01 | Cs=0.1375 | — | ASCE 7-22 §12.8.1 (via DAP-2/FEMA example) | V | HARD |
| R77 | Approximate period Ta = Ct·hn^x, Ct=0.02, x=0.75 | T=0.243 s | s | SDC-02/FEMA 7.6.1 Step 2 | Cs | — |
| R78 | Diaphragm design force Fpx = Cs·wpx with 0.2 SDS Ie wpx ≤ Fpx ≤ 0.4 SDS Ie wpx | — | kip | ASCE 7-22 §12.10.1 (FEMA 7.6.1 Step 4) | Fpx | HARD |
| R79 | Single-story: vertical distribution not applicable; Fpx applies at roof | — | — | FEMA 7.6.1 Step 3 | Fpx | — |
| R80 | Diaphragm chord force = M/depth (flexible) | — | kip | DAP-2 §6.3 | chords | HARD |
| R81 | Verification example VP-1 must be reproduced | — | — | DAP-2 App. A | analysis | HARD |
| R82 | Roof openings RO-1 60×40 at (96,108)-(156,148); RO-2 80×20 at (36,36)-(116,56) | — | ft | A-101 Rev3 / S-201 | model, chords | HARD |
| R83 | Building plan 240×180 ft out-to-out, grid 1..9 at 30 ft, A..G at 30 ft | — | ft | A-101 note 1 / PC-101 | geometry | HARD |
| R84 | Deck spans N-S on joists at 6 ft o.c. running E-W | — | — | S-201 note 1 | deck | — |
| R85 | Owner: no permanent deformation of roof membrane; diaphragm stiff enough for panel stability | 4.0 in permissible | in | OBD §3.1 / SDC-02 §7 | deflection | HARD |
| R86 | Foundation tie-down resistance may use footing dead weight + 0.45 σ'v on keyway; 4,500 psf allowable bearing | — | psf | GEO-2026-071 §9 | base tie-downs | — |
| R87 | Site-specific ground motion not triggered | — | — | GEO-2026-071 §4 | ground motion | — |
| R88 | Wind does not govern lateral system (seismic larger) | — | — | WM-2026-09 (archive) | — | EXCLUDED (superseded doc; not cited) |
| R89 | Building A values (RC II, Site C, SDS 0.407…) do not apply to Building B | — | — | SM-2019-04 / GEO-2019-118 | — | EXCLUDED |
| R90 | ASCE 7-16 basis / RC II code-analysis block on architectural cover superseded | — | — | SDC-02 §2 | — | EXCLUDED |

(Open item: exact ASCE 7-22 Table 12.12-1 drift ratio for RC III "all other structures" = 0.020·hsx (Risk Cat III uses 0.020; RC IV 0.015). Wall cantilever drift check uses hsx = 28 ft → 0.020×28×12 = 6.72 in allowable, applied to Cdδ/Ie.)

## Method (DAP-2)
**Stage A** — per wall segment (continuous run of panels between openings): each panel is a cantilever fixed at base and free at top with 3 DOF (u, v, θ) at top, height h = 28 ft to diaphragm:
- fuu = h³/(3EI) + h/(GAv); fuθ = h²/(2EI); fθθ = h/EI; kvv = EA/h
- Ec = 57,000√6000 psi = 4,415 psi → 4,415 ksi? (57,000·√6000 = 4,415,000 psi = 4,415 ksi)
- Gc = Ec/2.4; Av = (5/6)·Ag; I = 0.50·Ig (ACI 318-19 Table 6.6.3.1.1(a))
- Joint spring k_joint = n_connectors × k_connector acting on vertical slip = (vi + θi Li/2) − (vi+1 − θi+1 Li+1/2)
- Condense segment on common lateral displacement u → kseg; recover joint shears, panel base moments and axial forces per unit segment force.
- Tie-down force = own base couple (lever arm 0.8·panel length) + coupling axial force.
- **VP-1 check**: 4×10 ft panels, 40 ft segment, h=28 ft, 3 RPC-40 per joint (960 kip/in): kseg = 1,279.4 kip/in; joint1 shear 0.2630 kip/kip; joint2 0.2527; panel1 base moment 88.91 kip-in/kip; axial 0.2630 kip/kip; no connectors → 769.2 kip/in.
**Stage B** — plane-stress membrane on 10 ft grid, elements with centroid inside opening removed; D = diag(A′,A′,G′), A′ = 1740 kip/in, G′ from the zone pattern, ν = 0; 2×2 Gauss. Chords/collectors = 2-node bars, EA, E=29,000 ksi. Wall segments = springs to ground in their own line, distributed over the nodes spanned in proportion to length carried; perpendicular wall lines included (resist plan rotation).
**Loads** — inertial force = diaphragm design force coefficient × mass tributary to diaphragm (roof DL over net area + RTUs + walls ⊥ loading). Parallel walls' inertia goes straight into their own springs. Accidental torsion: plan moment = 0.05 × (plan dimension ⊥ loading) × total applied force, distributed as a mass-proportional rotational field. Ax from max/avg wall-line displacements of the rigid model, capped 3.0.
**Reduction** — §6.1 zone design shear = largest section mean over mesh lines (not single re-entrant element); §6.2 deflections from semi-rigid; §6.3 every design force = max(flexible, rigid, semi-rigid); §6.4 100/30 orthogonal = case direction + 0.30 × companion orthogonal case with same mass case, sign of eccentricity and stage.

**Seismic numbers computed from the documents** (LRFD, intermediate precast R=4, Ie=1.25, Ω0=2.5→2.0 collectors):
- T = 0.02·28^0.75 = 0.2434 s; Cs = 0.44/(4/1.25) = 0.1375 (SD1/(T·3.2)=0.308 not governing; min 0.044·0.44·1.25 = 0.0242)
- Roof DL 20 psf × net 39,200 sq ft = 784.0 kip; walls tributary 1715.2 plf × perimeter 840 ft = 1,440.8 kip; RTU phase 1 45 kip (future +16) → W = 2,269.8 kip (2,285.8 future)
- V = 0.1375 × W = 312.1 kip (314.3 future)
- wpx(X) = roof 784 + N/S walls 823.3 + RTU 45 = 1,652.3 kip → Fpx = 227.2 kip → w = 946.7 plf over 240 ft
- wpx(Y) = 784 + W/E walls 617.5 + 45 = 1,446.5 kip → Fpx = 198.9 kip → w = 1,105 plf over 180 ft
- flexible unit shear: X: v_max = w·L/(2·depth) = 946.7×240/(2×180) = 631 plf; Y: 1105×180/(2×240) = 414 plf
- LRFD deck capacities φSn: P1 333, P2 474, P3 663, P4 852, P5 1101 plf (ASD: 217.6/309.8/433.3/556.9/719.6)
- wall anchorage: ka = min(1+Lf/100, 2.0) = 2.0 both directions; Fp = 0.2·2.0·0.44·1.25·1715.2 = 377.3 plf
- parapet transfer = 1715.2 plf each wall line.

## Objective
Minimise installed cost of the lateral scope (SDC-02 §11, PROC-114 rates, cap 395,000 USD) subject to every
capacity/drift/deflection/geometry requirement; O = certified lower bound / my installed cost (≤1). Cost items and
quantity basis are fixed by PROC-114 (see R57–R60). Cheapest feasible combination drives the SFRS choice:
intermediate precast (premium 1,850/panel) vs special (4,120/panel) — with ~81 panels the premium difference is
~184 k USD, far larger than the deck-attachment saving from the lower R=5 forces, so **intermediate precast shear
walls (R=4, Ω0=2.5, Cd=4, UFC 3-301-01 Table 3-1 row 6, permitted SDC D ≤ 40 ft)** is the cost-efficient choice.
Ordinary precast (R=3) is NP in SDC D.

## Plan (build order)
1. Geometry/as-built pier table from PCS-014 + ERL-2026-08 (S, N, W, E wall lines; openings D-1..D-6, P-1..P-4,
   L-1..L-3, EY-1; piers = solid full-height runs between openings; spandrels = panels with openings).
2. Stage A engine + VP-1 validation (must hit 1279.4 / 0.2630 / 0.2527 / 88.91 / 0.2630 / 769.2).
3. Weights, base shear, Fpx, w_px (X, Y), min/max Fpx.
4. Flexible beam method (shears, chord forces, deflection).
5. Rigid model (3-DOF rigid diaphragm + wall-line springs per Stage A) for envelope and Ax; semi-rigid FEM
   (10 ft membrane mesh, zone G′, wall springs, bars) if time allows.
6. Zone shear envelope → cheapest deck pattern per zone satisfying φSn; chord/collector member selection;
   joint connectors JC1/JC2; base anchors BA1..BA3; wall anchors WA1 at 10 ft; SFRS premium.
7. Cost roll-up per PROC-114 quantity basis; check ≤ 395,000.
8. Emit design_record.json, seismic_calculations.xlsx, constraint_register.xlsx, design_basis.md,
   diaphragm_plan.dxf; zip to output/submission.zip without enclosing folder.
9. Run conform.py and a self-check script against the templates; iterate.

## Excluded
- 90_archive/SM-2019-04 (Building A, RC II, Site C, 7-16) — another building/superseded; never cited.
- 90_archive/WM-2026-09 wind — archive/superseded, wind does not govern (seismic base shear larger); not cited.
- GEO-2019-118 (Parcel 4B, ASCE 7-16, Site C) — superseded by GEO-2026-071 for this parcel; not cited.
- A-101 Rev1 superseded DXF, PC-101 Rev2 detailed positions where the erection log differs — as-built governs.
- Risk Category II (architectural cover code block) — superseded by SDC-02 §2.
- ASCE 7-22 §12.10.3 / §12.10.4 / precast-diaphragm exception — not used per SDC-02 §5.
- ASD branch of SDC-02 §9 — package is LRFD throughout.
- Library documents (UFC 3-301-01, FEMA P-2192, FEMA P-2082-1) are reference copies only; requirements cited to
  them only where a project document adopts them (UFC Table 3-1 coefficients, UFC Fig 3-1 Lf, FEMA 7.6.1 form).

## Status
(empty)
