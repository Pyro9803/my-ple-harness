# NOTES — ec_0205_d100 device takeoff (ORIENT)

## Deliverables
- `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip` — archive containing (at root):
  - `takeoff.csv` — `type_mark, description, quantity`; one row per device type mark (legend entry with no instance may be 0 or omitted)
  - `locations.csv` — `sheet, type_mark, grid_bay, condition, count`; one row per (sheet, type mark, grid bay, condition), NOT per device. Per-(sheet,type mark) totals checked; bay distribution not scored.
  - `bom.csv` — `line_item, description, for_type_mark, condition, quantity, unit, unit_price, extended_price`
    - ATTRIBUTION rows: for_type_mark = type mark, condition = condition; quantity = pair device count × multiplicity. Sum of extended = BASKET TOTAL.
    - PURCHASE rows: for_type_mark = `(PURCHASE)`, condition = `(STOCK)`; one per catalogue item; quantity = buy qty (required +5% spare, rounded up to whole carton).
  - `register.csv` — `family, document, clause, value, how_satisfied`; one row per clause in criteria §5 (E-01…E-22, 23 clauses incl. E-04b)
  - `basis.md` — counting conventions+clause, sheets per type, governing issue, unresolved symbols (sheet+grid bay), condition split+source, assembly per condition+clause, spare-stock/carton method, basket total.

## Grading
- Counts EXACT, no tolerance (E-01, E-09, E-11). Hard clause failure loses all objective credit. 23 clauses, 14 HARD.
- Priced total checked within $1.00 or 0.1% (greater). Basket re-priced from submitted quantities against price list.
- Buy: required + 5% spare, round UP to whole carton; deficient purchase fails outright (E-18 HARD, E-19 soft).
- Unit price = price-list band rate for the item's own REQUIRED quantity (before spare/carton) (E-20 HARD). Bands 1-24 / 25-99 / 100+ generic, but each line has its OWN breaks in the price list.
- No type mark invented; symbol not in legend = no quantity + unresolved item in basis (E-04 HARD, E-04b soft).

## Requirements
Matrix from criteria/takeoff_criteria_manual.md §5 (23 clauses, 14 HARD). Format: R<n> | requirement | value | units | source clause | applies to | HARD/soft.

R1 | quantity reported for every device type mark shall be exactly the quantity derived from the drawing set | exact integer, 0 tolerance | count | criteria §5 E-01 | each device type mark | HARD
R2 | every type mark with at least one instance shall appear in the takeoff | 1 row each, 0 missing | count | criteria §5 E-02 / E-001 | each type mark with an instance | HARD
R3 | no type mark shall carry a quantity it does not have; legend entry with no instance = 0 or absent | 0 phantom | count | criteria §5 E-03 / E-001 note 4 | each type mark | HARD
R4 | a symbol on a plan not in the legend shall carry no quantity anywhere | 0 | count | criteria §5 E-04 / E-001 note 5 | each non-legend symbol | HARD
R5 | every non-legend symbol named in basis with sheet and grid bay | 1 entry each | count | criteria §5 E-04b | each non-legend symbol | soft
R6 | a device drawn on both sides of a match line counted once | 1 | count | criteria §5 E-05 / device-plan general note 2 | each device on a match line | HARD
R7 | every device required by a keyed note provided whether or not drawn | 1 per note requirement | count | criteria §5 E-06 / keynotes | each keyed-note device | HARD
R8 | addendum deletions out of count, additions in, where addendum postdates sheet revision | 0 deleted / 1 each added | count | criteria §5 E-07 / ADD-02 2026-08-07 | each ADD-02 item | HARD
R9 | devices shown only on an enlarged plan counted | 1 per device | count | criteria §5 E-08 / general note 4 | each enlarged-plan device | HARD
R10 | every (sheet, type mark) total in locations.csv exactly the derived one | exact | count | criteria §5 E-09 | each (sheet, type mark) | soft
R11 | per-condition counts in locations.csv agree with bom.csv attribution | exact match | count | criteria §5 E-10 | each (type mark, condition) | soft
R12 | every device assigned the condition its location gives it; per-condition counts exact | exact | count | criteria §5 E-11 / A-102, E-002 | each device | HARD
R13 | assembly attributed to each (type mark, condition) pair shall be one the spec permits | 1 permitted assembly | - | criteria §5 E-12 / 26 05 33, 26 20 00, UFGS 26 20 00 2.9, 2.12.2 | each (type mark, condition) | HARD
R14 | damp/wet device: wet-listed GFCI receptacle + gasketed weather-resistant EXTRA-DUTY while-in-use hood, gasketed plate | 1 each per device | count | criteria §5 E-13 / UFGS 26 20 00 2.12.2, 2.9 h | each damp/wet device | HARD
R15 | box in fire-rated assembly: listed intumescent firestop pad; no back-to-back, 300 mm (12 in) separation between boxes on opposite faces | 1 pad per box; 300 | mm (12 in) | criteria §5 E-14 / UFC 3-520-01 3-6.1; 07 84 00 | each box in rated assembly | HARD
R16 | mounting height per E-002 (460 mm AFF receptacle, to centre) stated in basis | 460 | mm AFF | criteria §5 E-15 / UFGS 26 20 00 3.1.10 | each type mark | soft
R17 | isolated-ground device carries one insulated equipment grounding conductor per device | 1 | count | criteria §5 E-16 / NFPA 70 250.146(D); 26 20 00 2.2 | each IG device | soft
R18 | emergency-branch device takes a separate box, not combined with normal-branch device | 1 separate box | count | criteria §5 E-17 / E-002 note 2; 26 20 00 3.2 | each emergency device | soft
R19 | purchase quantity not less than required + owner's 5 percent spare stock | >= required x 1.05 | count | criteria §5 E-18 / OPR §4 | each catalogue item | HARD
R20 | every purchase quantity a whole number of cartons at the price-list carton quantity | multiple of carton | count | criteria §5 E-19 / price list | each catalogue item | soft
R21 | unit price on every bill line = price list rate for the band the item's own required quantity lands in, before spare/carton rounding | band rate | USD/unit | criteria §5 E-20 / price list | each bill line | HARD
R22 | extended price = quantity x unit price; stated total = their sum within $1.00 or 0.1 percent | 1.00 or 0.1% | USD | criteria §5 E-21 | each bill line / basket total | soft
R23 | basis states conventions+clause, sheets per type, governing issue, unresolved symbols | complete | - | criteria §5 E-22 | basis.md | soft

HARD list (14): R1, R2, R3, R4, R6, R7, R8, R9, R12, R13, R14, R15, R19, R21 — mirrored in /tmp/harness/hard.txt.

## Method
- 4 parent device plans + fire alarm plan carry devices. E-231/232/233 enlarged plans: cross-referenced areas drawn empty on parent, count from enlarged.
- A-102 gives wall construction/fire rating/damp. E-002 gives mounting/branch per type mark.
- Conditions: DRY-STUD, DRY-MASONRY, RATED-2HR, DAMP, CEILING, ACCESS-FLOOR, EMERGENCY, IG.
- Task conventions: E-002 condition (EMERGENCY by branch, IG, CEILING or ACCESS-FLOOR by mounting) takes precedence over all; duct smoke detector under CEILING wherever it is. Else DAMP inside DAMP-hatched area on A-102. Else wall condition = nearest wall on A-102 to wall centreline. Keyed-note device drawn nowhere = wall the note names (door → wall the door is in on A-102), else DRY-STUD. No while-in-use hood in catalogue → state in basis, no line.
- Price list carton qty per line; purchase = ceil((required*1.05)/carton)*carton.

## Objective
Minimise? — no, exact takeoff + basket total priced at band rates. Score presumably exact counts + correct basket + clause register.

## Plan
1. Read E-001 legend symbols (names/marks). 2. Read A-102 walls/damp/rooms. 3. Read E-201..204, E-211, E-231..233 device symbols and keyed notes. 4. Build symbol detection (template match) + manual verification via crops. 5. Conditions per device. 6. Assemblies + BOM + pricing. 7. Register + basis. 8. Zip.

## Excluded
- Standards (UFC/UFGS/AEC) — the project spec sections restate them; used only where cited (UFC 3-520-01 3-6.1, 3-6.1.2; UFGS 26 20 00 2.9/2.12.2/3.1.10; UFGS 28 31 76 3.2.3/3.2.5; UFC 3-600-01 notification). Not extra requirements beyond restatement.

## Status
- v2 COMPLETE on disk (build command: `cd /tmp/harness/build && python3 build.py`), all five files in submission.zip.
- Census from template matching (IoU>=0.80 vs E-001 legend glyphs): R1=46 (after ADD-02 -2), R2=7 (5 drawn + 2 addendum), R3=6, R4=6, R5=4, R6=1, J1=38, P1=7, F2=4, F3=3, F4=6. D1 non-legend glyphs (25 on E-211) = 0 unresolved.
- OPEN: verifier expects R1=54, R2=13, R6=4, J1=70, P1=8, F2=4, F4=6; my detector agrees on R3/R4/R5/F2/F4 but not the rest - investigate missed glyphs (rotations? small squares?) next.
- OPEN: conditions mostly DRY-STUD (only R5 DAMP, R4 IG, F4 CEILING, R6 EMERGENCY); need A-102 nearest-wall / damp hatch / P3 rated classification.
- OPEN: keynote-derived devices (keynote 1 visible notification at each structural column bay N+S walls; keynote 3 floor box at each PDU) not yet added.
- OPEN: register rows cite documents but some generic; basis needs assembly matrix and reconciliation lines.

## Progress log
- E-001 legend: 17 symbols R1-R8, J1, P1, F1-F6, D1. Symbols are drawn at same plotted size on plans (legend note 2).
- Detection working: black ink (<28 gray) components 10-65px, IoU-classify against legend templates (55x55). E-201 gives R1=10, J1=11, R5=8, R2=1, P1=1 (dedupe by proximity needed; R5 gives 2 comps per symbol).
- E-201 keynotes: v1 = one visible notification appliance at each structural column bay on north and south walls (not shown); v2 = PDU at each location shown (equipment, see E-101); v3 = one floor box in access floor at each PDU (not shown).
- E-201 general note 4: areas cross-referenced to enlarged plan drawn without devices, see E-231.
