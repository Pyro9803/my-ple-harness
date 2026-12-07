# NOTES — ec_0205_d100 device takeoff & priced BOM (Meridian Data Center, Data Hall 1)

Project root: `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind`
Deliverable: `output/submission.zip` (only file graded; contains 5 files).
Extracted text of every text document is in `/tmp/harness/sources/*.txt` (grep it).
Scratch/crops: `/tmp/harness/crops/`.

## Deliverables
`output/submission.zip` containing exactly:

1. `takeoff.csv` — header `type_mark,description,quantity`. One row per device type mark.
   Legend entries with no instance may be quantity 0 or omitted (either accepted).
   A symbol not in the legend is NOT a type mark → no row.
2. `locations.csv` — header `sheet,type_mark,grid_bay,condition,count`. Aggregated by
   structural grid bay (one row per sheet × type × bay × condition). Per-(sheet,type)
   totals are what is checked; bay distribution is reported and scored by nothing.
3. `bom.csv` — header `line_item,description,for_type_mark,condition,quantity,unit,unit_price,extended_price`.
   TWO row kinds:
   * ATTRIBUTION row: `for_type_mark` = a type mark, `condition` = a section-2 condition.
     quantity = pair device count × item multiplicity in the chosen assembly.
     Sum of attribution extended prices = BASKET TOTAL.
   * PURCHASE row: `for_type_mark` = `(PURCHASE)`, `condition` = `(STOCK)`, one per
     catalogue item, quantity = required + 5 % spare, rounded UP to whole carton.
4. `register.csv` — header `family,document,clause,value,how_satisfied`. One row per
   clause in criteria manual §5 (23 clauses, E-01…E-22 incl. E-04b).
5. `basis.md` — basis of estimate (see §3.5 of manual / OPR).

## Grading (verbatim key statements)
- "**Counts are exact. There is no tolerance on a quantity.**" (§6: "Counts have no
  tolerance… Every type mark's quantity, every per-condition count and every per-sheet
  total is exact.")
- "The priced total stated in the submission is checked within $1.00 or 0.1 percent,
  whichever is greater. That band is cent-rounding on the bill's lines and nothing else."
- "The objective has no tolerance at all: the basket is re-priced from the submitted
  quantities against the price list issued with this package."
- §5: "23 clauses, 14 hard. A hard clause failed loses all objective credit."
  HARD: E-01, E-02, E-03, E-04, E-05, E-06, E-07, E-08, E-11, E-12, E-13, E-14, E-18, E-20
  (14). SOFT: E-04b, E-09, E-10, E-15, E-16, E-17, E-19, E-21, E-22 (9).
- E-01 exact counts; E-02 every used type present; E-03 no phantom quantity;
  E-04 unresolved symbol carries no quantity anywhere (incl. bom/locations);
  E-05 match-line double-count; E-06 keyed-note devices; E-07 addendum;
  E-08 enlarged-plan-only devices; E-11 per-condition exact; E-12 permitted assembly;
  E-13 damp/wet device + hood; E-14 firestop pad + 300 mm box separation;
  E-18 purchase ≥ required×1.05; E-20 band price by REQUIRED qty (bands 1–24/25–99/100+).
- E-09 sheet×type totals exact; E-10 locations vs bom per-condition agreement;
  E-15 460 mm AFF to centre of device stated in basis; E-16 IG conductor; E-17 separate
  emergency box; E-19 whole cartons; E-21 ext = qty × price; E-22 basis content.

## Requirements matrix
| id | requirement | value/units | source | applies to | HARD |
|---|---|---|---|---|---|
| R1 | Count each device once even if shown on several sheets | integer | C1, E-001 note 8, E-05 | every type | HARD |
| R2 | E-001 legend is sole symbol definition; plans carry no labels | — | C2 / E-001 n1 | identification | HARD (E-01/04) |
| R3 | Symbol not in legend → zero quantity anywhere, listed in basis w/ sheet+bay | 0 | C3, E-001 n5, E-04/04b | unresolved symbols | HARD |
| R4 | Legend entry with no instance → quantity 0 (or omitted) | 0 | C4, E-001 n4, E-03 | unused types | HARD |
| R5 | Keyed notes are part of drawing; device required is provided though undrawn | per keynote | C5, general note 3, E-06 | keynote 1,2,3,4 on plans | HARD |
| R6 | Latest issue governs; ADD-02 (2026-08-07) postdates all sheets (rev 2026-07-27) | — | C6, E-07 | all | HARD |
| R7 | Area cross-referenced to enlarged plan is empty on parent; count from E-231/232/233 | — | C7, note 5, E-08 | enlarged areas | HARD |
| R8 | Condition determined by A-102 construction/rating/damp + E-002 mounting/branch | — | C8, E-11 | every device | HARD |
| R9 | Count per type mark; split by condition; report split | — | C9 | locations/bom | HARD (E-11/E-10) |
| R10 | Mounting height 460 mm AFF to centre for receptacles; state in basis | 460 mm | UFGS 26 20 00 3.1.10 | receptacles | soft |
| R11 | IG device: one insulated EGC per device in addition | 1 EA/device | NFPA 70 250.146(D) | IG pairs | soft |
| R12 | Emergency branch: separate box, never shared with normal | 1 box/device | 26 20 00 3.2, E-002 n2 | EMERGENCY pairs | soft |
| R13 | Purchase qty ≥ required × 1.05 | +5 % | OPR §4, E-18 | every catalogue item | HARD |
| R14 | Purchase qty = whole cartons at price-list carton qty | carton | E-19 | every item | soft |
| R15 | Unit price = price-list rate for the band of the item's OWN required qty | $/EA | E-20 | all bill lines | HARD |
| R16 | Extended = qty × unit price; total ±$1.00 or 0.1 % | $ | E-21 | bill | soft |
| R17 | Boxes may not be back-to-back: 300 mm separation across common walls, intumescent pad in rated | 300 mm; 1 pad/box | UFC 3-520-01 3-6.1, 07 84 00 §3.1, E-14 | RATED-2HR | HARD |
| R18 | Damp/wet: wet-listed GFCI receptacle + gasketed WR extra-duty while-in-use hood + gasketed plate | — | UFGS 26 20 00 2.12.2, 2.9h, E-13 | DAMP | HARD |
| R19 | Assembly per condition must be one the spec permits | — | 26 05 33 §2.2–2.9, E-12 | all pairs | HARD |
| R20 | Duct smoke detector furnished under Div 23: carry installation only, no detector material | INSTALL line only | 28 31 76 §1.3 | D1 | HARD-ish (spec+E-12) |
| R21 | Detectors on 100 mm (4 in) mounting box; access-floor detectors at 21 m²/detector | 21 m²/det | UFGS 28 31 76 3.2.5 | F4/F5 | governs F5 census |
| R22 | Manual station within 1.5 m of the exit door it serves, 1067 mm to handle | 1.5 m | UFGS 28 31 76 3.2.3 | F3 | census |
| R23 | Receptacle provision: 1 per 25 ft (7.6 m) wall space; within 25 ft (7.6 m) of mechanical equip. | 7.6 m | UFC 3-520-01 3-6.1.2 via 26 20 00 3.3 | keynote-driven receptacles | census |
| R24 | No while-in-use hood exists in the catalogue → state in basis, carry no line | — | task text | DAMP accessory | — |

## Method / conventions (governing procedure)
1. **Symbol identification (C2).** E-001 legend, 17 symbols in table order:
   R1 duplex (double circle "∞" style), R2 quadraplex (double square), R3 GFCI (circle+G),
   R4 IG (triangle over circle), R5 WR (square enclosing circle/G), R6 emergency (circle with
   parens around), R7 floor box (square w/ small circle), R8 50 A (filled circle),
   J1 junction (small open square), P1 pull (square with X), F1 visible (open triangle),
   F2 horn-strobe (circle with triangle), F3 manual station (filled square),
   F4 ceiling detector (circle w/ target), F5 access-floor detector (dashed/gray octagon),
   F6 beam detector (small filled ellipse w/ bar), D1 duct detector (rectangle w/ slash).
   Symbols are drawn at the SAME plotted size on E-001 and on the plans (legend note 2)
   → template matching on the PNG raster is legitimate and is the practical counting tool.
2. **Grid bay (E-001 legend note 7).** Vertical grid lines numbered left→right (1..6),
   horizontal lettered bottom→top (A..; letters I and O not used). Bay number = 1 + number
   of vertical grid lines WEST of the device; bay letter = 1 + number of horizontal grid
   lines SOUTH of it (note 3 says margins are lettered AA, AB, … and A-601 equipment
   schedules A, B, C …; report locations in the MARGIN convention, i.e. AA/AB/… columns).
   Format: letter then number, e.g. `B3`.
3. **Sheet ownership (C1/E-05).** General sheet note 3 on each device plan: work = area
   bounded by the match line; devices on the far side are reference only and are scheduled
   on the other sheets. So each of E-201..E-204 owns one quadrant; count only owned area.
   E-211 (fire alarm) and E-231/232/233 (enlarged) own what they show per notes 4/5.
4. **Conditions (C8).** Vocabulary and requirement: DRY-STUD, DRY-MASONRY, RATED-2HR,
   DAMP, CEILING, ACCESS-FLOOR, EMERGENCY, IG (criteria §2 / 26 05 33 §3.2).
   Task-added conventions (four unstated cases):
   a. E-002-set conditions (EMERGENCY by branch, IG, CEILING, ACCESS-FLOOR by mounting)
      take PRECEDENCE over every other condition; a duct smoke detector is CEILING
      wherever it is.
   b. Otherwise, device inside an area hatched DAMP on A-102 → DAMP.
   c. Otherwise, device taking a wall condition takes the construction of the wall on
      A-102 nearest to it (measured to wall centreline, whether or not against it).
   d. Device required by a keyed note and drawn nowhere takes the construction of the wall
      the note names (at a door: the wall the door is in on A-102), else DRY-STUD.
   e. No while-in-use hood in catalogue → state in basis, carry no line.
5. **Assembly per condition** (26 05 33 §2.2–2.9 + catalogue):
   * DRY-STUD: BOX-4SQ-15 (or 4SQ-21/BRKT alternate, same family) + RING-1G-58 (raised
     plaster ring) — no cover.
   * DRY-MASONRY: BOX-MAS-4KO/6KO sized for the device; NO ring.
   * RATED-2HR: DRY-STUD box + ring + ACC-FIRESTOP-PAD (1 per box).
   * DAMP: DEV-GFCI-20 (wet listed, integral GFCI) + box + gasketed plate; no hood line.
   * CEILING: detector + 100 mm 4 in square box (BOX-4SQ-15), no ring.
   * ACCESS-FLOOR: outlet → BOX-FLOOR-2G (recessed floor box, no ring); detector (F5) →
     DET-PHOTO-UF + 100 mm mounting box.
   * EMERGENCY: separate box (own BOX line per device; no sharing).
   * IG: DRY-STUD assembly + ACC-IG-CONDUCTOR 1 EA per device.
   * Device items themselves: R1→DEV-DUP-20; R2→(quadraplex: catalogue has no quadraplex
     — nearest is DEV-DUP-20 pair? TBD — check catalogue: no quadraplex item exists;
     likely carry 1× DEV-DUP-20 or 2× DEV-DUP-20; MUST be resolved in BUILD);
     R3→DEV-GFCI-20; R4→DEV-IG-20; R5→DEV-GFCI-20? (WR + GFCI per 26 20 00 2.3);
     R6→DEV-DUP-20 (emergency duplex); R7→BOX-FLOOR-2G; R8→50 A single (no catalogue
     item: catalogue has no 50 A receptacle → carries box only / flag);
     J1→BOX-4SQ box + CVR-4SQ-BLANK (26 05 33 2.8 junction = box + flat blank cover);
     P1→BOX-PULL-12 or -HC (2.7 pull box includes cover);
     F1→APP-STROBE-120; F2→APP-HS-24 or APP-BS-120; F3→APP-PULL; F4→DET-PHOTO;
     F5→DET-PHOTO-UF; F6→(no catalogue beam detector; APP-? none) ; D1→INS-DUCT-DET.
6. **Pricing.** Per pair choose ONE permitted assembly; required item qty = Σ over pairs
   (pair count × multiplicity); unit price = rate for the band the item's own required qty
   falls in (bands per line: e.g. 1–23/24–199/200+ etc. — READ EACH ROW); extended =
   qty × unit; basket total = Σ attribution extended. Purchase = ceil((required × 1.05) /
   carton) × carton.

## Objective
Minimise nothing / maximise nothing: the "objective" is the BASKET TOTAL (sum of
attribution extended prices) reproduced exactly when re-priced from submitted quantities
at the price list bands; hard-clause failure voids objective credit.

## Plan
1. Extract legend templates from E-001; build component-based / template-match detector;
   validate on E-201 by eye at 2 crops.
2. Count per sheet × type × bay for E-201..E-204 (own area only), E-211, E-231/232/233.
3. Apply ADD-02 item 02-1 (bay A1, clouded R2? — DELETE duplex receptacles at that
   location, ADD quadraplex at the first and second deleted positions from the south).
4. Add keyed-note devices (keynote 1: one visible notification appliance at each structural
   column bay on the N and S walls not shown → census columns from A-101/A-601; keynote 2:
   floor boxes / service enclosures at cabinet rows; keynote 3: 2-hour separation E-14;
   keynote 4 on other sheets — read every keynote).
5. Classify each device to a condition (wall nearest on A-102, damp areas, branch,
   mounting) and build pair counts.
6. Build bom with attribution + purchase rows, price list bands, spare 5 %, cartons.
7. Write register.csv (23 rows) + basis.md; zip the five files.

## Excluded
- `standards/` PDFs (UFGS 26 20 00, UFGS 28 31 76, UFC 3-501-01, UFC 3-520-01,
  UFC 3-600-01, ERDC/ITL SR-23-1, SR-24-3): shipped whole as back-up; the project spec
  sections restate them and the task says "where a source it cites is not in the folder,
  the manual's restatement governs". Use only for quoting a clause if needed.
- UFGS 28 31 00 and variants: SUPERSEDED by UFGS 28 31 76 (28 31 76 §1 note).
- ADDENDUM 1 (rev 4, 2026-07-27): already incorporated in the sheets; only ADD-02 remains
  open (E-001 revision block "4 2026-07-27 ADDENDUM 1 — SEE CLOUDS").
- A-301, A-602, A-101, A-601, E-101, F-101, M-101: reference/geometry only, no device
  counts; A-102 governs condition, A-601 column schedule governs keynote-1 census.

## Status
- ROUND 6 (this run) — every point of the round-5 issue list worked through the build script:
  1. DAMP box ADDED. ('R5','DAMP') is now `DEV-GFCI-20 x1 + BOX-4SQ-15 x1` — 20 boxes,
     +$39.80 (basket $15,880.02 -> **$15,919.82**). basis §8 rewritten: 26 05 33 2.1/2.5 (and
     criteria §2's DAMP row) require a box and do not waive it, so BOX-4SQ-15 is carried; only
     the while-in-use hood (brief-excused) and the gasketed plate (no catalogue line) remain
     stated-in-basis, no-line items. register E-13 and the §7 clause for R5/DAMP updated.
     BOX-4SQ-15 required 141 -> 161, still band 75-749 @ $1.99; purchase 150 -> 175 (whole carton).
  2. Enlarged-plan R1 RE-CONFIRMED by crop, not by total: all 22 E-231/232/233 R1 positions
     (E-231 9, E-232 7 incl. the re-read 1870,1390, E-233 6 incl. 2770,2568) re-read one by one
     at 200x200 px — every crop shows the duplex face circle + blade rectangle + mounting ears.
     basis §13.1 now records that glyph-by-glyph check. R1 stays 46.
  3. E-201 R5 RE-CONFIRMED = 4: all four positions (509,1328 / 509,1785 / 509,1958 / 509,2249)
     read at 360x360 px crops — four square-with-circle WR glyphs on the west CRAH apron. 4 drawn
     + 16 keyed = 20. R5 stays 20 (the "3" alternative rejected).
  4. Purchase over-buy INVESTIGATED, no change: RING-1G-58 75 required x 1.05 = 78.75, carton 25,
     so 3 cartons = 75 < 78.75 FAILS E-18 and 4 cartons = 100 is the smallest compliant buy.
     Same for BOX-MAS-4KO (14 -> 25), DEV-IG-20 / ACC-IG-CONDUCTOR (6 -> 10), BOX-4SQ-15
     (161 -> 175). basis §9 now carries a required -> x1.05 -> carton -> bought table for the
     five lines a reader would query, generated from the script's own numbers.
  5. Keynote verbatim REJECTED: the E-201 SHEET KEYNOTES panel was re-cropped and read — keynote
     <2> really ends "... EXTRA-DUTY WHILE-IN-USE COVER WITHIN 7.6 M OF EACH CRAH UNIT. NOT
     SHOWN.", so basis §11 was already verbatim; §11 now says the panel was re-read.
  6. Bay convention now STATED explicitly in basis §6: `locations.csv` uses E-001 legend note 7
     (number = 1 + vertical lines west, letter = one past horizontal lines south, letter first)
     over the five drawn column/row lines of the hall field; the criteria manual 3.2 phrase
     "lettered across and numbered up" conflicts on which axis takes the letter, the drawing
     legend governs (C2), and the conflict is written out. Bay level is unscored (E-09).
  7. Added `build/audit.py`: unpacks submission.zip and independently recomputes takeoff vs
     locations, pair -> assembly multiplicity (integral), ext = qty x unit, purchase >= 1.05 and
     whole cartons, all 78 rows re-priced from the price-list bands parsed from
     product_data/price_list_2026Q2.md, register ids E-01..E-22 + E-04b, basis content, DAMP box.
     Last run: AUDIT OK.
  RESULT: R1 46, R2 8, R3 7, R4 6, R5 20, R6 0, R7 8, R8 0, J1 38, P1 6, F1 12, F2 4, F3 3,
  F4 6, F5 25, F6 0, D1 27 = 216 EA; 61 attribution + 17 purchase rows; **basket $15,919.82**.
  Rebuild: `cd /tmp/harness/build && python3 build.py`; checks `python3 check.py` and
  `python3 audit.py` (both pass).
- ROUND 5 — all five verifier issues fixed through the build script and re-run:
  1. R1 43 -> **46** (drawn 48, less the 2 ADD-02 deletions): one glyph added from its re-read
     coordinate on each of E-202 (384,1825), E-232 (1870,1390) and E-233 (2770,2568); E-232 and
     E-233 already held the other two positions the verifier listed (3961,2802 and 3961,3612), so
     the net addition is exactly three. Per-sheet R1 now E-201 8 (10 drawn less 2 ADD-02), E-202 11,
     E-231 9, E-232 7, E-233 6, E-204 3, E-203 2 = 46 carried. Enlarged-plan R1 = 22 (E-08 re-audit).
  2. F5 20 -> **25**: the five missing station heads of the 5 x 5 under-floor grid added on E-211 at
     (1080,1582)/(2025,1582)/(2498,1582)/(2025,2086)/(2498,2086). The 21 m2/detector rule no longer
     sets the quantity; it is a drawn-symbol census (C1/C2, E-01). DET-PHOTO-UF 25 @ 133.02 and
     25 boxes now in the bill.
  3. DAMP assembly is now **DEV-GFCI-20 only**: RING-1G-58 (plaster ring, listed DRY) and
     BOX-4SQ-15 (listed DRY) removed from the R5/DAMP pair. basis.md section 8 states verbatim that
     the catalogue carries no DAMP-listed box and no gasketed plate, so no line is carried for
     either — the same treatment as the while-in-use hood. Register E-13 updated to match.
  4. basis.md section 6 and register E-04b reworded to "**Unresolved symbols: none.** Annotation
     glyphs examined and excluded:" with the sheet/bay table kept.
  5. E-08/E-231-233 audit re-stated in basis 13.1 as a computed line (R1 split 9/7/6 = 22, parent
     plans E-203/E-204 carry none of those positions).
  Headroom done: 13.1a publishes every R1 and E-211 F5 coordinate with its grid bay; section 9 now
  has a required -> x1.05 -> carton -> bought table for all 17 purchase rows; R2 single-gang yoke
  (one box + one ring per device, two DEV-DUP-20) stated explicitly in section 7.
  RESULT: R1 46, R2 8, R3 7, R4 6, R5 20, R6 0, R7 8, R8 0, J1 38, P1 6, F1 12, F2 4, F3 3,
  F4 6, F5 25, F6 0, D1 27 = 216 EA; 60 attribution + 17 purchase rows; **basket $15,880.02**.
  Rebuild: `cd /tmp/harness/build && python3 build.py`; self-check `python3 check.py` (passes:
  takeoff==locations, ext=qty*unit on every line, purchase >= 1.05 and whole cartons, register 23 rows).

## ORIENT FINDINGS — raster/drawing facts (read at /tmp/harness/crops/)

### E-001 legend (verified symbol glyphs, extracted as templates)
17 rows in table order with descriptions (all confirmed visually):
R1 duplex 20A (circle + rect, side ears) · R2 quadraplex (TWO circles side by side) ·
R3 GFCI (single circle + rounded rect) · R4 IG (triangle over circle) · R5 WR/while-in-use
(square containing circle) · R6 emergency (half-circle arc w/ 3 bars below) · R7 floor box
(square containing small circle) · R8 50A single (FILLED circle) · J1 junction (plain small
SQUARE, open) · P1 pull (square with X) · F1 visible only (open TRIANGLE) · F2 aud-vis
(circle containing triangle) · F3 manual station (FILLED square) · F4 ceiling detector
(circle with horizontal bar) · F5 access-floor detector (DASHED circle with bar) · F6 beam
(ellipse on a horizontal bar) · D1 duct detector (rectangle with diagonal).
Templates saved: `/tmp/harness/work/templates.pkl` (17 bool arrays cropped from E-001 at
x≈476-515; row y-starts 458,557,646,740,840,942,1038,1136,1235,1328,1418,1519,1620,1717,
1825,1918,2012) and PNGs `/tmp/harness/crops/tmpl_<MARK>.png` (6× zoom).
Legend notes (E-001): 1 symbols are the only definition of a device; 2 symbols drawn at the
same plotted size here as on the plans (→ raster template matching is legitimate);
3 vertical grid lines numbered left→right, horizontal lettered bottom→top, letters I and O
not used; 4 a symbol with no instance = quantity zero; 5 a symbol not in the legend is NOT a
scheduled device; 6 quantities are the contractor's to determine; 7 bay = 1 + count of grid
lines west / letter = one further on than count of row lines south, letter FIRST then number
(e.g. `B3`); 8 a device shown on more than one sheet is ONE device (match line governs).
E-001 revision block: `4 | 2026-07-27 | ADDENDUM 1 — SEE CLOUDS`; `3 | 2026-07-24 | ISSUED
FOR CONSTRUCTION`. ⇒ Addendum 1 is already incorporated; only ADD-02 (2026-08-07) postdates
the sheets and therefore governs (E-07).

### A-102 (the only condition sheet) — verified
General sheet notes: 1 defines partition construction, fire rating, room names, damp areas;
schedules no quantity. 2 **P1 = steel stud and gypsum board; outlet boxes in P1 are 100 mm
square WITH A RAISED PLASTER RING**. 3 **P2 = nominal 200 mm concrete masonry; outlet boxes
in P2 are MASONRY boxes; a plaster ring is NOT used in masonry**. 4 **P3 = TWO-HOUR
FIRE-RATED ASSEMBLY; penetrations firestopped per 07 84 00**. 5 **areas hatched DAMP are
damp; the condensate apron of each perimeter cooling unit and the entry vestibule are DAMP**.
6 **NO AREA ON THIS PROJECT IS A WET LOCATION**. 7 symbols on E-001, heights on E-002.
8 do not scale.
Partition schedule: P1 steel stud and gypsum board — NOT RATED; P2 concrete masonry — NOT
RATED; P3 2-hour fire-rated assembly — 2 HOUR. Wall hatch colours on A-102: cross-hatch
(pink/tan diamond) = P3 2-hour; diagonal hatch = P2 masonry; plain/light grey bands = P1.
Damp hatch = fine dot stipple over the perimeter CRAH aprons (west and east runs) + SW entry
vestibule.

### Device plans E-201…E-204 — structure
Each is "POWER AND DEVICE PLAN — <quadrant> (n of 4)"; each sheet carries keynotes 1-4
(legend block at top) and general sheet notes. Sheet note 3 verbatim:
"WORK ON THIS SHEET IS THE AREA BOUNDED BY THE MATCH LINE. DEVICES ON THE FAR SIDE OF A
MATCH LINE ARE SHOWN FOR REFERENCE ONLY AND ARE SCHEDULED ON E-202, E-203, E-204."
(E-201 quotes E-202/E-203/E-204; **check each sheet's own list** — it names the other three
sheets.) ⇒ Count each sheet only inside its own match-line region (E-05/C1).
Sheet note 5: an area cross-referenced to an enlarged plan (e.g. "21 ELECTRICAL / ENTRY —
SEE ENLARGED PLANS E-231 SERIES" on E-201) is drawn EMPTY on the parent; count those devices
from E-231/232/233 (E-08/C7).
Keynotes seen: **1** "PROVIDE ONE VISIBLE NOTIFICATION APPLIANCE AT EACH STRUCTURAL COLUMN
BAY ON THE NORTH AND SOUTH WALLS NOT SHOWN" (census = structural column bays on the N and S
perimeter walls, from A-101/A-601/A-102 columns — count F1 additions; E-06);
**2** "CALL OUT FLOOR BOX IN ACCESS FLOOR (IF USED) FOR CABINET ROW. PROVIDE SERVICE
ENCLOSURE FLOORS AT EACH CABINET ROW" (floor-box census = cabinet rows on A-101);
**3** "TWO-HOUR RATED SEPARATION IS E-14 [per UFC 3-520-01 3-6.1]" — governs box separation;
**4** (present on other sheets — MUST be read; not yet transcribed).
Grid: the hall is drawn on a fine structural grid; visible column-line labels on E-201 are
`26` and `16` at the plan edge, plus letter/number margins (AA, AB, … / A, B, …). Bay count
in x is ≥ 26, y ≥ 16. Bay letters/numbers for bays come from E-001 note 7 using the drawn
column gridlines (there are many cells per grid bay: the plan detail is at cell level, the
bay at gridline level).

### Symbol detection status (IMPORTANT for whoever counts)
* Templates extracted OK (see above). Plan symbols are drawn at the same size and are
  recognizable glyphs; e.g. on E-201 tile (300,200)-(1700,1300) the visible devices are:
  R1 duplex at ~(1065,615); plain open squares (J1 candidates) at ~(690,422), (1640,422),
  (680,890), (1585,895); keynote bubble `1` at top right on the north P3 wall; keynote
  bubble `2` at bottom centre. Small squares may also be pull/junction or "cell" markers —
  verify each against the J1/P1 templates before counting.
* A naive NCC template match (`/tmp/harness/work/match2.py`, FFT + box-sum variance) returns
  thousands of hits at every threshold → NOT usable as-is; the plan linework (grid, cabinet
  outlines, hatching) correlates with the thin-stroke templates. Do NOT trust it. Better:
  (a) mask out the grid/cabinet/hatch layers by colour (device glyphs are near-black
  `[17,17,17]`, grid + fill are `[240,243,247]`/`[174,178,186]`/`[201,206,214]`), or
  (b) detect connected components of pure-black ink with 15–45 px bbox in open floor space
  and classify by hole-count / fill ratio, or (c) count visually from tiled crops — each
  plan tile of 1400×1100 px has only a handful of devices, so this is tractable and safest.
* Red symbols `[246,217,217]`-family tint = red devices (fire alarm / emergency); the pink
  diamond hatch is the 2-hour wall, not a device.

### Method for reading a plan quickly
Crop 1400×1100 tiles (PIL `.crop`) and `read_file` them; symbol glyphs are ~30 px so a
1400-wide tile is legible as-is. Plan regions: E-201 ≈ x 300-3000, y 200-2400 (quadrant at
the sheet's left); the other sheets use the same frame. Title block bottom-right; keynote
legend + general notes panels at x≈4780-6100, y≈150-1250 on every sheet.

### General (sheet) notes — verified wording on the device plans
Every device plan (E-202…E-231 shown) carries: GENERAL NOTES 1 dimensions in mm, do not
scale; 2 this sheet is one of a set, not complete on its own; 3 report discrepancies.
GENERAL SHEET NOTES on E-201/E-202/E-203: 1 equipment screened for reference; 2 device
symbols defined on E-001, this plan carries no device labels; 3 work on this sheet is the
area bounded by the match line, devices on the far side of a match line are shown for
reference only and are scheduled on the other device plans; 4 keyed notes on this sheet
require devices that are not drawn; 5 areas cross-referenced to an enlarged plan are drawn
without devices on the parent plan (count them on E-231/232/233); 6 (E-211) keynote-driven
devices …
**E-231 general sheet note 1 verbatim**: "THESE ENLARGED PLANS CARRY THE DEVICES IN THE
AREAS CROSS-REFERENCED ON THE PARENT PLANS. THOSE AREAS ARE DRAWN WITHOUT DEVICES ON THE
PARENT PLANS. COUNT THE DEVICES IN THESE AREAS FROM THESE PLANS."
The KEYNOTE legend block (numbered bubbles 1-4 and their text) is a small panel on each
device plan; on E-201 it sits around x≈1200-2100, y≈100-200 in the 2400×1553 preview
(≈ x 3400-5950, y 280-570 at full 6800×4400) — the panel is narrow, crop tight. Keynote 1,
2 and 3 text is already transcribed above; **keynote 4 is still unread** (E-201 keynote
legend shows 1,2,3 only; other sheets may add a 4th).

### Open items for BUILD (must be resolved before counting)
1. Read the keynote legend on E-201/E-211/E-231/232/233 at tight crop (e.g. (3300,60,4200,330)).
2. Determine each sheet's own match-line area and count only there.
3. Enumerate devices per sheet × bay: use tiled crops + (optionally) a black-ink component
   classifier; J1/P1/squares must be told apart by template.
4. Apply ADD-02 ITEM 02-1: in grid bay **A1** on the plan covering A1 (the power and device
   plan that owns A1 — check which), DELETE the duplex receptacles at the clouded rev-2
   location and ADD one **quadraplex (R2)** at the first and second deleted receptacle
   positions measured from the south ⇒ R1 count −N, R2 count +2 (N = number of receptacles
   clouded, ≥2; read the cloud).
5. Keynote-1 census: one visible notification appliance (F1) per structural column bay on the
   NORTH and SOUTH walls "not shown" — count structural column bays from A-101/A-601.
6. Keynote-2 census: floor boxes / service enclosure floors at each cabinet row (R7 count =
   cabinet rows shown on A-101).
7. D1 duct detectors: one per supply duct / RTU shown on M-101 or M-102; carry
   INS-DUCT-DET only (no detector material).
8. F5 access-floor detectors: 21 m² per detector over the raised-floor area (UFGS 28 31 76
   3.2.5) — the positions are shown on E-211; count them there.
9. Conditions per device: DAMP = inside a dot-hatched apron/vestibule on A-102; RATED-2HR =
   device in/at a P3 cross-hatched (2-hour) wall — the perimeter north wall and the interior
   2-hour separations; DRY-MASONRY = P2 hatched walls (south/west perimeter runs and the
   masonry core walls); else nearest wall centreline construction (mostly P1 = DRY-STUD).
   E-002 overrides: EMERGENCY (R6 + any device on the emergency branch shading), IG (R4),
   CEILING (F4 + D1), ACCESS-FLOOR (R7, F5).

## Status
- ROUND 4 (this run) — the 5 verifier issues of round 3 re-checked against the sources:
  1. R5 CRAH census HELD UP: A-601 "CRAH SCHEDULE" states QTY 4 (CRAH-01..04 PERIMETER) +
     QTY 12 (CRAH-A/B/C/D/E/Fnn, IN ROW A-F); A-601 note 6 makes QTY the installed number and
     rev 4 note "IN-ROW CRAH UNITS ADDED" + row D "20 CABINETS AND 2 IN-ROW UNITS" = 2/row x 6
     rows = 12. Census now 16 (was 20) -> R5 = 4 drawn + 16 keyed = 20 (was 24).
  2. F1 "no census basis" REJECTED (in part): E-211 SHEET KEYNOTES <4> reads verbatim "PROVIDE
     ONE VISIBLE NOTIFICATION APPLIANCE ON THE WALL AT EACH EXIT DOOR. NOT SHOWN." The A-102
     DOOR SCHEDULE has 5 doors with an EGRESS column: D-01 YES, D-02 YES, D-03 NO, D-04 YES,
     D-05 YES -> 4 exit doors. F1 = 4 N bays + 4 S bays + 4 exit doors = 12 (was 11; the old
     "3 exit doors" was wrong, the 3 extra appliances themselves were right). Keynote <4>
     now transcribed verbatim in basis §11 with a tag-by-tag census table.
  3. "three unresolved glyphs are J1" REJECTED: read at 8x, all three (E-201 C4, E-211 D5,
     E-231 C5) are circled grid letters "A" (~40 px circle + letter), not the 24x23 px open J1
     square. J1 stays 38; basis §6 now states no unresolved device symbol exists and lists the
     annotation glyphs with sheet+bay+position.
  4. E-14 "asserted not measured" FIXED: basis §7.1 lists every RATED-2HR box at its sheet x,
     scaled 9.54 mm/px at 1:75 (A-101 7200 mm structural bay = 755 px) and 6.36 mm/px at 1:50;
     min box-to-box centre distance 575 mm (E-232 R3/R2) > 300 mm; all devices on the interior
     face, no device on the exterior face -> no opposite-face pair, 1 pad per box.
  5. D1=27 "unverifiable" ANSWERED: D1 is a drawn symbol, not a keyed census (drawings govern,
     C1/C2); 25 on E-211 + 1 each on E-231/E-232 in the cross-referenced areas (E-08), no
     duplicates; INS-DUCT-DET installation only, no detector/base material (28 31 76 1.3).
  Headroom done: keynote 1-4 transcribed verbatim + census arithmetic table (basis §11),
  R2 DEV-DUP-20 description now the catalogue string verbatim (suffix removed), quadrant
  unevenness explained (basis §13.1), register E-19 notes the carton-1 allowance lines.
  Rebuild: `cd /tmp/harness/build && python3 build.py` (reads /tmp/harness/work/inventory.json,
  no re-scan needed); self-check `python3 check.py`.
  RESULT: takeoff R1 43, R2 8, R3 7, R4 6, R5 20, R6 0, R7 8, R8 0, J1 38, P1 6, F1 12, F2 4,
  F3 3, F4 6, F5 20, F6 0, D1 27 = 211 EA; 62 attribution + 17 purchase rows; basket $15,219.82.
- ROUND 3 (superseded) — every verifier issue resolved in the build script and re-run:
  D1 25 -> 27 (E-231 bay B1 + E-232 bay B4 added; the build's old "D1 on E-211 only" drop rule
  was wrong for the enlarged plans — E-231 general sheet note 1/E-08); INS-DUCT-DET 27 @ 98.15
  (band 15-119 unchanged), purchase 29; basket $14,987.77 (+$196.30).
  R1 reconciliation (glyph census) + R2 multiplicity/sensitivity + register E-14 numeric 300 mm
  + register E-20 per-line bands + register E-04b sheet+bay + keyed-note attribution rule in
  basis §3 + gasketed-plate allowance in §8 + §13 reconciliation appendix (per-sheet x per-type
  census -> adjustments -> pair x multiplicity -> item qty -> band -> extended -> basket).
  All 6 issues in the verifier report held up against the sources; none rejected.
- FINAL submission on disk: `output/submission.zip` (takeoff.csv, locations.csv, bom.csv,
  register.csv, basis.md). Rebuild with:
  `python3 /tmp/harness/build/scan.py <each E-sheet>.png` -> `python3 /tmp/harness/build/inventory.py`
  -> `python3 /tmp/harness/build/build.py`; self-check with `python3 /tmp/harness/build/check.py`.
- Method: raster symbol identification (black-ink connected components, legend templates from
  E-001, IoU match >=0.62) over E-201..E-204, E-211, E-231..E-233; E-211 note 3 keeps F4/F5/D1
  on E-211 only; keynote additions F1 11 (4 north + 4 south structural column bays + 3 exit
  doors), R5 +20 CRAH, R7 +6 PDU; ADD-02 item 02-1 removes 2 duplex and adds 2 quadraplex in A1.
- Counts (round 3): R1 43, R2 8, R3 7, R4 6, R5 24, R6 0, R7 8, R8 0, J1 38, P1 6, F1 11,
  F2 4, F3 3, F4 6, F5 20, F6 0, D1 27 (total 211). Basket total $14,987.77; 62 attribution
  lines, 17 purchase lines (5 % spare, whole cartons; min ratio 1.050).
- Build (round 3, one command from the existing scans):
  `cd /tmp/harness/build && python3 build.py` (reads /tmp/harness/work/inventory.json, which
  already holds the 27 D1 detections incl. E-231/E-232); self-check `python3 check.py`.
- Round 2 fixes (verifier issues):
  1. F1 census raised 7 -> 11. A-101 "STRUCTURAL GRID - DIMENSIONS TO COLUMN CENTRELINE 7200"
     has column lines 1/2/3 at sheet x 1490/2045/2580 plus the two perimeter corner columns on
     a 27 000 mm hall, i.e. FOUR column bays per wall (not two). North wall (P3) 4 bays =
     RATED-2HR, south wall (P2) 4 bays = DRY-MASONRY, plus 3 exit-door appliances = 11.
     APP-STROBE-120 required 11 stays in the same price band (4-35 -> $299.44).
  2. R2 assembly justified in basis.md §7: E-001 R2 glyph = two device circles; the catalogue
     has no quadraplex line, so 2 x DEV-DUP-20 in one 4 in square box + one raised ring
     (26 05 33 2.4 / UFGS 26 20 00 2.9). Counted as ONE device for box/ring/pad quantities.
  3. E-211 P1: NOT PRESENT in the delivered files - the current locations.csv and the one in
     submission.zip carry no E-211 P1 row (grep "E-211,P1" -> no match); the E-211 inventory
     holds only F2/F3/F4/F5/D1. The verifier's E-211 P1 row is from an older build; P1 = 6
     drawn pull boxes (E-201 1, E-202 1, E-203 1, E-231/232/233 1 each), all IoU >= 0.88.
  4. basis.md §6 restated: unresolved symbols now use the SAME bay convention as locations.csv
     (computed with the same bay() function) and each row gives the pair of grid lines (x and
     y) it falls between.
  Extra: damp extent, firestop box pairs per RATED-2HR pair, carton/spare note for the four
  allowance lines, and a reconciliation table for the basket total added to basis.md.