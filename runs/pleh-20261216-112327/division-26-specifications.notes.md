# Building 4410 — Division 26 specifications (final submittal) — working notes

Deliverable: `output/submission.zip` = `specs/` (6 DOCX) + `design_basis.xlsx` (7 sheets).

## Sections delivered (SOW 3.9)
26 05 73 POWER SYSTEM STUDIES; 26 20 00 INTERIOR DISTRIBUTION SYSTEM; 26 24 13 SWITCHBOARDS;
26 32 15 ENGINE-GENERATOR SET STATIONARY 15-2500 KW, WITH AUXILIARIES; 26 36 23 AUTOMATIC TRANSFER
SWITCHES AND BY-PASS/ISOLATION SWITCH; 26 51 00 INTERIOR LIGHTING.
Built from the UFGS .SEC masters (Aug 2026 update): specifier notes (NTE) deleted, Army tailoring options kept,
brackets/blanks resolved, non-project equipment articles deleted (busway, cable trays, load centers, MCC,
400 Hz, hazardous locations, aluminum conductors, MC/AC cable...), reviewer codes G,AE / G,DO / G,RO added per
SOW Table 2, project values inserted.

## Key calculations (scripts in /tmp/harness/build)
* Feeders (FDB-01): lengths/raceway sizes from IFC model (H2A-REVB, TEL, FA runs excluded); fewest sets then
  smallest conductor that meets ampacity, VD and 40 % fill. LE1 modelled 1.25 in EMT infeasible -> 1.5 in EMT.
* Short circuit (SCB-01 + UP-4410 Rev 2): MSB 16.04 kA -> 18 kA; H1A 14.29 -> 18; ATS-E 14.31 -> 18;
  HM1 9.95 -> 14; H2A 10.09 -> 14; HE1 13.51 -> 14; ATS-L 10.64 -> 14; 208 V buses -> 10 kA (UFC min).
* Photometric (PCB-01): candela-table flux (0.95 x rated lumens), LLF 0.81, 1 ft grid, direct+interreflected.
  Modelled quantities gave 0.294 W/ft2 (over 0.285 limit) and 102/116 below target. Revised quantities meet
  nominal IES-26 11.6 targets: 10,905 W / 38,400 ft2 = 0.284 W/ft2.
* Step load (GSB-01): 2 steps (minimum). Step 1 = 4 ATS-L loads + EF-1-4, RECEPT-HE1, CHWP-1, CHWP-2
  (177.8 kVA start, 10.22 % dip, 1.42 s); step 2 = AHU-1, AHU-2 (189.0 kVA start, 92.0 kVA running before,
  10.25 % dip, 1.42 s). Total running 144 kVA = 115.2 kW <= 150 kW.

## Final state (validated)
- submission.zip: 6 DOCX in specs/ + design_basis.xlsx (7 sheets: Sections 6, Feeders 17, ShortCircuit 11,
  Photometric 36, StepLoad 2, Register 125, Findings 13).
- No brackets/blanks left in any section; specifier notes and non-Army tailoring deleted; reviewer codes
  G,AE / G,DO / G,RO applied per SOW Table 2; cross-references normalised to the exact project-manual titles
  and references to sections outside the project manual removed (SOW 3.8).
- Self-checks (verify.py): 17 feeders re-derived and compliant; 11 bus ratings = next standard >= total and
  >= UFC floor; 36 spaces meet nominal IES-26 11.6 targets, whole-building LPD 0.284 <= 0.285.

## Strict review (2nd pass)
- limits ledger /tmp/.selfcheck/limits.csv: 25 lines, 21 PASS, 4 N/A, 0 FAIL (script ledger.py reads the delivered xlsx).
- Design changed for margin: MSB 4x400 kcmil, HM1 1x400, H2A 1x2/0 (ampacity margin was 0.8 / 0 / 0 %); SC re-run:
  MSB 16.79, HM1 10.39, H1A 14.95, H2A 10.78, ATS-E 14.95, HE1 14.07->18 kA, ATS-L 10.89, 208 V 6.09/4.28/3.14/3.03 -> 10 kA.
- New finding F-14: LP2A 225 A bus = 8 % spare < 15 % UFC 3-520-01 3-2.1 -> 400 A bus required in 26 20 00.
- 26 36 23 file renamed BY-PASS-ISOLATION (a '/' had made a sub-folder in the zip).
- Register split one-value-per-row and missing clauses added: 191 rows.
- join_check.py 0 failures; recount_source.py 0 mismatches; proximity (IFC 3D): T-C1 and LC1 inside room 116.
