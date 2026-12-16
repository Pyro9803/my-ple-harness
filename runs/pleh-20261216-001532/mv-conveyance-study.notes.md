
## Independent review 2026-12-16
- Recomputed CEDB/RMC takeoffs from Segments/Structures per RFP 3.7: match (DUCT-CE, EX-MACH, CONC-PL, BF-COMP, SPACER, GND-DB, TAPE, REBAR, PAVE-CUT).
- Labor/equipment/material rates, profit, bond, escalation verified against WD Mod 5, burden file, EP 1110-1-8 App B, PPI, surety letter, UFS Table 4-2.
- FIXED: C03 ampacity per set 461.3 -> 438.7 A (depth correction 0.951 at the 54 in cover gas crossing; the delivered had omitted it; C06 had it).
- FIXED: HDD segment spare_ducts blank -> 2/2/1/1/1 (UFC 3-550-01 3-11.2.2).
- FIXED: report bond rate 1.2085 -> 1.2063 (matches Markups); C05 TRAY-EN clause text MR-2 16 in.
- Rezipped output/submission.zip (xlsx + md at zip root).
## Second selfcheck pass
- Stored cached results for all 397 formulas (Items 14, Alternatives 374, LaborRates 9) by patching <v> into the sheet XML after openpyxl save; formula chain re-verified (0 mismatches over 34x11 cells).
- Register: the 6 bundled rows and the row the checker read as a formula were split into 25 single-value rows (register now 294 rows, renumbered R001-R294).
- selfcheck: 0 PROBLEM (only notes remain: 4 word-only rows for prohibitive clauses, and the generic "clauses that print none need rows" note).
