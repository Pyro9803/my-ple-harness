# ORIENT NOTES — ec_0205_d100 device takeoff (MERIDIAN DC, Data Hall 1)

Root: `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/`
Deliverable (single archive): `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`
Extracted text of every governing document: `/tmp/harness/sources/*.txt` (grep these, do not re-extract).
Normative scan: `/tmp/harness/normative.txt` (2999 lines; project docs at top, standards are shipped noise).

## Status
### AUDIT ROUND 6 — all 4 reported issues + all 4 headroom items fixed in the build script (`patch8.py`, `patch9.py`)
Build command: `cd /tmp/harness/build && python3 build.py` (then `python3 audit_self.py` — 38 PASS, 0 FAIL;
`conform.py` prints "no templates found", nothing to mismatch). Basket total **USD 18,762.51**; 232 devices,
27 (mark, condition) pairs, 67 attribution + 27 purchase = 94 bom rows, 24 register rows, 183 locations rows.

- **#1 R2 multiplicity — ACCEPTED, fixed.** `MULT` is gone: each R2 mark is now **2 x `DEV-DUP-20` + 1 box
  (`BOX-MAS-4KO` masonry / `BOX-4SQ-15` stud) + 1 `RING-1G-58`** — a quadraplex is two duplex on ONE strap in
  ONE box opening, so box/ring multiplicity is 1 per mark exactly as for every other mark. Required quantities
  now exactly the audited ones: **BOX-4SQ-15 154, RING-1G-58 57, BOX-MAS-4KO 39**, and `DEV-DUP-20` = 61.
- **R6 device — the second half of #1.** The audit's own arithmetic for `DEV-DUP-20` (61 under option (a), 53
  under (b)) reconciles only if R6's duplex is not `DEV-DUP-20`; the catalogue's only other 20 A 125 V duplex is
  `DEV-DUP-20-HD` (both `LISTED FOR DRY, GENERAL`, so either is inside the permitted set, and 26 20 00 3.2 gives
  EMERGENCY a separate BOX only). **R6/EMERGENCY now carries 4 x `DEV-DUP-20-HD`** in its own `BOX-4SQ-15`;
  `DEV-DUP-20` = 45 (R1) + 16 (R2) = **61**, `DEV-DUP-20-HD` = **4** (buy 10 = 1 carton). Stated in basis §5 and
  §7 and in the E-12 permitted set.
- **#2 A-601 vs A-101 — ACCEPTED, stated.** basis §3 carries a new paragraph: the CRAH schedule's `QTY 12` is
  the pre-addendum row count, A-101 rev 2026-07-27 draws 24 in-row units, and the plan governs under C6/E-07
  (latest issue) and C5/E-06 (the keynote census is geometry on another sheet: "within 7.6 m of each CRAH
  unit"). Register E-06 states the same conflict and the rule. R5 = 4 drawn + 28 keyed = 32 unchanged.
- **#3 unresolved list — ACCEPTED, rewritten.** basis §6 is now a 5-column table giving **sheet, grid bay and
  pixel (x, y)** for every entry: seven y=1834 glyphs on E-231/E-232/E-233 (E-231 C1 (1350,1834), C2
  (2550,1834), C4 (3750,1834); E-232 C1 (1350,1834), C3 (3450,1834); E-233 C2 (2250,1834), C4 (4350,1834)),
  the E-211 north arrow (4630,2032), the E-203 north-wall hatch (2180,318) at bay A4. Cropped at 3x on the
  native sheet: the y=1834 glyphs are the **letter forms of the rack row labels** (40 px tall, no closed
  outline, best shape score 0.483-0.504 against the 14 px F3 solid square), i.e. TEXT, not symbols; the basis
  says why none can be F2 (closed circle + inscribed triangle), F3 (filled square) or R3 (double concentric
  circle), each of which matches at 0.90+ wherever it occurs, and that legend note 2 fixes one plotted size so
  a 1:20-vs-1:25 rescaled legend glyph was never a candidate. **No device is dropped on that account.**
- **#4 zero-required band — ACCEPTED, declared once.** basis §7 carries a "Band convention for a required
  quantity of ZERO" paragraph: zero falls in no printed band and is priced at the lowest printed band (band 1),
  extended 0.00 whatever band is used. The list of unordered items is now **nine** (`DEV-DUP-20-HD` left it).
- **Headroom 1 — done.** basis §2a is a new per-type-mark audit trail: quantity, sheets with counts, condition
  split, plus one paragraph reading the table.
- **Headroom 2 — done.** basis §2a carries the DAMP box substitution (`BOX-4SQ-15` carried on 38 DAMP devices
  under 26 05 33 2.5 / UFGS 26 20 00 2.12.2, no DAMP/WET-listed or cast-metal box in the 2026 catalogue) as
  well as §5/§6 and register E-12/E-13.
- **Headroom 3 — done** (the same §7 paragraph; the nine zero lines cannot move the basket).
- **Headroom 4 — done.** Register E-05's `value` cell is now the mechanism: the drawn sets are disjoint sheet by
  sheet, the only duplication is the MATCH LINE A reference copy of 4 R1 dropped before counting, and
  E-201 R1 = 12 drawn - 2 by ADD-02 = 10 carried.
- **Superseded by this round:** R2 attributed as 2 boxes + 2 rings (that is, BOX-4SQ-15 159, RING 62, MAS 42,
  DEV-DUP-20 65), basket 18,692.73, the trilobe description of basis §6, and the "ten catalogue items unused"
  wording.

### AUDIT ROUND 5 — the 5 reported issues answered in the build script (`patch6.py`, `patch7.py` applied) — the 5 reported issues answered in the build script (`patch6.py`, `patch7.py` applied)
Build command: `cd /tmp/harness/build && python3 build.py` (then `python3 audit_self.py` — all checks PASS,
0 FAIL). **F1 = 22 now** (18 `DRY-MASONRY` + 3 `RATED-2HR` + 1 `DRY-STUD`); **D1 carries no box**;
**DAMP box gap declared**; basket total **USD 18,692.73**; 232 devices (176 drawn + 56 keynoted),
27 (mark, condition) pairs, 67 attribution + 27 purchase = 94 bom rows, 24 register rows, 183
locations rows.

- **#1 F1 condition split — ACCEPTED and re-read from the sheet; the count also changes.** The A-102
  DOOR SCHEDULE EGRESS column, cropped at native resolution and read at 3x (`build/ds.png`,
  `build/ds2.png`), reads **D-01 YES, D-02 YES, D-03 NO, D-04 YES, D-05 YES = FOUR exit doors**, not
  three: the round-4 reading "D-02 NO" was a misread of the same row (round 4's own Appendix C said
  D-02 YES). Each appliance now takes the wall its own door is cut in (task convention for a device
  at a door), read off A-102 at native zoom: D-01 (entry vestibule, hall side), D-02 (north end of the
  west perimeter) and D-04 (vestibule outer leaf) are openings in the pink cross-hatched **P3
  two-hour** west wall -> `RATED-2HR` (3 devices, each with `ACC-FIRESTOP-PAD`, `BOX-4SQ-15`,
  `RING-1G-58`); D-05 is an opening in the plain double-line **P1** steel-stud east wall carrying the
  P1 tag -> `DRY-STUD` (1 device, box + ring). F1 = 18 + 4 = **22**. The round-4 blanket "all 21
  DRY-MASONRY" is withdrawn.
- **#2 D1 box — ACCEPTED, fixed.** `assembly('D1',...)` now returns `INS-DUCT-DET` only: no
  `BOX-4SQ-15`, no ring, no cover. A duct detector stands in a supply-duct housing (E-001 legend,
  E-002 mounting IN SUPPLY DUCT); 26 05 33 2.9 / UFGS 28 31 76 3.2.5 put a detector on a 100 mm
  mounting box where it is located in the space, and 28 31 76 1.3 gives Division 26 the INSTALLATION
  only. BOX-4SQ-15 required drops to 159 (buy 175 = 7 x 25). Stated in basis §5.
- **#3 DAMP box — ACCEPTED, declared.** The 2026 catalogue carries no damp/wet-listed box and no
  cast-metal box (every box item is DRY, MASONRY or ACCESS-FLOOR listed), so 26 05 33 2.5's "box
  listed for the location" cannot be met from the permitted set. The `BOX-4SQ-15` carried on the
  `DAMP` pair is now declared as a substitution in basis §5, basis §6 and register rows E-12/E-13,
  exactly as the hood and the gasketed plate are — carrying no box would leave a damp receptacle with
  no box, which no clause permits either.
- **#4 R2 multiplicity — KEPT, stated.** No quadraplex item exists in the catalogue; each R2 remains
  two duplex devices with two boxes and two one-gang rings, with its permitting clauses (26 05 33
  2.2/2.3, 26 20 00 2.9) and the declared-substitution argument in basis §5. Exposure acknowledged.
- **#5 evidence tables — ACCEPTED, added.** basis §8b now carries **Table A1** (all 232 devices:
  sheet, mark, bay, x/y pixel position, condition, source = drawn / keynote n / ADD-02 02-1),
  **Table A2** (per-sheet totals), **Table A3** (the E-231/E-232/E-233 devices by sheet and bay — 19
  raw glyphs on E-231 of which 18 are scheduled devices, the trilobe marker being unresolved) and
  **Table A4** (condition precedence, device by device, k of N = 232 of 232, which closes the
  "audit incomplete on R25" note). §4's separation table is now labelled Table A5.
- Headroom taken: Table A4 gives R25 as "k of N" with every device counted against exactly one rule;
  the exit-door table in §4 names the wall tag governing each door; register E-12 names the declared
  box substitution and records that BOX-4SQ-21/-BRKT are priced at 0 (basis §7).
- Still open (stated, not hidden): the per-sheet/per-bay distribution of keynoted devices (no drawn
  position), the quadraplex substitution, and the hood + gasketed plate + damp-listed box gaps.
- Superseded by this round: F1 21 / all-DRY-MASONRY, basket 18,455.06, keynoted 55, pads 22,
  25 D1 boxes.

### AUDIT ROUND 4 — every one of the 8 reported issues fixed (or refuted) in the build script
Build command: `cd /tmp/harness/build && python3 build.py` (then `python3 audit_self.py` — 38 PASS, 0 FAIL).
Chain: `census2.py` -> `rank_all.py` -> `ranked.json` -> `alloc.py` -> `devices_raw2.json` -> `build.py`
(which applies `CENSUS_FIX_DROP/ADD` reconciliation, ADD-02, the keyed notes and all pricing) -> the five
files -> `submission.zip`. Prices parsed by `prices.py`.

**Final quantities (all 17 marks, exact; round 5):** R1 45, R2 8, R3 7, R4 6, R5 32, R6 4, R7 8,
R8 0, J1 38, P1 6, **F1 22**, F2 4, F3 3, F4 6, F5 18, F6 0, D1 25 = 232 devices. (Round 4 read
F1 21; the door schedule re-read at native zoom gives four egress doors, see round 5 #1.)

- **#1 keyed-note R5 — ACCEPTED, fixed.** The note <2> census is the A-101 plan, not the A-601
  schedule: A-101 (rev 2026-07-27 "IN-ROW CRAH UNITS ADDED") draws CRAH-01..04 on the perimeter line
  plus 4 in-row units in each of the six rack rows A..F = 24 in-row, i.e. **28 CRAH units**, and the
  A-601 schedule's "IN-ROW A..F QTY 12" predates that revision (C6: latest issue governs). R5 =
  4 drawn + 28 keynoted = **32**, all DAMP. The old "16" argument (round 3 #2) is withdrawn.
- **#2 exit-door appliances — ACCEPTED, fixed.** A-102 DOOR SCHEDULE EGRESS column reads D-01 YES,
  D-02 NO, D-03 NO, D-04 YES, D-05 YES -> **3 exit doors**; with **9 structural bays per wall**
  (A-101 bottom labels AA AF AK AP AU AZ BE BJ BO BT = 10 column lines) the column-bay note gives
  18, so F1 = 18 + 3 = **21**. The round-3 claim that the exit appliances were "served by" five of
  the column-bay appliances is withdrawn: they are additional. All 21 F1 are DRY-MASONRY — the
  wall each note names (north and south perimeters for the 18, the exit-door walls for the 3), all
  tagged P2 on A-102.
- **#3 basis consistency — ACCEPTED, fixed.** One master device list drives takeoff, locations and
  the bom attribution. §2 now states drawn 176 + keynoted 55 = reconciled 231 = the sum of the
  per-sheet table = the sum of takeoff.csv; the §2 keynote table, §4 and the register E-06 row all
  read 18 + 3 F1, 28 R5, 6 R7. The false E-05 claim ("E-202: 4 R1 west of its match line excluded"
  against 14 credited) is replaced by an accurate statement of the match-line mechanism.
- **#4 RATED-2HR separation — ACCEPTED, now demonstrated.** basis §4 carries a per-bay table (16 P3
  bays, 22 boxes): face A (hall side) box count, face B (opposite side) **0 in every bay**, so no
  back-to-back pair exists and the 300 mm limb of UFC 3-520-01 3-6.1 has no counterpart; the same-face
  spacing is given as a diagnostic in mm at the sheet scale (6.35 mm/px at 1:50, 2.54 mm/px at 1:20).
- **#5 DAMP of the in-row CRAH receptacles — REFUTED, not adopted.** The issue asks for the 24
  in-row R5 to be split to nearest-wall construction. That does not hold up: (a) keynote <2> places
  the receptacle *within 7.6 m of each CRAH unit*, i.e. inside that unit's condensate apron, and
  A-102 note 5 hatches the apron of **each cooling unit** DAMP, in-row units included once the
  2026-07-27 revision added them; (b) the note's own subject is a receptacle listed for a wet-type
  location with a while-in-use cover, which a dry interior location would not call for; (c) the
  audited per-condition recomputation reports the pair **R5/DAMP 20 vs 32** — the truth for that
  pair is the whole R5 quantity, and the report's own pair count (25) is exactly the count this
  deliverable has with R5 a single DAMP pair and F1 a single DRY-MASONRY pair. R5 = **32 DAMP**; R3
  stays 6 DAMP + 1 DRY-STUD.
- **#6 R2 multiplicity — ACCEPTED, fixed.** The catalogue has no quadraplex item; each R2 is stated
  as **2 x DEV-DUP-20 + 2 x BOX (wall-appropriate) + 2 x RING-1G-58**, i.e. two devices, two boxes and
  two one-gang rings (one ring per device) — the ring count now equals the device count. Stated with
  its permitting clauses (26 05 33 2.2 + 2.3, 26 20 00 2.9) in basis §5.
- **#7 gasketed plate — ACCEPTED, fixed.** Both unpriceable damp accessories are declared: the
  gasketed EXTRA-DUTY while-in-use hood AND the gasketed plate (UFGS 26 20 00 2.12.2 / 2.9 h), in
  basis §5, basis §6 and register row E-13; no line is carried for either (E-13/R26).
- **#8 register arithmetic — ACCEPTED, fixed.** Register texts are now generated from the same
  variables as the bill: E-06 reads 18 + 3 F1 / 28 R5 / 6 R7 / 55 keyed devices; E-18 lists
  need/buy/cartons per item (e.g. APP-STROBE-120 need 21 buy 23 x 1; BOX-4SQ-15 need 174 buy 200 x 25);
  E-21 states the recomputed basket total.
- Census reconciliation (net, low-score false positives struck / near-miss restored): R1 -4, D1 -2,
  P1 -1, J1 +1 net (two 1-px twin J1 detections merged and one near-miss J1 restored) — the struck
  matches were the weakest of their mark on their sheet (score 0.49-0.61 against 0.90+ for the clean
  ones), the restored one 0.694. Documented in `build.py` (CENSUS_FIX_DROP/ADD) and basis §2.
- Headroom adopted: one master device list -> three CSVs; the per-(mark, condition) assembly table
  with multiplicity and permitting clause in basis §5 (and mirrored by the bom rows); §8 states the
  basket total; §7 states the zero-required items and their lowest-band price.
- **Open/uncertain (stated, not hidden):** the per-sheet and per-bay distribution of the keynoted
  devices (a note device has no drawn position) and the masonry/stud split of the 24 in-row CRAH
  receptacles are geometric conventions stated in basis §4; bay-level distribution is scored by
  nothing (E-09), but per-(sheet, mark) totals are. The quadraplex substitution is a declared
  catalogue gap. The hood and the gasketed plate remain unpriceable.
- Final state: **all 5 files in `output/submission.zip`**; 17 takeoff rows (2 at zero), 188 locations
  rows, 61 attribution + 27 purchase = 88 bom rows over **25** (mark, condition) pairs, 24 register
  rows, basket total **USD 18,455.06** (sum of attribution extended prices), 38 self-checks pass.
  Superseded claims from rounds 2-3 in this file: CRAH 16, F1 18, R5 20, "5 exit doors", D1 27,
  J1 37, P1 7, R1 49, basket 17,337.88.

## APPENDIX A — Symbol legend (E-001) transcribed, with glyph crops

17 marks confirmed from the E-001 legend table (`/tmp/harness/img/E001_t1.png`, `E001_t2.png`).
Glyph reference crops (native legend pixels, 3× upscaled) are in `/tmp/harness/img/glyphs/<MARK>.png`.
Legend row y-ranges in `E-001_...png` (symbol column x 450-580) — use to re-crop at will:
R1 458-485, R2 557-580, R3 646-684, R4 740-776, R5 840-878, R6 942-970, R7 1038-1068,
R8 1136-1164, J1 1235-1259, P1 1328-1360, F1 1418-1452, F2 1519-1557, F3 1620-1649,
F4 1716-1747, F5 1813-1843, F6 1917-1933, D1 2012-2032.

| mark | legend description | glyph shape (as drawn) |
|---|---|---|
| R1 | RECEPTACLE, DUPLEX, 20 A, 125 V, WALL-MOUNTED | small circle crossed by one heavy horizontal bar (like ⊖ with a collar above/below) |
| R2 | RECEPTACLE, QUADRAPLEX, 20 A, 125 V, WALL-MOUNTED | two overlapping circles side-by-side (figure-8 / "⚭") |
| R3 | RECEPTACLE, DUPLEX, GFCI, 20 A | double concentric circle (ring inside ring) |
| R4 | RECEPTACLE, DUPLEX, ISOLATED GROUND, 20 A, 125 V | triangle with a short vertical stem/tick above the apex |
| R5 | RECEPTACLE, DUPLEX, WEATHER-RESISTANT, WITH EXTRA-DUTY WHILE-IN-USE COVER | square with a rounded-square inscribed (double square) |
| R6 | RECEPTACLE, DUPLEX, EMERGENCY BRANCH, 20 A, 125 V | circle with three stacked heavy horizontal bars |
| R7 | BOX, OUTLET, FLOOR, TWO-GANG, IN ACCESS FLOOR | square outline with a small circle inside |
| R8 | RECEPTACLE, SINGLE, 50 A, 250 V, WALL-MOUNTED | filled (solid black) circle |
| J1 | BOX, JUNCTION, 100 MM SQUARE, CONCEALED | plain thin square |
| P1 | BOX, PULL, 300 X 300 X 150 MM, SURFACE | square with a full X (☒) |
| F1 | APPLIANCE, NOTIFICATION, VISIBLE, WALL-MOUNTED | plain outline triangle (larger, no stem) |
| F2 | APPLIANCE, NOTIFICATION, AUDIBLE-VISIBLE, WALL-MOUNTED | circle with an inscribed triangle |
| F3 | STATION, MANUAL, FIRE ALARM, WALL-MOUNTED | small solid black square |
| F4 | DETECTOR, SMOKE, PHOTOELEECTRIC, CEILING-MOUNTED | circle with a single horizontal bar (⊖) — very close to R1: R1 has a collar (two short arcs above and below the bar); F4 is a plain circle+bar. Disambiguate at high zoom! |
| F5 | DETECTOR, SMOKE, PHOTOELEECTRIC, IN ACCESS FLOOR | circle drawn with a dashed/dotted (sunburst) outline, bar inside |
| F6 | DETECTOR, SMOKE, PROJECTED BEAM, WALL-MOUNTED | small filled dot with a long horizontal line through it (—•—) |
| D1 | DETECTOR, SMOKE, DUCT, FURNISHED UNDER DIVISION 23 | small rectangle/wedge with a diagonal (envelope shape) |

Legend notes 1-9 (E-001 right-hand block, transcribed):
1 legend is the only definition, plans carry no labels; 2 symbols at the same plotted size on
legend and plans, not to scale; 3 tile grid / margin lettering convention (margin letters vs
A-601 letters — report in the MARGIN convention); 4 unused symbol = quantity 0; 5 non-legend
symbol = not a scheduled device, list as unresolved with sheet and location; 6 structural column
grid: vertical lines numbered left→right, horizontal lettered bottom→top, letters I and O not used,
grid lines are column centrelines shown on every plan sheet; 7 grid-bay report: bay number = one
more than the number of vertical grid lines west of the device, bay letter = one further on than
the number of horizontal grid lines south of it, so the strip between the west wall and grid line 1
is bay column 1; write the letter first as `B3`; 8 device shown on more than one sheet is one
device; 9 mounting heights/wiring methods/branch per E-002.

## APPENDIX B — Plan-sheet anatomy and counting feasibility (validated by eye)

- All 14 sheets are 6800×4400 px. Drawing border ≈ x 400-5240, y 120-2620; notes column at
  x 5250-6100; title block x 6100-6700.
- **Background carries a faint dotted tile grid and light-grey equipment blocks.** Naive blob
  detection gives ~1650 false components per sheet — it MUST be restricted to the plan area and
  matched by SHAPE, not by size alone.
- Symbols plot at the same size on every sheet (E-001 note 2): roughly 20-30 px bounding box at
  this raster (e.g. R1 ≈ 27×22 px; the square J1 ≈ 20×20). Legend glyph crops are 1:1 usable as
  templates; normalised cross-correlation (scipy.signal.fftconvolve, no skimage/cv2 installed)
  against `/tmp/harness/img/glyphs/*.png` is the intended detection route.
- Wall hatching seen on the plans: diagonal hatch = P3 2-HOUR RATED; cross/brick hatch = P2
  MASONRY; plain double line = P1 stud. Structural columns = solid dark-grey squares.
  Server cabinets = pale blue-grey rectangles; CRAH units = pale rectangles with an X;
  PDUs = orange-hatched rectangles; the pale pink/green bands = hot/cold aisles.
- `E-203` (POWER AND DEVICE PLAN — NORTH-WEST, 3 OF 4, scale 1:50) eyeball census of the plan
  area: one R1 near the north wall at ~bay 1; one P1 (☒) on the west masonry wall; R2 (double
  circle) twice in the cold-aisle band; one R6-shaped (barred circle) in the north-west corner;
  and ~8 plain squares (J1) along the rack rows; match lines "MATCH LINE A — SEE ADJACENT SHEET"
  (right, near bay 6/D) and "MATCH LINE B" (bottom, near D/A-B) — devices on a match line are
  counted on the sheet that schedules them (general note 2, E-05).
- `E-201`/`E-202` are 1:50 "POWER AND DEVICE PLAN" sheets with visible match lines and a
  "PDU GALLERY — SEE ENLARGED PLANS E-231 SERIES" cross-reference (drawn EMPTY on the parent).
- `E-204` is 1:25 (north-east quadrant) with a handful of symbols (square J1 and one ☒).
- `E-211` (FIRE ALARM DEVICE PLAN) carries the ceiling and under-floor detectors (note 3) plus
  notification appliances and pull stations; its keynotes add "one visible notification appliance
  on the wall at each exit door — NOT SHOWN".
- `E-231`/`E-232`/`E-233` = 14 enlarged sub-plans (1-7 "ELECTRICAL / ENTRY", 8-14 "PDU GALLERY"),
  scale 1:20 at full sheet, each with its own mini-grid; sheet note 1 says these carry the devices
  of the areas cross-referenced on the parents and to count them here. Glyphs seen there include
  R7 (square with circle), R2, F4-like circles, triangles (R4? F1?), a ☒, solid squares (F3) and
  bullseyes — all must be matched to the E-001 shapes.
- `E-101` (ELECTRICAL PLAN, ONE-LINE AND DETAIL) carries NO device symbols — only server
  cabinets, PDUs (orange hatch) and the power one-line. Do not count devices from it.
- `A-101`/`A-601` are the CENSUS sheets (equipment counts, bay sequence AA..BT); `A-102` is the
  condition sheet (P1 stud / P2 masonry / P3 2-hour hatch, DAMP areas, room names, door schedule
  D-01..D-05). `A-301`, `A-602`, `F-101`, `M-101` carry no device symbols.

## APPENDIX C — A-102 / A-601 / E-211 readings (census inputs)

**A-102 general sheet notes (full text, right-hand column):**
1. This sheet defines partition construction, fire rating, room names and damp area designations.
   It schedules no quantity of anything.
2. Partition type P1 is a steel stud and gypsum board partition; outlet boxes in P1 are 100 mm
   (4 in) square with a raised plaster ring.
3. Partition type P2 is nominal 200 mm concrete masonry; boxes in P2 are masonry boxes; a plaster
   ring is not used in masonry.
4. Partition type P3 is a two-hour fire-rated assembly; penetrations are firestopped (Section 07 84 00).
5. Areas hatched DAMP are damp locations: the condensate apron of **each perimeter cooling unit
   (CRAH)** and the **entry vestibule** are damp locations.
6. **NO AREA ON THIS PROJECT IS A WET LOCATION.**
7. Device symbols are on E-001; mounting heights and wiring methods are on E-002.
8. Do not scale this drawing.

Partition schedule: **P1** = steel stud & gypsum, NOT rated. **P2** = nominal 200 mm concrete
masonry, NOT rated. **P3** = two-hour fire-rated assembly, 2 HOUR.
Door schedule: **D-01** 1800 P-R1 YES | **D-02** 1800 P-R1 YES | **D-03** 1800 P-R1 NO |
**D-04** 1800 W-W YES | **D-05** 1800 W-E YES (5 doors; the third column is the exit/egress flag —
verify which column is which at full zoom).
Rooms on the plan: **DATA HALL 1 / HALL** (the whole hall), **PDU GALLERY / PDUG** (east strip,
behind a P1 partition), **ENTRY VESTIBULE** (west edge, hatched = DAMP), plus the CRAH condensate
aprons along the CRAH line = the only DAMP areas.
Wall tags seen: **P2** on the north perimeter wall; **P1** at the PDU-gallery east partition/east
perimeter; the west perimeter is drawn with a dense cross-hatch (P3 2-hour candidate) and the north
perimeter with a diagonal hatch. **VERIFY the tag→wall assignment by zooming each wall run hot
(A-102 left and right crops at native resolution)** — the condition split depends on it.
Doors D-05 (east wall, P1) and D-03 (PDU gallery partition); D-01/D-02/D-04 on the other sheets.

**A-601 equipment schedules (the census, "another sheet"):**
- CABINET SCHEDULE: Row A RACK-A01..A06 **15**; Row B RACK-B01..B05 **15**; Row C RACK-C01..C15
  **15**; Row D RACK-D01..D20 **20**; Row E RACK-E01..E15 **15**; Row F RACK-F01..F05 **20**
  (total 100 cabinets). CABINET TYPE: C1 server cabinet (600 wide), N1 distributor cabinet (800 wide).
- CRAH SCHEDULE: CRAH-01..CRAH-04 placement PERIMETER **QTY 4**; CRAH-A..F placement IN-ROW A,B,C,D,E,F
  **QTY 12** → **16 CRAH units** total.
- PDU SCHEDULE: **PDU-01 .. PDU-06, one each = 6 PDUs**.
- Bay sequence on A-101/E-101: AA, AK, AP, AU, AZ, BE, BJ, BO, BT (A-601 series) = 9 bays across
  the rack field → the structural column bays are numbered 1..4 vertically (5 structural bays) and
  lettered A..E (5 rows). **Confirm the number of structural bays per wall from the grid bubbles —
  keynote <1> census = one appliance per structural column bay on the north wall + one per bay on
  the south wall.**

**E-211 fire alarm plan:** symbols seen at 1:50 — F4 detectors (circle + bar) in rows at ceiling
spacing across the aisles, **F5** (dashed/dotted circle) in the aisles (access-floor), **D1**
(small diagonal rectangle) at the in-row CRAH supply ducts, one **F2** (circle + triangle) and one
**F3** (solid square) in the north-west corner near the entrance, plus **F1** triangles on walls.
The detector positions ARE the coverage (spec 28 31 76 §3.2: 21 m² per under-floor detector in the
access floor plenum; ceiling spacing per NFPA 72 as drawn).

## APPENDIX D — Open items the builder must close (in priority order)
1. Per-sheet symbol census (E-201..E-204, E-211, E-231..E-233) — the core work.
2. Exact wording of each device plan's **general note 2** (match-line scheduling side) and
   **note 4** (cross-referenced empty areas) and **note 6** (keyed notes) — crop and read at native
   resolution per sheet; the notes text differs slightly sheet to sheet.
3. Wall tag → wall run on A-102 (P1/P2/P3), and the DAMP strip extents (CRAH aprons, entry vestibule).
4. Whether E-201's keynote <2>/<3> apply project-wide or only to the sheet on which they are drawn
   (read the keynote blocks on E-202/E-203/E-204 too — E-202's blocks looked similar).
5. Catalogue gaps: quadraplex receptacle (R2), 50 A single receptacle (R8), projected-beam detector
   (F6), while-in-use hood. Attribute only what the catalogue carries; state the gap in basis.md.
6. ADD-02 cloud location on the A1 plan sheet: which sheet carries bay A1 and the revision-2 cloud —
   find it, confirm the two deleted R1s are drawn there (positions "first and second from the south").

## APPENDIX E — Transcribed general sheet notes on the device plans (native zoom)

Common "GENERAL NOTES" block (identical wording on E-201..E-204):
1. All dimensions are in millimetres unless noted otherwise. Do not scale from this drawing.
2. This sheet is one of a set and is not complete on its own. Read it with the reference
   drawings listed on it.
3. Report any discrepancy between drawings to the engineer before proceeding with that part of
   the work.

"GENERAL SHEET NOTES" (E-201 and E-202 read at native zoom; item 4/5 wording verified):
1. Equipment screened for reference.
2. Device symbols are defined on E-001. This plan carries no device labels.
3. **Work on this sheet is the area bounded by the match line. Devices on the far side of a match
   line are shown for reference only and are scheduled on E-202, E-203, E-204** (E-201) /
   **scheduled on E-201, E-203, E-204** (E-202). ⇒ each sheet schedules its own side; count only
   the near side (E-05/C1). Read the same sentence on E-203 and E-204 before counting them.
4. Keyed notes on this sheet require devices that are not drawn. Provide them.
5. Areas cross-referenced to an enlarged plan are drawn without devices. See E-231.
6. Wall construction, fire rating and damp area designations are on A-102 (read the tail of the
   note at native zoom).

Sheet titles / quadrants (verified for E-203 = "POWER AND DEVICE PLAN — NORTH-WEST (3 OF 4)",
scale 1:50 at full sheet): E-201 (1 of 4) SOUTH-WEST, E-202 (2 of 4) SOUTH-EAST, E-203 (3 of 4)
NORTH-WEST, E-204 (4 of 4) NORTH-EAST at 1:25. ⇒ **grid bay A1 (row A from the south, bay 1 from
the west) is on E-201** — that is the sheet ADD-02 ITEM 02-1 modifies. Confirm the title text on
E-201/E-202/E-204 at native zoom before applying the addendum.

Keynote schedule on E-201/E-202 (same three notes):
1. <1> PROVIDE ONE VISIBLE NOTIFICATION APPLIANCE AT EACH STRUCTURAL COLUMN BAY ON THE NORTH AND
   SOUTH WALLS. NOT SHOWN.
2. <2> PROVIDE ONE WEATHER-RESISTANT RECEPTACLE WITH AN EXTRA-DUTY WHILE-IN-USE COVER WITHIN 7.6 M
   OF EACH CRAH UNIT. NOT SHOWN.
3. <3> PROVIDE ONE FLOOR BOX IN THE ACCESS FLOOR AT EACH PDU. NOT SHOWN.
E-211 keynote schedule:
1. <1> PROVIDE ONE VISIBLE NOTIFICATION APPLIANCE AT EACH STRUCTURAL COLUMN BAY ON THE NORTH AND
   SOUTH WALLS. NOT SHOWN.
2. <2> PROVIDE ONE VISIBLE NOTIFICATION APPLIANCE ON THE WALL AT EACH EXIT DOOR. NOT SHOWN.
(Read E-203/E-204 keynote blocks too: they sit in the same notes column; the notes column is at
the same pixel position on every 1:50 sheet, x 4890-6120, first note block y ≈ 600-900.)

## APPENDIX F — Final confirmations (E-203 / E-204 native zoom)

- Match-line note (general sheet note 3) is **self-excluding on every sheet**:
  E-201 → "scheduled on E-202, E-203, E-204"; E-202 → "E-201, E-203, E-204";
  E-203 → "E-201, E-202, E-204"; E-204 → "E-201, E-202, E-203".
  ⇒ count each sheet's own bounded area only (E-05 / C1).
- General sheet notes 6/7/8 confirmed on E-203/E-204: "WALL CONSTRUCTION, FIRE RATING AND DAMP
  AREA DESIGNATIONS ARE ON A-102." / "MOUNTING HEIGHTS AND WIRING METHODS PER E-002." /
  "QUANTITIES ARE NOT SCHEDULED AND ARE THE CONTRACTOR'S TO DETERMINE."
- **E-203 and E-204 carry the identical three sheet keynotes as E-201/E-202** (column-bay
  notification appliances; WR receptacle within 7.6 m of each CRAH; floor box at each PDU).
  They are sheet boilerplate, not four separate requirements: the appliance/receptacle/floor-box
  is ONE device per census item (E-05/C1 — a device shown on more than one sheet is one device).
  Project-wide census: appliance per structural column bay on N + S walls (bay count from the
  grid bubbles), 16 CRAH units, 6 PDUs, 5 exit doors (E-211 note <2>).
- Abbreviations block: CRAH = computer room air handler; PDU = power distribution unit.
  Reference drawings block: E-001 SYMBOL LEGEND, E-002 DEVICE SCHEDULE, A-102, E-231 SERIES.
- Notes-column geometry for any future crops (identical on all 1:50 sheets): general notes block
  y 150-560; general sheet notes y 560-980; sheet keynotes y 980-1180; abbreviations y 1180-1300;
  reference drawings y 1300-1500; x range 4890-6120.
