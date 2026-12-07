# dc_model hall_seed000_d000 — overhead MEP routing (ORIENT notes)

## Task in one line
Rebuild a data hall (27000 x 21000 mm interior, 128 cabinets) from 7 PNG sheets as an IFC4
coordination background, then route telecom cable tray (CT-1), power busway (BW-1) and chilled-water
pipe (CHW-1) overhead (under-floor plenum allowed) as straight axis-aligned segments, clash-free,
connected to their service entries, serving every rack row and every CRAH, code-compliant, as short
as practical. Deliverable = one self-contained script `output/solution.py` (ifcopenshell 0.8.4 +
numpy only, no network, no PNG reading at runtime, <300 s, deterministic, literals baked in) that
writes an IFC4 file to `sys.argv[1]` (default `output/model.ifc`).

## Files given (input/, 7 PNG, 1600x1100 px each, no other data)
- `A-101.png` EQUIPMENT PLAN (governing for plan positions, rows, tiles, legend, notes)
- `A-301.png` BUILDING SECTION 1/A-301 (governing for elevations)
- `A-601.png` EQUIPMENT SCHEDULES (cabinet / CRAH / PDU schedules + cabinet type schedule)
- `A-602.png` CONTAINMENT, PATHWAY AND CONSTRUCTION DATA (pathway sizes, elevations, separations)
- `M-101.png` CHILLED WATER (CHW entry, CRAH connections)
- `E-101.png` BUSWAY & PDU (busway/telecom entry, PDU positions)
- `F-101.png` SPRINKLER GRID (head positions/spacings)
No document is formally superseded. Precedence used: A-301 governs elevations, A-602 governs
pathway sections/separations and construction datums, A-601 governs sizes/quantities, A-101 governs
plan geometry/tiles/facings, M-101/E-101 govern service entries, F-101 governs sprinkler heads.

## Key extracted numbers (mm unless stated)
### A-301 SECTION (datum FF ±0)
- CABINET 2000 high; containment roof "55.5 ROOF" (roof underside +2000, top +2055.5)
- CEILING SLAB SOFFIT **+3600**
- SPRINKLER DEFLECTOR 25.4 below soffit → **+3575** (A-602 section says DEFLECTOR +3575)
- 460 clear below every deflector → **no service above +3115**
- MINIMUM CLEAR HEIGHT **2600** (ANSI/TIA-942) → **no service below +2600** in occupied area
- FINISHED FLOOR ±0, TOP OF STRUCTURAL SLAB **-900**, 865 PLENUM / 900 ACCESS FLOOR
- Overhead pathway zone = 2600..3115 (515 mm band, per A-602 section)

### A-602 CONTAINMENT / PATHWAY / CONSTRUCTION
Cold-aisle containment schedule:
- CAC-BC (contains rows B/C) and CAC-DE (rows D/E): 2 roof panels, ROOF WIDTH **1400**,
  ROOF THICKNESS **55.5**, ROOF UNDERSIDE **2000**, **4 END DOORS** each, DOOR **60 x 2055.5**.
Pathway section schedule (all permitted OVERHEAD OR PLENUM i.e. also under-floor allowed):
- CT-1 TELECOM, cable tray ladder, **683 x 127**, separation/support: **300 FROM POWER**
- BW-1 POWER, busway, **128 x 147**, support **AT 1500 MAX**
- CHW-1 CHILLED WATER, steel pipe **DN100, OD 114.3**, **INSULATE 25 MIN**
General construction data:
- FINISHED FLOOR ±0 (top of access-floor panel); TOP OF STRUCTURAL SLAB -900;
  ACCESS FLOOR PANEL **35 THK**, 600 tile grid per A-101; CEILING SLAB SOFFIT +3600;
  MINIMUM CLEAR HEIGHT 2600 (ANSI/TIA-942, nothing below); SPRINKLER STANDOFF 460
  (clear below every deflector).

### A-601 SCHEDULES
Cabinet schedule (row / tags / qty / first tile / last tile / bay sequence west→east):
- A RACK-A01..A22 22 D05 AF05 `4C1·CU·3C1·N1·3C1·CU·CA·6C1·SP·CU·5C1`
- B RACK-B01..B23 23 D10 AG10 `4C1·CU·5C1·2N1·CU·CA·7C1·SP·CU·5C1`
- C RACK-C01..C18 18 D14 AF14 `3C1·CU·6C1·2—600·CU·CA·N1·4C1·CU·SP·C1·2—600·3C1`
- D RACK-D01..D23 23 D19 AG19 `4C1·CU·3C1·2N1·2C1·CU·CA·7C1·SP·CU·5C1`
- E RACK-E01..E22 22 D23 AF23 `4C1·CU·5C1·N1·C1·CU·CA·6C1·SP·CU·5C1`
- F RACK-F01..F20 20 D28 AG28 `4C1·CU·5C1·2—600·CU·CA·2N1·5C1·SP·—600·CU·4C1`
  (quantities sum to 128; C and F sequences need pixel verification — "2—600" may be a
  1200-wide pair or a gap; row B note says "23 CABINETS AND 3 IN-ROW UNITS, 18000 OVERALL,
  SCALE 1:200" → row overall length 18000 including in-row CRAHs plus end doors.)
Cabinet TYPE schedule: C1 SERVER CABINET 600 WIDE, depth 1200, 42RU, h2000, qty **119**,
standard outline; N1 DISTRIBUTOR CABINET 800 WIDE, depth 1200, 42RU, qty **9** (heavy outline).
All cabinets: DEPTH 1200, 42 RU, HEIGHT 2000, FRONT FACES SOUTH (rows A,C,E) / NORTH (rows B,D,F),
8.0 kW/cab, LOAD 1363 kg. (1U = 44.45, EIA/ECA-310-E, 42U = 1867 internal.)
CRAH schedule: CRAH-01..04 PERIMETER qty 4, tiles B01, P01, AC01, AQ01, PLAN **1200 x 900**,
HEIGHT 2000, 100 kW, 20000 m3/h, FRONT FACES NORTH, service CHILLED WATER **DN100**;
CRAH-A/B/C/D/E/F nn IN ROW qty **18** (3 per row per A-101), tiles PER A-101, PLAN **600 x 1200**,
HEIGHT 2000, 50 kW, 9000 m3/h, FRONT FACES PER ROW, CHW **DN50**.
PDU schedule: PDU-01..06, serves rows A..F, tiles AJ05/AK10/AJ14/AK19/AJ23/AK28, PLAN
**762 x 813**, HEIGHT **1959**, 225 kVA, FRONT FACES SOUTH (A,C,E) / NORTH (B,D,F),
WORKING SPACE **900 FRONT**.

### A-101 PLAN
- Interior 27000 (E-W) x 21000 (N-S). Structural grid A/B/C at 8400/8400/8400 = 25200 between
  column centres (columns shown as dark squares, cut at the plan cut line, full height 0..3600).
- N-S dimension chain (north→south): 4200/3000/2400/3000/2400/3000/3000 = 21000.
- E-W chain: 8400/7800/8400/4238 (verify with pixels) + overall 27000/18400.
- Access floor tile grid 600, origin at SOUTH-WEST INTERNAL COLUMN; columns lettered (AA, AF, AK,
  AP, AU, AZ, BE, BJ, BO, BT = every 5th line, i.e. 45 tiles across), rows numbered 1.. northward
  (labelled 1,6,16,21,26,31,36).
- Derived row centrelines from south interior face using tile row numbers (y = 600 x row no.):
  A@3000, B@6000, C@8400, D@11400, E@13800, F@16800. These reproduce the chain exactly:
  north wall→F 4200, F-E 3000, E-D 2400, D-C 3000, C-B 2400, B-A 3000, A→south 3000.
  Cabinets 1200 deep → each row spans centreline ±600.
- 6 rack rows E-W: RACK-A..F (left segment named xx01, right segment named xx##);
  128 cabinets = 119 x 600 C1 + 9 x 800 N1.
- In-row CRAHs CRAH-A01..A03, B01..B03, C01..C03, D01..D03, E01..E03 (full cabinet bay, hatched).
- Perimeter CRAHs CRAH-01..04 along the south wall inside the room (tile row 01, y ≈ 0..900,
  1200 wide x 900 deep, front faces north) — this is the "900 TO CRAH FACE" dimension.
- Perimeter CRAH-F01/F02/F03 along the north side near the 800 distributor bay (see M-101 plan);
  "1200 CLEAR" note at the north-east.
- PDUs PDU-01..06 along the east side, one per row, front face flush with that row's front face,
  working space 900 in front; dashed boxes = reserved/future PDU positions (do not model as
  equipment, but the 1800 dedicated space applies above modelled PDUs).
- Cold aisles (blue, contained) vs hot aisles (pink); heavy line on a row = FRONT face. Fronts face
  the cold aisle (A south / B north → cold aisle A-B; C-D; E-F). Wider aisle is not always the cold
  one; pitch class C = wide hot: cold 1200 clear, hot 1800 clear.
- Rows broken per ANSI/BICSI 002 (16 m cap); aisle E edge common to every row, W edge steps.
- Plan notes (A-101): all dims mm, do not scale; rows located to row centreline (chain-dashed);
  width/depth/RU/quantity per A-601; tile grid 600 from SW internal column; heavy line = front
  face; in-row CRAHs take a full bay and are CHW consumers; PDU front flush with row front face;
  KEYED notes: 1 room outline as dimensioned (no slab in this area), 2 WEST SERVICE STRIP keep
  clear of cabinets (service trunks and risers), 3 PDU line – working space NFPA 70 110.26(A),
  4 future rows NOT in contract — do not model, 5 cross aisle circulation/egress keep clear.
- Symbol legend: server cabinet grey, CRAH green hatch, PDU orange hatch, cold-aisle containment
  blue, structural column dark grey. "900 TO CRAH FACE", "1200 CLEAR", "18400" overall at north.

### M-101 / E-101 ENTRIES
- M-101: "CHW SUPPLY + RETURN ENTRY, 2 x DN100" — both pipes enter at the WEST wall at the
  cross-aisle band between rows C/D (tile rows ~19-20, y ≈ 11400-12000); entry marker circle on
  the west wall at x = 0. In-row CRAHs are DN50 branches off this.
- E-101: "BUSWAY FEED + TELECOM RISER ENTRY" — same west-wall location (cross aisle, y ≈ 11400-12000).
  PDUs sit on the east side at x ≈ 21000-22000, one per row; busway must run to each PDU row and the
  telecom tray to each rack row.
- 0900 (9600?) dimension on the west edge of M-101/E-101 – verify (vertical dim on the entry strip).

### F-101 SPRINKLER
- Heads (crossed circles) on a 3000 typ grid with 1500 offset from the walls ("1500 / 3000 TYP" and
  "3000 TYP" on the left edge); rows of heads at ~1500, 4500, 7500, 10500, 13500, 16500, 19500 in Y.
- Extra/solid-dot heads staggered 1500 between certain rows (below containment roofs / wide runs) —
  these are the "heads beneath runs wider than 1200 mm and beneath containment roofs".
- Deflector elevation +3575 (A-602 section), i.e. 25.4 below the +3600 soffit.

## Deliverables
1. `/app/files/dc_model__hall_seed000_d000__mep_routing/output/solution.py` — self-contained builder
   script (bundled with ifcopenshell 0.8.4 + numpy only, imports nothing else, no PNG reads,
   writes argv[1] default `output/model.ifc`, runs <300 s, deterministic).
2. `/app/files/dc_model__hall_seed000_d000__mep_routing/output/model.ifc` — IFC4 output produced by
   running the script (default path); must pass `ifcopenshell.validate(..., express_rules=True)`.
3. `/app/files/dc_model__hall_seed000_d000__mep_routing/output/reconciliation.json` — OPTIONAL
   diagnostic (drawing-note reconciliation log). Absence is not a gate failure.

## Grading (quoted / paraphrased from task text)
- Pipeline: "schema gate → clash gate → connectivity gate (each 0 if failed), then
  `score = compliance × min(1, L_opt / L_yours)` — material efficiency against the reference route,
  discounted by code violations." So any gate failure ⇒ score 0.
- Zero hard clashes: one solid overlapping another by > 2 mm anywhere fails.
- Connectivity: each service must be ONE connected network reaching its service entry; every row
  served along >= 80 % of its length by all three services (within 2500 mm across the row); CHW
  within 2500 mm of every CRAH.
- Code: 2600 min headroom; 460 clear below every sprinkler deflector + NFPA 13 obstruction rule
  within 450 below a deflector; heads required beneath runs wider than 1200 mm and beneath
  containment roofs; 300 mm tray-busway separation on at least one axis; no CHW in the 1800
  dedicated space above a PDU; 25.4 pipe insulation counts in clashes; under-floor plenum usable.
- Modelling contract: IFC4, `ifcopenshell==0.8.4`, millimetre project units but placement-matrix
  translations in METRES, 2D profile points only, prescribed spatial structure, exact element
  classes (e.g. racks = IfcFurniture / USERDEFINED / "Rack"), required `Pset_DCM_*` property sets,
  correct facing rotations about the footprint centre. Validate with `express_rules=True`.
- Script must run headless in 300 s, deterministically, no network, no reading the PNGs back.
- Diagnostics (reported, not scored): per-sprinkler vertical clearance to each service below;
  PDU-top to nearest CHW pipe clearance; tray-busway separation; centreline length below FF and in
  the overhead plenum (=> routes must be placed so these are measurable); every segment an
  unambiguous elevation rel. FF; supports/hangers optional (IfcElementAssembly /
  IfcBuildingElementProxy with ObjectType containing "Support"/"Hanger", max support spacing per
  drawings: BW-1 1500, CT-1 300 from power); drops/terminations optional (ObjectType containing
  "Drop"/"Tap"/"Termination"); reconciliation.json optional.

## Requirements matrix
| # | Requirement | Value | Source | Applies to | HARD |
|---|---|---|---|---|---|
|R1|No hard clash: no two solids overlap >2 mm|>2 mm = fail|Task text|all model solids|HARD|
|R2|Minimum clear headroom above FF|2600|A-301, A-602 (ANSI/TIA-942)|all services/u.g. equipment below|HARD|
|R3|Clear below sprinkler deflector|460 (deflector +3575 → service top <= +3115)|A-301, A-602, task|all overhead services|HARD|
|R4|NFPA 13 obstruction rule under deflector|within 450 below deflector|task|services below heads|HARD|
|R5|Heads required beneath runs >1200 wide and beneath containment roofs|n/a|task, F-101|sprinkler layout|HARD|
|R6|Tray–busway separation on at least one axis|300|A-602 CT-1, task|CT-1 vs BW-1|HARD|
|R7|No CHW in dedicated space above a PDU|1800 above PDU (PDU top +1959 → +3759)|task, A-601|CHW pipes|HARD|
|R8|CHW insulation counts in clashes|25.4 min (OD 114.3 → 165.1)|A-602 CHW-1|CHW|HARD|
|R9|Cabinet footprint/height|C1 600x1200, N1 800x1200, h2000, 42RU|A-601|racks|no|
|R10|CRAH perimeter|1200x900 h2000, front north, CHW DN100|A-601/A-101|CRAH-01..04|no|
|R11|CRAH in-row|600x1200 h2000, front per row, CHW DN50|A-601/A-101|18 units|no|
|R12|PDU|762x813 h1959, front flush with row front face, 900 working space|A-601/A-101|PDU-01..06|no|
|R13|Containment roof underside / width / thickness|2000 / 1400 / 55.5, doors 60x2055.5, 4 end doors per CAC|A-602|CAC-BC, CAC-DE|HARD (clash vs routes)|
|R14|Access floor|panel 35 thk, 600 grid, slab top -900, plenum 865|A-301/A-602|floor|no|
|R15|Columns run full clear height|0..+3600|task, A-301|structural columns|HARD (clash)|
|R16|Service entry points|CHW 2xDN100 + busway + telecom riser at WEST wall, cross aisle y≈11400-12000|M-101/E-101|all services|HARD (connectivity)|
|R17|Row service coverage|>=80 % of row length within 2500 mm, each of 3 services|task|6 rack rows|HARD|
|R18|CRAH reach|CHW within 2500 mm of every CRAH|task|22 CRAH|HARD|
|R19|One connected network per service reaching its entry|single network|task|3 services|HARD|
|R20|Busway support spacing (if supports modelled)|1500 max|A-602 BW-1|supports|no|
|R21|Tray support/separation from power|300 from power|A-602 CT-1|tray|HARD (same as R6)|
|R22|Tray section / busway section / pipe size|683x127 / 128x147 / DN100 OD114.3|A-602|routes|no|
|R23|Sprinkler deflector elevation|+3575, 3000 typ grid, 1500 from walls|F-101/A-602|heads|no|
|R24|IFC4 schema, mm units, metres in matrix translations, 2D profiles|contract|Task text|IFC output|HARD|
|R25|Pset_DCM_* on prescribed elements|required|Task text|elements|HARD|
|R26|Validate express_rules=True passes|no errors|Task text|model.ifc|HARD|

## Method
### Coordinate frame used (recommended literals)
X = east from the west interior wall face (0..27000), Y = north from the south interior wall face
(0..21000), Z = up from finished floor (FF = 0). Metres for matrix translations (divide by 1000).
Derived plan grid:
- Row centrelines Y: A 3000, B 6000, C 8400, D 11400, E 13800, F 16800 (rows span ±600).
- Cold aisles (contained, roof 1400 wide, underside 2000, 55.5 thick): between A/B, C/D, E/F.
  Hot aisles between B/C, D/E (1800 clear).
- Structural columns at grid intersections 8400/16800 (A,B) in X and per A-101 in Y (verify by
  pixel: dark squares ~600x600, full height 0..3600); column count/positions to be measured.
- Rack rows: bay sequence per A-601, west→east accumulation starting at each row's first tile;
  overall row length 18000 for row B (scaled 1:200 detail). Measure first/last tile X per row from
  A-101 pixels and check against the sequence sums.
- Entries: CHW 2xDN100 and busway+telecom at west wall, Y ≈ 11400-12000 (cross aisle), i.e. the
  cross-aisle band between rows C and D.
### Suggested routing (to be optimised)
- Trunk north–south along the west service strip (x ≈ 600..1200, keep clear of cabinets), then
  branch east along each hot aisle above the rows: tray and busway as two parallel tiers/horizontal
  offsets 300 apart (e.g. busway at x offset, tray +300 in X or 300 lower in Z); CHW as supply and
  return pair (DN100 + 25.4 insulation) in a third lane, dropping to each CRAH with DN50 branches
  (Drop/Termination sub-elements).
- Vertical band 2600..3115 for overhead. Tray 127 high (top <= 3115 => soffit-fixed at 2988..3115),
  busway 147 (2853..3000 or similar), pipe OD 165.1 (centre 2690..2855). Keep each service a single
  elevation where possible; Z tiers are unambiguous per segment.
### IFC modelling conventions (from task contract)
- Project length unit = millimetre (IfcSIUnit PREFIX MILLI), but every axis2placement3d Location
  in metres; profile outlines (IfcArbitraryClosedProfileDef / rectangle profiles) in 2D only.
- Spatial structure: IfcProject → IfcSite → IfcBuilding → IfcBuildingStorey (LEVEL/Data Hall) →
  elements with IfcRelContainedInSpatialStructure.
- Racks: IfcFurniture, PredefinedType USERDEFINED, ObjectType "Rack"; facing rotation about
  footprint centre (south-facing = 0, north-facing = pi).
- CRAH/PDU: IfcBuildingElementProxy (ObjectType "CRAH"/"PDU") unless another class is prescribed.
- Columns: IfcColumn. Floor/access floor: IfcSlab or IfcCovering. Containment: IfcBuildingElementProxy
  ObjectType "ColdAisleContainment". Sprinkler heads: IfcFireSuppressionTerminal.
- Routes: IfcCableCarrierSegment (tray), IfcCableCarrierSegment/IfcDuctSegment or
  IfcBuildingElementProxy for busway, IfcPipeSegment for CHW; one element per segment (direction or
  tier change = new segment).
- Property sets: Pset_DCM_* (names to be decided when the grader-facing names are inferred) —
  at minimum carry identity/tag, size, elevation, service type on every element.

## Objective
Minimise total service centreline length L_yours (tray + busway + CHW, overhead and under-floor
both counted where placed) relative to the reference route L_opt: score = compliance (<=1, reduced
by code violations) × min(1, L_opt/L_yours). All measured in mm along centrelines.

## Plan (ordered)
1. Extract plan geometry: use /tmp/harness/img.py (pure-zlib PNG reader/writer) to crop and zoom
   each sheet; measure pixel coordinates of columns, rows, CRAHs, PDUs, entries; convert with the
   27000/21000 interior extents and the dimension chains; save all literals in a python data module.
2. Build background model (columns, access floor + plenum, racks with correct facing, in-row and
   perimeter CRAHs, PDUs, containment roofs/doors, 22 sprinkler heads, 2 end doors) → get
   a working IFC early, then iterate.
3. Route services (west trunk + aisle branches + drops), check clashes/clearances with a local
   numpy AABB checker (solids as boxes; pipe as cylinder AABB + insulation) before writing IFC.
4. Verify: schema gate (ifcopenshell.validate express_rules=True), clash gate (own checker),
   connectivity gate (graph of segments sharing endpoints; row coverage; CRAH distance).
5. Optimise length (dedupe collinear segments, share trunks, minimal branches), keep 300 separation
   and band 2600..3115.
6. Emit optional reconciliation.json with the numeric notes from the sheets.

## Excluded / not applicable
- Future cabinet rows (A-101 keyed note 4) — explicitly "NOT in contract — do not model".
- Spare positions "SP" and dashed reserved PDU spaces — not contract equipment.
- "1200 CLEAR" / "900 TO CRAH FACE" are layout dims, not extra equipment.
- Supports/hangers, drops/terminations, reconciliation.json are optional diagnostics.
- Under-floor plenum routing allowed but counts in L; the task's "overhead" framing plus diagnostics
  (below-FF vs overhead lengths) implies both are measurable — grading allows either.

## Status
BUILT (rev 7). Build command (one run writes every deliverable):
`cd /tmp/harness/build && python3 build.py`
- `output/solution.py` — self-contained builder (ifcopenshell 0.8.4 + numpy; no PNG reads; ~3 s)
- `output/model.ifc` — IFC4 from that script; byte-identical reruns
  (md5 c5757194552aea31bc55b869a9ccffa7), express_rules errors 0
- `output/reconciliation.json` — 26 requirement rows (R1..R26) + achieved diagnostics +
  per-row rack table + per-head clearance table + precedence/conflict log

### What changed in rev 7 (all through the build script)
1. **Issue 1 (units) fixed — whole-score risk removed.** `mm()` now returns the value in
   project units (millimetres), so LENGTHUNIT METRE-MILLI, the IfcRectangleProfileDef
   dimensions, the extrusion depths and the IfcAxis2Placement3D translations are all in
   millimetres. Read back with `ifcopenshell.geom` (no fudge) the file is
   **27000 x 21000 x 3600 mm**, 0 hard clashes, 278 elements. It was 27 mm with 38 503
   overlapping pairs before. Audit script: `/tmp/harness/build/audit.py`.
2. **Issue 2 (R8) fixed.** CHW clash envelope is 168.3 mm OD over insulation per M-101
   note 4 (was 165.1). Pipe band 2625.85..2794.15 mm; min headroom 2625.85 >= 2600,
   32.85 mm clear under the busway bottom (2827); no clash.
3. **Route length cut 235 611 -> 218 948 mm (-16 663, -7.1 %)** with no requirement lost:
   - every E-W lane trimmed from x = 19 800 to x = 18 000 (rows still served: the last
     1800 mm of each row is inside the 2500 mm proximity radius);
   - busway branches trimmed to x = 17 350, i.e. 300 mm clear of the new tray east trunk;
   - CHW south header trimmed 23 900 -> 23 000 (CRAH-04 surface distance 2383 mm);
   - CT-1 / BW-1 / CHW-1 = 64 647 / 59 974 / 94 327 mm.
   Measured coverage from the shipped file: CT-1 98.9-100 %, BW-1 95.8-98.9 %,
   CHW-1 95.6-100 % of every row (limit 80 %).
4. **Issue 4 fixed.** R18 row now states the metric (horizontal surface distance on the
   insulation envelope) and both numbers: worst 2383.0 mm (CRAH-04 in this revision);
   the register and the JSON agree.
5. **Issue 5 fixed.** reconciliation.json has a new M-101 note-4 row (168.3 OD) and a
   "M-101/E-101 vs task text" row recording that the entries are modelled at y = 9400 /
   10200 / 10400 / 10700 (cross aisle 9000-10800, per the drawn markers) and NOT at the
   task text's approximate y 11400-12000, which would sit inside row D.
6. **Issue 3 NOT changed (documented, non-scoring).** Row D still ends at x = 20 150.
   The layout search keeps every scheduled bay width and column abutment; the residual
   cannot be absorbed because row D has no spare (CA/SP) position east of the X=16 800
   column. Recorded in `achieved.rack_rows` and in the A-601-vs-A-101 note.
7. **Issue 6 NOT changed (optional diagnostics).** Drops/terminations and hangers are still
   not modelled: their length would be counted in L_yours (the scored quantity) and any
   hanger rod crosses the +3575 deflector plane of the 71-head grid. Recorded honestly as
   `supports_hangers_modelled: 0`, `drops_terminations_modelled: 0`; the CHW-CRAH
   relationship is published as an explicit measured distance instead.

### Self-check after rev 7 (`python3 build.py` + `python3 audit.py output/model.ifc`)
express_rules errors 0; geometry extent 27000 x 21000 x 3600 mm; all-pairs hard clashes 0;
tray-busway 304.5 mm (own AABB) / 304.7 mm (from file); clear below deflector 464.0 mm;
highest service top 3111.0; min headroom 2625.85 mm; 0 CHW in the 1800 PDU dedicated
space; PDU-top to nearest CHW 415.8 mm; worst CHW-to-CRAH 2383 mm; R5 worst roof run
3000 mm; census 128 racks (119 C1 + 9 N1), 22 CRAH, 6 PDU, 18 columns, 4 roofs, 8 doors,
71 heads, 278 elements.
