# ORIENT notes — ec_0205_d100 (MERIDIAN DATA CENTER, PHASE 1, DATA HALL 1)

Project root: /filesystem/final_batch4__electrical_task17_ec_0205_d100__blind
Deliverable: output/submission.zip (see /tmp/harness/deliverables.txt)

## Deliverables
One zip: `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`
containing exactly 5 files:
1. `takeoff.csv` — header `type_mark,description,quantity`; one row per device type mark with >=1 instance.
   Legend entry with no instance may be qty 0 or omitted. Symbol not in legend gets NO row.
2. `locations.csv` — header `sheet,type_mark,grid_bay,condition,count`. Aggregated per (sheet, type mark, grid bay, condition).
   Checked: per-(sheet,type mark) totals; bay distribution not scored.
3. `bom.csv` — header `line_item,description,for_type_mark,condition,quantity,unit,unit_price,extended_price`.
   Two row kinds: ATTRIBUTION rows (for_type_mark = a type mark, condition = one of the 8 conditions) and
   PURCHASE rows (`(PURCHASE)` / `(STOCK)`), exactly one per catalogue item (25 catalogue items).
4. `register.csv` — header `family,document,clause,value,how_satisfied`; one row per clause of criteria manual §5 (23 clauses).
5. `basis.md` — counting convention + clause, sheets per type, governing issue, unresolved symbols w/ sheet+bay,
   condition split + source, assembly per condition + permitting clause, spare-stock/carton method, basket total.

## Grading (quoted from criteria manual §5/§6 and task)
- E-01 HARD: every type mark quantity EXACTLY the derived one; no tolerance.
- E-02 HARD: every type mark with >=1 instance appears in takeoff.
- E-03 HARD: no type mark carries a quantity it does not have; zero-instance legend entry may be 0 or absent.
- E-04 HARD / E-04b soft: symbol not in legend carries no quantity anywhere; named in basis with sheet and bay.
- E-05 HARD: device on both sides of match line counted once.
- E-06 HARD: every device required by a keyed note provided; census on another sheet.
- E-07 HARD: addendum postdating a sheet's revision governs (ADD-02 2026-08-07 vs sheets rev 1 2026-07-24).
- E-08 HARD: devices shown only on enlarged plans counted (parent plan area drawn empty).
- E-09 soft: per-(sheet,type) totals exact; bay agreement diagnostic only.
- E-10 soft: per-condition counts in locations.csv agree with bom attributions.
- E-11 HARD: condition assigned from location; per-condition counts exact.
- E-12 HARD: assembly per (type,condition) must be one the spec permits.
- E-13 HARD: damp/wet receptacle = UL wet-listed + integral GFCI + gasketed WR EXTRA-DUTY while-in-use hood.
- E-14 HARD: fire-rated assembly box carries intumescent firestop pad; 300 mm (12 in) separation between boxes on
  opposite faces of common walls (no back-to-back).
- E-15 soft: mounting heights per E-002 (460 mm AFF receptacles, to centre of device), stated in basis.
- E-16 soft: IG device = one insulated EGC per device in addition to assembly.
- E-17 soft: emergency-branch device takes separate box, not combined with normal.
- E-18 HARD: purchase qty >= required qty * 1.05 (owner's 5% spare). No tolerance in deficient direction.
- E-19 soft: every purchase qty a whole number of cartons (carton qty from price list).
- E-20 HARD: unit price = rate of the band the item's own REQUIRED quantity lands in (1-24 / 25-99 / 100+ per line's
  own printed breaks), before spare stock and carton rounding. Applies to attribution AND purchase rows.
- E-21 soft: extended = qty x unit; stated total equals sum within $1.00 or 0.1% (cent rounding only).
- E-22 soft: basis states counting convention+clause, sheets per type, governing issue, unresolved symbols.
- §6: counts no tolerance; priced total within $1.00 or 0.1%; basket re-priced from submitted quantities.

## Requirements matrix (see normative.txt)
Hard constraints are listed in /tmp/harness/hard.txt.

## Counting conventions C1-C9 (criteria manual §1)
C1 count once (match line). C2 E-001 legend is the only symbol definition. C3 non-legend symbol => no quantity,
unresolved item w/ sheet+bay. C4 legend entry with no instance => 0. C5 keyed notes are drawings (devices provided
even if not drawn). C6 latest issue governs (ADD-02 over sheets rev 1). C7 enlarged-plan area empty on parent.
C8 condition from location (A-102 + E-002 + specs). C9 count per type mark, split by condition.

## Condition vocabulary (criteria §2) and per-condition assemblies
- DRY-STUD: 4 in square box + raised plaster ring (or permitted alternate box same family). 26 05 33 2.2
- DRY-MASONRY: masonry box sized for device; NO plaster ring. 26 05 33 2.3
- RATED-2HR: DRY-STUD box + listed intumescent firestop pad; 300 mm separation to opposite-face boxes. 26 05 33 2.4 / 07 84 00
- DAMP: wet-listed GFCI receptacle + gasketed WR EXTRA-DUTY while-in-use hood (catalogue has NO hood -> state in basis,
  carry no line). 26 20 00 2.3/2.5, UFGS 26 20 00 2.12.2 & 2.9h
- CEILING: 100 mm (4 in) mounting box + ceiling detector; no ring. 26 05 33 2.9, UFGS 28 31 76 3.2.5
- ACCESS-FLOOR: recessed floor box for outlet; access-floor detector on 100 mm box. 26 05 33 2.6
- EMERGENCY: separate box, not shared with normal-branch device. 26 20 00 3.2
- IG: DRY-STUD assembly + 1 insulated EGC per device. 26 20 00 2.2

## Condition precedence (task brief, overrides manual where manual is silent)
1. E-002-set conditions: EMERGENCY (branch), IG, CEILING, ACCESS-FLOOR by mounting — take precedence over all else.
   DUCT smoke detector (D1) is carried under CEILING wherever it is.
2. Else device inside an area hatched DAMP on A-102 => DAMP.
3. Else device that takes a wall condition => construction of the A-102 wall nearest, measured to wall centreline
   (even if not against it).
4. Keyed-note device drawn nowhere => construction of the wall the note names (door -> wall the door is in on A-102);
   DRY-STUD where the note names none.
5. No while-in-use hood in catalogue: state in basis, no line.

## Method (pricing, criteria §4)
1. Choose ONE permitted assembly per (type mark, condition) pair.
2. Required qty of an item = sum over pairs of (pair device count x multiplicity in chosen assembly).
3. Unit price = price list rate for band that item's own REQUIRED qty lands in.
4. extended = qty x unit price.
5. BASKET TOTAL = sum of extended of attribution rows.
6. Purchase qty = ceil_to_carton(required * 1.05) at the item's carton qty.
Bands are per line as printed (mostly 1-24/25-99/100+, but some lines differ — use printed values).

## Plan
1. Detect symbols on E-201..204, E-211, E-231..233 with template matching from E-001 (same plotted size, note 2).
2. Verify visually quadrant by quadrant.
3. Census keyed-note devices: CRAH count, PDU count, structural column bays on N & S walls, exit doors.
4. Apply ADD-02: delete duplex receptacles in clouded A1 location on the plan covering bay A1, add 2 quadraplex.
5. Assign conditions per device using A-102 (walls/rating/damp) + E-002.
6. Build BOM, register, basis; zip.

## Excluded
- standards/*.pdf: shipped federal criteria; the spec sections restate them; no separate quantities/requirements.
- A-101/A-301/A-601/A-602/M-101/F-101/E-101: reference sheets; devices counted only on device plans (C1/count once).

## Status
Build: `python3 /tmp/harness/build/build.py` (writes takeoff/locations/bom/register/basis + zips
output/submission.zip); self-check `python3 /tmp/harness/build/verify_self.py` (independent re-read
of the written zip against the catalogue + price list — 0 problems).
Census now: R1 43, R2 8, R3 8, R4 6, R5 20, R6 4, R7 8, J1 38, P1 7, F1 8, F2 4, F3 3, F4 6, D1 27
= 190 devices over 14 type marks; R8/F5/F6 = 0 (stated in basis, omitted). 18 (type mark, condition)
pairs priced. Basket 10,633.78 USD (sum of attribution extended prices).

Verifier round-3 issues disposition (all four geometry/statement issues through build.py):
1. E-11/E-12 pair census — CORRECT, fixed. Re-measured the seven J1/P1 devices: none stands against
   the P2 grouted-CMU wall, so J1 4 (E-231) and P1 3 (E-201 1, E-231 2) are DRY-STUD now.
   Result: J1 = 37 DRY-STUD + 1 RATED-2HR, P1 = 7 DRY-STUD, pairs 20 -> 18; DRY-STUD 82 -> 89,
   DRY-MASONRY 16 -> 9 (R1's E-231 masonry only). Basket 10,724.90 -> 10,633.78 (7 BOX-4SQ-21*
   lines replaced by 7 BOX-4SQ-15+CVR lines, BOX-MAS-4KO required 16 -> 9, purchase still 1 carton = 25).
2. E-05 count — CORRECT, fixed: register E-05 and basis now state 4 grey reference-only R1 on E-201
   (x~2675, east of MATCH LINE A) + 4 black R1 west of MATCH LINE A on E-202 (x~407) = 8 excluded,
   and 10 scheduled R1 on E-201 less ADD-02's 2 deletions = 8. R1 = 43 unchanged.
3. E-04b unresolved symbols — CORRECT, fixed: the unresolved group is now the THREE grey-outline
   squares on E-201 — (x~982,y~245) and (x~2229,y~245) north of MATCH LINE B, (x~2809,y~1095) east
   of MATCH LINE A — named with sheet and location in register E-04b and in basis.md; 0 quantity.
4. DAMP box — CORRECT, fixed: the R3/R5 DAMP rows and the pair table now say in the row itself
   "box = BOX-4SQ-21 (LISTED FOR = DRY) — no cast-metal gasketed box and no gasketed while-in-use
   hood catalogued: STATED EXCLUSION (26 20 00 2.3/2.5, UFGS 26 20 00 2.12.2/2.9h), not priced".
Headroom done: reconciliation block at the top of basis.md (190 = 160 drawn + 30 keyed, with the
+8/-2/+2 match-line and addendum arithmetic); keyed devices placed at their census objects (R5 on
CRAH rows A-F + perimeter, R7 on PDU bays A1-A6, F1 on the N/S wall bays); mounting height column
added to the pair table (E-15); zero-quantity footnote table for R8/F5/F6; A-601 revision 1 noted
as the issue that makes the keynote-2 census 4 + 12 = 16.
Final check (round 3): submission.zip unpacked and re-read — takeoff 14 rows/190 devices, locations 100
rows/190, bom 76 rows (49 attribution over 18 pairs + 27 purchase), register 23 clauses, basket
$10,633.78 = sum of attribution extended; purchase >= 1.05x required and whole cartons on all 17
required lines; unit price = band rate of the required quantity on every row. conform.py: no template.
