# ORIENT notes — Papago Federal Center, Condenser Water Heat Rejection Replacement
Task dir: `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind` (blind: no verifier).
Deliverable: `output/submission.zip`.
All extracted text: `/tmp/harness/sources/*.txt` (DOCX, XLSX, DXF-derived text, PDF text, IDF/CC/HH copied).
Requirement scan: `/tmp/harness/normative.txt` (normative.py over all docs).
HARD list: `/tmp/harness/hard.txt`.

## Deliverables
`output/submission.zip` with, at its root (bare filenames):
1. `CT_SCHEDULE_CUP.dxf`, `CT_SCHEDULE_ANNEX.dxf`, `CT_SCHEDULE_LAB.dxf`
2. `CT_CALC_CUP.xlsx`, `CT_CALC_ANNEX.xlsx`, `CT_CALC_LAB.xlsx`
3. `constraint_register.csv`
4. `design_basis.md`

### DXF (DC-02 A.1) — plan units FEET, in M-401 Rev C coordinates
Layers read: `M-CTWR-SCHD`, `M-CTWR-PLAN`, `G-TBLK`.
`M-CTWR-SCHD`: one TEXT or MTEXT per field, `"<TAG> <KEY> <VALUE>"`, no units in value.
- Cell rows TAG `CT-1..CT-n` (one set per installed cell, identical values): `MODEL GPM FANHP MOTOREFF MOTORPOLES MOTORENCL ELIMINATOR DRIFT MATERIAL OPWEIGHT SOUNDLW`
  (GPM = GPMTOTAL/CELLS; MOTOREFF percent; DRIFT percent of design flow; SOUNDLW dB(A) at full speed).
- Plant rows TAG `PLANT`: `CELLS GPMTOTAL WBDESIGN CWSDESIGN RANGEDESIGN APPROACHDESIGN CWSMIN CWSOFFSET COC BASINCLR EVAPMETHOD BASINHEATER BLOWDOWNCTRL EQUALIZING`
  (EVAPMETHOD = `SATURATED-EXIT`|`LOSS-FACTOR`; BASINHEATER/BLOWDOWNCTRL/EQUALIZING = `YES`|`NO`; BASINCLR ft roof-top→basin underside).
`M-CTWR-PLAN`: exactly one closed LWPOLYLINE per installed cell = plan rectangle of the cell support frame (12x24 ft etc. from VD-01), inside the equipment zone, no extra polylines on that layer.
`G-TBLK`: title block carrying a revision (e.g. "REVISION 0 …" or "REV C").
Coordinate systems (from M-401 RevC, all feet): CUP roof outline (-6,-6)-(176,96); CUP equipment zone rect (8,8)-(82,52) "74 FT X 44 FT"; CUP OAIs at (108,10) and (108,50). ANNEX roof (-4,196)-(178,298); zone (10,210)-(84,254); OAIs (110,212),(110,252). LAB roof (-2,398)-(180,500); zone (12,412)-(86,458) "74 x 46"; OAIs (112,414),(112,456). Title blocks for all plants are drawn at (-10,-70)-(180,-26) — the same origin for all three plants, so the three plants each sit on their own origin in the same sheet: place plant geometry in these absolute coordinates.
Framing zones (S-401 RevC, service superimposed loads, supports must bear entirely within ONE zone):
- CUP: S1 x 0–46, y 0–60 → 126 psf; S2 x 46–110, y 0–60 → 120 psf.
- ANNEX: S1 x 0–44, y 200–262 → 128 psf; S2 x 44–112, y 200–262 → 124 psf.
- LAB: S1 x 0–74, y 400–466 → 126 psf; S2 x 74–118, y 400–466 → 118 psf.
Superimposed load of a unit = operating weight / plan area of its support frame (S-401 note 3).

### XLSX (DC-02 A.2) — 5 sheets, numbers not text, no blanks
`DesignPoint` (key/value, key in A, value in B): DesignWetBulb_F, DesignLoad_tons, HeatRejection_BTUH, CWFlow_gpm, Range_F, Approach_F, CWS_F, CWR_F, WaterFlowRatio, CellsInService, RedundancyWetBulb_F, RedundancyCapacity_tons, DryBulb996_F.
DesignPoint reports ACHIEVED performance of the selected equipment at the design point (not the scheduled target).
`OffDesign` table (header row + ≥40 rows, whole year): WetBulb_F, DryBulb_F, Hours, Load_tons, ChillersOn, CellsOn, CWFlow_gpm, AirFlowRatio, FanPLR, Range_F, CWS_F, CWR_F, ChillerkW, FankW, PumpkW, TotalkW, Makeup_gpm. Hours sum = 8760 (2 %).
`WaterBalance`: EvaporationMethod (`saturated-exit`|`loss-factor`, must agree with DXF), AnnualEvaporation_kgal, AnnualDrift_kgal, AnnualBlowdown_kgal, AnnualMakeup_kgal, PeakDayMakeup_gal, CyclesOfConcentration, MaxAllowableCOC, ScalingIndexAtCWR.
`Energy`: AnnualChillerEnergy_kWh, AnnualFanEnergy_kWh, AnnualPumpEnergy_kWh, AnnualPlantEnergy_kWh (= sum of the three within 2 %), PeakCoincidentDemand_kW, MCCSpareCapacity_kW.
`LifeCycleCost`: DiscountRate, StudyPeriod_yr, ConstructionPeriod_yr, UPVStarElectricity, UPVStarWater, UPVNonFuel, Investment_USD, AnnualEnergyCost_USD, AnnualWaterCost_USD, AnnualOMCost_USD, PVEnergy_USD, PVWater_USD, PVOM_USD, PVReplacement_USD, PVSalvage_USD, LCC_USD, BasicDesignLCC_USD, NetSavings_USD.

### constraint_register.csv
Header exactly `id,document,clause,requirement,value,items_bound`. One row per requirement applied. document = the designation a document gives itself (e.g. "DC-02 Revision 3", "GSA PBS-P100 (2024)", "UFM 3-230-13", "VD-01 revision 1", "PW-LTR-014", "PW-LTR-019", "UT-01", "WT-01 Revision 1", "23 65 00", "RFI-031", "E-601 Rev C", "M-601 Rev C", "M-603", "VD-02"/"VD-03 rev 2"/"VD-04 rev 1"/"VD-05", "UFC 3-410-01 Change 1", "10 CFR Part 431 Subpart B", "10 CFR Part 436 Subpart A", "EC-01 Revision 0", "NIST Handbook 135 2025 supplement", "M-401 Revision C", "S-401 Revision C", "E-501 Rev C"). clause = real paragraph/table/figure/revision number.
NEVER cite as authority: UFC 3-400-02 (CANCELLED), UFC 3-230-13 (2023, superseded), NIST IR 85-3273-39 (2024, superseded), M-401 RevB, 23 25 00 (closed systems only), NISTIR85-3273-40 as "IR 85-3273-39".

### design_basis.md
Free prose plus exactly these line forms:
```
GOVERNING CONSTRAINT CUP: <name> (relative margin <value>)
GOVERNING CONSTRAINT ANNEX: <name> (relative margin <value>)
GOVERNING CONSTRAINT LAB: <name> (relative margin <value>)
CONFLICT 1: ADOPTED <doc> <clause> | SET ASIDE <doc> <clause>
CONFLICT 2: ADOPTED <doc> <clause> | SET ASIDE <doc> <clause>
CONFLICT 3: ADOPTED <doc> <clause> | SET ASIDE <doc> <clause>
```
`<name>` ∈ {water allocation, electrical capacity, roof area, structural capacity, condenser flow limit, tower capability}, the smallest margin.
Conflicts (DC-02 Table 5 order):
1. Outdoor design condition for COOLING TOWER SELECTION: ADOPTED UFC 3-410-01 (2025, Change 1) 2-4.2.4 (1.0 % WB + 5 °F) | SET ASIDE GSA PBS-P100 (2024) 5.1.3 (0.4 % evaporation design wet bulb). (PBS-P100 5.1.3 still governs the failure/redundancy case — RFI-031 resp. 1 — but that is not the selection basis; note it in prose.)
2. Water treatment edition: ADOPTED UFM 3-230-13 (5 Feb 2026) | SET ASIDE UFC 3-230-13 (2023).
3. Roof plan revision: ADOPTED M-401 Revision C | SET ASIDE M-401 Revision B.
Also must state: weather basis + clause, evaporation formulation, method per part, judgement calls.

## Grading (quoted/condensed from task.md "What is graded")
- Grader recomputes each plant from the DXF design with EnergyPlus source + performance data sets over scenario bins from the LCD record and checks the workbook.
- 28 families/plant, 15 hard families. Score = 0.4·p + 0.6·[h=1]·O per plant; task score = mean of 3.
- O = NS/NS* clipped [0,1]; NS < 0 ⇒ no objective credit; NS more than 1 % below NS* ⇒ hard family fails (withholds objective).
- Family counts only if plant passes + register carries the governing hard requirements. Missing hard requirement ⇒ every family it governs fails on every plant. ONE register row citing a superseded/cancelled document as authority ⇒ register family fails.
- Indispensable: cell count, cell model, GPMTOTAL, CWSMIN, CWSOFFSET, COC.
- Tolerances: see the task table (energy/peak demand/makeup 10 %; drift 30 % or 1000 gal; heat rejection & range 5 %; load & flow 1 %; MCC spare 1 %; design WB 0.3 °F; redundancy WB & 99.6 % DB 1 °F; cells exact; CWS/approach between achieved and scheduled ±max(0.8 °F,10 %); WFRR 0.03; redundancy capacity 6 % (≥20 t); component energies sum 2 %; hours 2 %; top-3-hour bins total kW 10 % and CWS ±max(0.8 °F, 10 % approach); LCC keys: rate 0.0001, periods exact, elec/nonfuel factors 0.5 %, water 1 %, investment 1 %, annual & PV 10 %, replacement/salvage 5 % or $5k, LCC 5 %, basic 3 %, NS max(25 % NS, 1 % basic LCC); LCC = inv + PVs − salvage 1 %; NS = basic − LCC 1 %).
- COC ≤ allowable at design CWR; 2-dp accepted up to +0.01.

## Requirements matrix (R# | requirement | value | source | applies to | HARD?)
HARD = safety/feasibility failure. See /tmp/harness/hard.txt for the HARD subset in the required format.

R1 Cell model must be from VD-01 CTX Series C (23 65 00 §2.1); one model & one size & identical fan/motor/eliminator/material for all cells of a plant (DC-02 6.1) | cells. HARD
R2 Number of cells must be a whole multiple of the number of chillers served (DC-02 6.1): CUP 2 ch → 2,4,6…; ANNEX 2 ch → 2,4,6…; LAB 3 ch → 3,6,9… | cells. HARD
R3 Scheduled design CW flow = flow with every chiller running; flow with n chillers = n/N of it (DC-02 6.2). Pump Q_ref: CUP 1500, ANNEX 1500, LAB 1065 gpm (DC-02 Table 3) | plant. HARD
R4 Per-chiller condenser flow within VD-03 limits: CUP/ANNEX 750–1800 gpm; LAB 532–1278 gpm | machine. HARD
R5 Per-cell flow within VD-01 min/max: 0600 300/720; 0900 450/1080; 1350 675/1620; 1800 900/2160 gpm | cell. HARD
R6 Water flow rate ratio (cell flow / VD-01 nominal flow 600/900/1350/1800) within performance object 0.75–1.25 at every scenario AND in the redundancy case (DC-02 6.8, 6.3). WFRR is never clamped. | cell. HARD
R7 Range within performance object limits: 2–40 °F (YorkCalc 1.1111–22.2222 °C); approach 2–72 °F (1.1111–40 °C); L/G ≤ 8 at every scenario (DC-02 6.8) | plant. HARD
R8 Inlet WB is clamped to object limits (–34.4…26.6667 °C = –30…80 °F) before evaluation; design WB = 80 °F lands exactly on the max; not a tested envelope limit (DC-02 6.8) | plant.
R9 Redundancy: design block load met with the largest single cell out of service, at failure-case WB, remaining cells at full fan speed, entering CW no warmer than the machines' max 95 °F, at unchanged design flow; remaining-cell flow inside VD-01 limits and WFRR limits (DC-02 6.3; PBS-P100 5.1.3) | plant. HARD
R10 Design point: at design WB and design block load, all chillers running at scheduled flow, cells at full fan speed, deliver CW ≤ CWSDESIGN and chillers carry the load at that ECWT (DC-02 6.9) | plant. HARD
R11 Design WB basis: 1.0 % annual WB of the POR (observations only, single annual population) + 5 °F (UFC 3-410-01 2-4.2.4). = 80.0 °F. (DC-02 5.2) HARD
R12 Failure-case WB basis: 0.4 % annual WB of the same POR + 5 °F = 81.0 °F (PBS-P100 5.1.3; RFI-031 Q1) HARD
R13 POR = NCEI LCD record of the airport station serving the site, 3 complete years (Phoenix Airport 72278023183, 2022+2023+2024), only FM-15/FM-16 observations, daily/monthly summary rows excluded; other stations excluded (DC-02 5.1) | package. HARD (feasibility of every bin)
R14 Scenario bins: WB in 2 °F bins, DB in 5 °F bins, lower edge = largest whole multiple of bin width ≤ value, mid-point = lower + half width; counts scaled to 8760 h/yr; bin load = M-603 load at bin DB; if DB mid < WB mid use WB mid (DC-02 5.3) | package.
R15 Freeze: basin heater + heat-traced makeup only where 99.6 % annual DB ≤ 32 °F. Computed 99.6 % DB = 41 °F ⇒ BASINHEATER = NO (DC-02 5.4; 23 65 00 2.4) | plant.
R16 Barometric pressure = mean station pressure of the POR (≈28.72 inHg = 97.3 kPa), not sea level (DC-02 5.5) | package.
R17 Water properties 8.33 lb/gal, 1.0 BTU/lb·°F ⇒ heat rejection BTU/h = 500 × gpm × range (DC-02 5.5) | package.
R18 Every tower fan motor driven by a VFD (DC-02 6.1; PBS-P100 5.3.2.3; E-501 note 2) | cell.
R19 Fan power: shaft power ∝ air flow ratio³ (VD-02 FanPowerRatio table / "cube law"); fan must not exceed motor nameplate hp at any operating point; gear reducer service factor not available as fan power (VD-02 Drives; 23 65 00 2.5) | cell. HARD (fan power <= nameplate)
R20 Motor nameplate is fixed per model (20/15/30/20/40/30/60/40 hp by model); efficiency must be one of the two offerings (91.7/89.5 for 15&20 hp, 93.6/91.0 for 30 hp, 94.1/92.4 for 40 hp, 94.5/93.0 for 60 hp), 6 pole TEFC (VD-02 MotorData) | cell. HARD (10 CFR 431 Subpart B: premium-efficiency motor required)
R21 Drift eliminator certified drift ≤ 0.002 % of design circulating flow (23 65 00 2.3) ⇒ only DE-2 (0.002) or DE-3 (0.0005); DE-1 0.005 excluded. Drift in water balance = certified rate of the eliminator selected × design flow, ∝ air flow ratio (VD-04 §1) | cell. HARD
R22 Water contact surfaces must not be galvanised steel (PBS-P100 5.3.3.11; 23 65 00 2.2) ⇒ G-235 excluded; SS-304, SS-316 or FRP-PV | cell. HARD
R23 Sound: A-weighted sound power at full fan speed ≤ 102 dB re 1 pW (23 65 00 2.6) ⇒ CTX-1800-S (103) excluded | cell. HARD
R24 Air inlet clearance 6.0 ft (0600/0900), 7.0 ft (1350), 8.0 ft (1800) on every air inlet face, between cells and to any obstruction/zone boundary (VD-01 §2, §7; 23 65 00 3.1) | package. HARD
R25 Minimum 4 ft clear between roof top and underside of basin ⇒ BASINCLR ≥ 4.0 ft (PBS-P100 5.3.2.3) | plant. HARD
R26 Minimum separation cooling tower ↔ outdoor air intake = 25 ft (PBS-P100 Table 5.2) | package. HARD
R27 Equipment entirely inside the equipment zone of M-401 Rev C (no equipment outside) and supports bear entirely within one framing zone of S-401 Rev C (M-401 notes 1,3; S-401 note 2) | package. HARD
R28 Structural: (operating weight / support frame plan area) ≤ allowable superimposed load of the framing zone the cell bears on: CUP S1 126 / S2 120; ANNEX S1 128 / S2 124; LAB S1 126 / S2 118 psf | cell. HARD
R29 Each chiller must have its own matching cooling tower/cell, equalising lines between basins and automatic isolation valves on each cell supply so a cell can be taken out with its chiller running (PBS-P100 5.3.2.3; 23 65 00 2.7) ⇒ EQUALIZING = YES | plant. HARD
R30 Automatic blowdown + chemical feed provisions at every tower (UFC 3-410-01 §908 as amended in 3-2.8.2; WT-01 §3) ⇒ BLOWDOWNCTRL = YES; conductivity controller, automatic blowdown valve, inhibitor/biocide metering pumps, makeup meter | plant. HARD
R31 CW supply setpoint = max(scheduled floor, outdoor WB + scheduled offset), not below the chillers' minimum ECWT (CUP 60 °F, ANNEX 75 °F, LAB 55 °F) (DC-02 6.7; RFI-031 Q2; VD-03 §2) | plant. HARD
R32 Fans modulate per the EnergyPlus VS tower model (full speed / modulate / free convection at AFRR 0.125 / minimum speed 0.3 with cycling); bypass valve holds setpoint (DC-02 6.7; VD-02 Drives) | plant.
R33 Chiller staging: smallest number of machines whose available capacity (reference capacity × CAPFT at operating LCHWT/ECWT, no PLR cap) meets block load; load split equally (DC-02 6.5) | plant. HARD (feasibility)
R34 Cell staging: distribute to all installed cells unless per-cell flow < effective minimum = max(VD-01 min flow, flow at WFRR 0.75); isolate one at a time until per-cell ≥ effective min (DC-02 6.6) | plant.
R35 Peak coincident demand = max over scenario bins only of (chiller + fan + pump) kW; not design point, not redundancy; excludes basin heater/controls/lighting (DC-02 6.10) | plant. HARD (must be ≤ MCC spare)
R36 MCC spare capacity: CUP 528 kW, ANNEX 590 kW, LAB 660 − 3×[7.5 hp / (0.917 × 0.97)] = 660 − 18.86 = 641.1 kW; no service upgrade (E-601 Rev C; RFI-034) | plant. HARD
R37 Annual plant electrical energy = Σ bin hours × coincident demand of chillers+fans+pumps (DC-02 4) | plant.
R38 COC ≤ allowable: min(silica limit 150/M_SiO2 = 150/16.0 = 9.375, PSI ≥ 5.60 limit evaluated at design CWR). CC/CaSO4/PO4 predictions not controlling (WT-01 §4; UFM 3-230-13 5-3.2.5, App A) | plant. HARD
R39 Annual makeup ≤ annual allocation: CUP 10,300; ANNEX 12,600 (amended by PW-LTR-019 §1 — 13,300 and 4000? NO: 12,600); LAB 17,400 kgal/yr (PW-LTR-014 §1 Table 1; PW-LTR-019) | plant. HARD
R40 Peak-day makeup ≤ peak-day allocation: CUP 58,000; ANNEX 62,000; LAB 80,000 gal/day, tested as 24 h at the design day (design WB, design block load, highest DB tabulated on M-603 = 112 °F) (PW-LTR-014 §2) | plant. HARD
R41 Blowdown ≤ daily discharge limit on the same peak-day basis: CUP 14,500; ANNEX 15,800; LAB 20,800 gal/day (PW-LTR-014 §3) | plant. HARD
R42 Separate makeup and blowdown metering per plant (PW-LTR-014 §4) | plant.
R43 Water rates $1.94/kgal makeup, $3.20/kgal blowdown; 3.5 %/yr nominal forecast (PW-LTR-014 §5) | package.
R44 Electricity $0.0712/kWh + $17.80/kW-month demand charge × 12 (ratchet) (UT-01 Table 1, §2) | package. Basic service charge omitted (EC-01 Table 2).
R45 Treatment $0.42 per 1,000 gal makeup; routine maintenance per VD-05 ServiceLife (G-235 4100, SS-304/316 3200, FRP-PV 3600 USD/cell/yr) (WT-01 §6; VD-05) | package.
R46 Investment = cells × (base price + material adder + eliminator adder + premium motor adder) + 0.85 $/lb × operating weight + 14,000 $/cell connections + 60,000 $/plant controls (VD-05 BudgetPricing/Options/Installation) | package.
R47 Discount rate = DOE real 3.0 % (2025 NIST supplement DiscountRateMemo; EC-01 §4) | package.
R48 Study period = 1 yr construction + 25 yr service = 26 yr from base date; base date 1 Oct 2025 (EC-01 §2, §3, §7; 10 CFR 436.14(d)(2)(i)) | package.
R49 PV factors: UPV* from 2025 supplement (UPV-DOE table, West/Mountain, Commercial, Electricity) at N = service years; non-fuel UPV from Table 2/3a; water escalated at 3.5 % nominal restated with implied inflation (1.045/1.03) ⇒ ≈2.01 % real (EC-01 §3, §4, Table 2) | package.
R50 Replacement at end of service life at installed price of one cell (base + options + rigging + connection), controls not replaced; salvage straight-line at the unexpired fraction (EC-01 §7) | package.
R51 LCC = Investment + PVEnergy + PVWater + PVOM + PVReplacement − PVSalvage; NS = BasicDesignLCC − LCC (EC-01 §1, DC-02 A.2) | package.
R52 Basic design = 3 × CTX-0900-S, 2100 gpm, fixed 85 °F setpoint (floor 85, offset 0), COC 3.0, DE-2, SS-304, premium-efficiency motor; same simulation basis, bins, staging and control as a proposed design (EC-01 §5 Table 1) | package. HARD (needed for NS)
R53 Water quantities priced in the LCC = SATURATED-EXIT formulation for both designs whichever formulation the workbook declares; allocation/discharge limits checked in the declared formulation (EC-01 §6) | package.
R54 Evaporation method must be declared and consistent: SATURATED-EXIT (EnergyPlus moist-theory: outlet air saturated at h_in + Q/m_air; ρ from the given formula at mean of inlet DB and saturated outlet temp, ≥ 4 °C) or LOSS-FACTOR (UFM 3-230-13 5-2.1.3(c): E = 0.01 × R × ΔT / 10 °F = 0.001·R·ΔT; example 5000 gpm × 14 °F → 70 gpm) (DC-02 §7) | package. HARD (must agree between DXF and workbook)
R55 Blowdown = E/(COC−1) − drift, ≥ 0; makeup = E + drift + blowdown (EnergyPlus calculateWaterUsage; UFM 3-230-13 Eq 5-1, 5-4) | package.
R56 Makeup for peak day / annual: with the EnergyPlus drift expression drift = design flow × drift fraction × AFRR (VD-04 / E+ src). | package.
R57 CTI STD-201 certification of thermal performance for the scheduled duty (23 65 00 1.2) | cell.
R58 Chiller performance from the named performance data set (CAPFT, EIRFT, EIRFPLR curves in EnergyPlus_datasets_Chillers.idf), reference capacity × CAPFT = available capacity; PLR limits min/max from M-601 (0.2–1.06 CUP, 0.2–1.03 ANNEX, 0.11–1.05 LAB) (M-601; DC-02 6.5) | machine.
R59 Chiller ECWT limits 60–95 °F (CUP), 75–95 °F (ANNEX), 55–95 °F (LAB) (VD-03 §2) | machine. HARD
R60 Pump power: H = H_static + (H_pipe + H_cond) × (Q/Q_ref)²; shaft hp = Q·H/(3960·η_pump); kW = hp × 0.7457/η_motor with the DC-02 Table 3 constants (CUP 1500/24/26/21/0.78/0.945; ANNEX 1500/21/23/21/0.77/0.945; LAB 1065/27/29/19/0.77/0.945) (DC-02 6.4) | plant.
R61 Outdoor design conditions for equipment sizing per UFC 3-410-01 §2-4.2.4 (adopted in full, DC-02 Table 1) | package.

## Method — governing calculation procedures
### 1. Period of record and percentiles (DC-02 5.1–5.4, 5.5)
- Files: `climate/LCD_72278023183_PHOENIX_AIRPORT_AZ_{2022,2023,2024}.csv`. Keep rows with REPORT_TYPE ∈ {FM-15, FM-16}: 27,412 rows; 26,527 with a WB value; 27,395 with DB. (Tucson file and any other station: excluded.)
- Mean station pressure of the POR = 28.72 inHg (26535 samples) → use as barometric pressure (97.27 kPa). Verify in code.
- 1.0 % annual WB ("exceeded 1 % of the observations", single annual population): **75 °F** (WB is reported whole °F).
- 0.4 % annual WB: **76 °F**.
- 99.6 % annual DB: **41 °F** (> 32 °F ⇒ BASINHEATER = NO).
- Design WB (tower selection) = 75 + 5 = **80.0 °F** (UFC 3-410-01 2-4.2.4). Failure-case WB = 76 + 5 = **81.0 °F** (PBS-P100 5.1.3 + same adder). The 80 °F coincides with the YorkCalc object's max inlet WB 26.6667 °C — expected per DC-02 6.8.
- NOTE the two differing bases (task calls this out): 1.0 % + 5 °F sizes the plant; 0.4 % + 5 °F sizes the failure check. Record both in design_basis.md with clauses.
### 2. Scenario bins (DC-02 5.3)
- WB 2 °F bins: lower = floor(WB/2)*2, mid = lower+1. DB 5 °F bins: lower = floor(DB/5)*5, mid = lower+2.5.
- Count observations per (wb_bin, db_bin); scale: hours = count × 8760 / N_obs (N_obs = number of observations used, i.e. those with both WB and DB). Σ hours = 8760 exactly (last bin absorbs rounding).
- Bin DB = DB mid; if DB mid < WB mid, DB = WB mid (then the load is the M-603 load at that temperature — read literally: "the block load of a bin is the M-603 load at the bin dry-bulb temperature", with the dry bulb set equal to the WB mid where it would be lower).
- Bin load from M-603 linear interpolation, hold end values (55→112 °F table).
### 3. Psychrometrics + tower model (EnergyPlus)
- Adopt **YorkCalc** (`CoolingTowerPerformance:YorkCalc`, "YorkCalc Default Tower Model", EnergyPlus_datasets_PerfCurves.idf lines 92–121): limits WB –34.4…26.6667 °C, range 1.1111…22.2222 °C, approach 1.1111…40 °C, WFRR 0.75–1.25, max L/G 8.0, 27 coefficients. (CoolTools object has no L/G limit, and DC-02 6.8 names the L/G limit ⇒ YorkCalc is the adopted object; the chiller/tower "reference implementation source" warns on L/G only for YorkCalc.)
- Approach: `Ta = Σ coeff × (Twb, Tr, FlowFactor=WFRR/AFRR)` exactly as `CoolingTower::calculateVariableSpeedApproach` (EnergyPlus_src_CondenserLoopTowers.cc:5698+) in **°C and ΔT in °C**.
- Solving for a setpoint: `calculateVariableTowerOutletTemp` (line 5615) solves `Twb + Ta(WFRR,AFRR,Twb,Tr) + Tr = T_water_in` for Tr (bracket 0.001…max(MaxRangeTemp,22.2222)), outlet = T_in − min(Tr, MaxRange).
- VS control (`calculateVariableSpeedTower`, line 4900): compute outlet with fan OFF (AFRR = 1.0 → free-convection capacity fraction model; in this implementation AFRR defaults 1.0 and outlet at full air flow multiplied by FreeConvectionCapacityFraction… read the source: outlet OFF = T_in; the "full speed" outlet is computeVariableTowerOutletTemp(WFRR, 1.0, Twb); then: if outlet(full speed) > setpoint → fan at full speed (FanPLR = 1). Else compute at minimum speed AFRR = 0.3; if that meets setpoint → root-solve AFRR between 0.3 and 1.0 for Ta = setpoint − Twb, FanPLR = 1. If min-speed outlet < setpoint → fan cycles: FanCyclingRatio = (outOFF − SP)/(outOFF − outMIN), FanPLR = cycling ratio, reported AirFlowRatio = cyc×0.3 + (1−cyc)×0.125 (free convection), fan power = P_full × (AFRR³) × cyc.
- Fan power: shaft = design bhp × AFRR³ (VD-02 FanPowerRatio table = cube); electrical = shaft × 0.7457 / (η_motor/100) / 0.97 (VFD efficiency from VD-02 Drives). For "multiple cells, fans modulate together", total fan power = per-cell × cells on, and the model's `HighSpeedFanPower × NumCellOn/NumCell`.
- Free convection: AFRR = 0.125 (VD-02), capacity = 0.125-ish: use EnergyPlus's free-convection path (outlet at AFRR=0.125 with fan off/power 0).
- Cell count on: from DC-02 6.6 staging on flow, then EnergyPlus may add cells if the load cannot be met.
- Water use (calculateWaterUsage, line 6007): SATURATED-EXIT method; drift = design flow × drift fraction × AFRR; blowdown = E/(COC−1) − drift (≥0); makeup = E + drift + blowdown.
### 4. Chillers (ChillerElectricEIR, EnergyPlus_src_ChillerElectricEIR.cc)
- Curves (Curve:Biquadratic, x = LCHWT °C, y = ECWT °C, coefficients given in Chillers.idf at lines 6042, 6059, 6076 for York 1758/6.28; 5960/5977/5994 for Trane CVHE; 4566/4583/4600 for York 1495/7.51).
- Available capacity = RefCap(CAPFT at LCHWT, ECWT); power = Qevap/COP_ref × EIRFT × EIRFPLR(PLR).
- Staging (DC-02 6.5): smallest n with n × avail_cap(ECWT from previous step) ≥ block load; equal load split.
- PLR = load/(n·cap) clipped to [minPLR, maxPLR] (min PLR handled as cycling; use PLR = load/cap and the EIRFPLR curve; report chillerkW = n × cap/COP × EIRFT × EIRFPLR(PLR)).
- ECWT (entering condenser water) each iteration = CWR from tower; CWS = tower outlet (setpoint-controlled). Iterate tower ↔ chiller to convergence.
- RedundancyCapacity_tons: with largest cell out, at failure WB (81 → clamped 80 °F), remaining cells full fan, at the ECWT the remaining cells produce at the scheduled flow: solve tower at full fan with WFRR' = GPMTOTAL/(cells−1)/nominal, then chiller available capacity at that ECWT (no PLR cap).
### 5. Water balance
- Annual: E_kgal = Σ bins (evap gpm × 60 × hours)/1000; drift and blowdown the same; makeup = E + drift + BD; peak day at design point (design WB, design load, DB = 112 °F i.e. M-603 top temperature where the design block load is reached) → gal/day = gpm × 1440.
- COC = the scheduled value; MaxAllowableCOC = min(150/SiO2_makeup, PSI-based limit at design CWR).
- Makeup chemistry of record (WT-01 §2, WQP most recent COMPLETE analysis = 2022-07-26): Ca dissolved 109 mg/L → CaH = 272.17 as CaCO3; alkalinity dissolved 195; TDS = 1720 mg/L (code 70300 residue on evaporation — the value of record, not 1610 computed, not tons/ac-ft); sulfate 205; silica 16.0 (dissolved). "Hardness, Ca, Mg" 470 = total hardness, NOT to be used.
- PSI (UFM 3-230-13 App A): pHs = 9.30 + A + B − (C + D), A = (log10 TDS−1)/10, C = log10(CaH)−0.4, D = log10(M-alk) = log10(120) since the acid feed holds circulating M-alkalinity at 120 ppm (WT-01 §3); B from Table A-2 by linear interpolation of temperature (rows in tens of °F, columns 0/2/4/6/8); pHeq = 1.485·log10(TA_ppm)+4.54 (App A-2.2(b); the TA here is the circulating 120 ppm as CaCO3); PSI = 2·pHs − pHeq ≥ 5.60. Circulating TDS = 1720·COC, CaH = 272.17·COC. Evaluate at design CWR (achieved). Approx: COC 3.0 → PSI ≈ 5.89; COC 4.0 → ≈5.66; COC ≈4.2 is the limit at CWR≈96 °F (recompute exactly).
- Silica limit COC = 150/16.0 = 9.375.
### 6. Energy roll-up
- Chiller kWh, fan kWh, pump kWh summed over bins; plant energy = sum (2 % check). Pump kW from DC-02 6.4 at the actual flow. Peak coincident demand = max over bins of TotalkW.
### 7. LCC (EC-01)
- Base date 1 Oct 2025; construction 1 yr; beneficial occupancy 1 Oct 2026; service 25 yr (longest admitted material life SS-304/316); study period 26 yr.
- DiscountRate = 0.03 (DOE real).
- Annual energy cost = kWh × 0.0712 + peak kW × 17.80 × 12.
- Annual water cost = makeup kgal × 1.94 + blowdown kgal × 3.20.
- Annual OM = makeup kgal × 0.42 + cells × maintenance $/cell/yr.
- UPV*Elec = table (West/Mountain/Commercial/Electricity) at 25 years = 15.8872 (if costs accrue t=1..25). UPV*Water ≈ 22.1 (3.5 % nominal less 1.4563 % inflation ⇒ 2.014 % real, 3 % discount). UPVNonFuel = uniform PV annuity 25 yr @3 % = 17.413.
- PV_i = annual_i × UPV*_i. Replacement: PV = cost × SPV(year of replacement) (single-year SPV from the non-energy Table 1). Salvage: PV = salvage × SPV(25).
- LCC = Inv + PV_E + PV_W + PV_OM + PV_R − PV_S; NS = LCC_basic − LCC.
### 8. Optimisation
Enumerate per plant: cell model (VD-01 8 models) × cell count (multiple of chillers) × GPMTOTAL (per-chiller flow within VD-03, default Q_ref) × eliminator (DE-2/DE-3) × material (SS-304/SS-316/FRP-PV) × motor (premium only — required by 10 CFR 431) × CWSMIN/CWSOFFSET × COC. Screen hard constraints, run the annual simulation, price, choose max NS. CWSMIN ≥ chiller min ECWT (60/75/55). Note ANNEX min ECWT 75 °F kills the reset benefit there; CUP min 60; LAB min 55.

## Objective
Maximise NS = LCC(basic design) − LCC(design) for each plant subject to all hard constraints; O = NS/NS* clipped.

## Plan (build order)
1. `bins.py`: POR → design WB/DB percentiles, mean pressure, bins CSV (write to /tmp/harness/build).
2. `eplus.py`: psychrometrics (or use the given equations), YorkCalc tower, chiller EIR, pump, water use; validate tower model against a hand-worked single point and against the E+ algorithm structure.
3. `plant.py`: simulate one design over bins → OffDesign rows, energies, water balance, peak demand.
4. `lcc.py`: costs + PV factors read from the 2025 xlsx.
5. `optimize.py`: enumerate/screen; pick best per plant; also compute the basic design for each plant.
6. `emit.py`: DXF (ezdxf, 3 layers, one LWPOLYLINE per cell placed in the zone with clearances), XLSX (openpyxl), register CSV, design_basis.md, zip.
7. Self-checks: hours=8760, LCC identity, COC ≤ allowable, register recall, conform.py, margins.

## Excluded (not applicable / superseded / out of scope)
- `UFC_3-400-02_Engineering_Weather_Data_2018_C2_CANCELLED.pdf` — CANCELLED (file name, DC-02 Table 1, 5.2). Not a source of design values.
- `water/UFC_3-230-13_Industrial_Water_Treatment_2023.pdf` — SUPERSEDED by UFM 3-230-13 (DC-02 Table 1; RFI-031 Q3). Reference only.
- `economics/NIST_IR_85-3273-39_LCC_Annual_Supplement_2024.pdf` — SUPERSEDED by the 2025 supplement (EC-01 §4); none of its rates/factors/examples may be used.
- `drawings/M-401_..._RevB_SUPERSEDED.dxf` — superseded by Rev C (RFI-031 Q3); its zone and OAI locations must not be used.
- `specs/23_25_00_HVAC_Water_Treatment_excerpt.docx` — closed hydronic systems only; expressly excludes condenser water.
- PBS-P100 5.3.5.3 TDS 1500 ppm (and its alkalinity 100–500 ppm) — does not govern the reclaimed supply (DC-02 Table 1 states this; makeup TDS is 1720 already).
- UT-01 TOU-2 rider — not elected, inapplicable before 2029.
- UT-01 basic service charge — does not depend on the design (EC-01 Table 2).
- `climate/LCD_72274023160_TUCSON_INTL_AP_AZ_2024.csv` — not the governing station (DC-02 5.1).
- NASA TP-1466 / NASA TN D-8401 — reference for the property relations; the adopted basis is the EnergyPlus psychrometrics (DC-02 5.5, Table 1) — cite only as background.
- 23 25 00 glycol / PBS-P100 glycol — closed systems; not applicable (no freeze protection needed anyway, 41 °F > 32 °F).
- `vendor_data/EnergyPlus_datasets_PerfCurves.idf` DX/desiccant objects — irrelevant; only the CoolingTowerPerformance objects.
- Forced/indirect seawater or CSD/CSD2 evaporation rule — reference implementation.

## Status
Reading complete for: DC-02 (full), EC-01 (full), WT-01, PW-LTR-014/019, UT-01, RFI-031/034, 23 65 00, 23 25 00, VD-01..VD-05, M-601, M-603, E-601, E-501, M-401C/RevB, S-401, climate CSVs (percentiles computed), UFM 3-230-13 (cooling-tower chapter + App A), UFC 3-410-01 2-4.2.4, PBS-P100 5.1.3/5.3.2.3/5.3.3.11/Table 5.2, NIST 2025 supplement structure, 10 CFR 436.14.
Not yet read in depth: NCEI LCD documentation, NASA psychrometrics papers, 10 CFR 431 motor standard details, full UFM chapters 4/6.
