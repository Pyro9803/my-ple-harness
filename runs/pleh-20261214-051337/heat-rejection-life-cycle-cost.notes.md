# ORIENT notes — Papago Federal Center condenser water heat rejection replacement

Project root: `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind`
Deliverable: `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`
(contains CT_SCHEDULE_CUP.dxf, CT_CALC_CUP.xlsx, CT_SCHEDULE_ANNEX.dxf, CT_CALC_ANNEX.xlsx,
CT_SCHEDULE_LAB.dxf, CT_CALC_LAB.xlsx, constraint_register.csv, design_basis.md)

Extracted text of every document is under `/tmp/harness/sources/` (one .txt per document; DOCX/XLSX
dumped with tables and sheets, PDF with page markers). DXF dumps are reproduced in these notes; the
originals are `drawings/*.dxf` (units feet, $INSUNITS=2).

## Documents and status (DC-02 §2 is the authority on status)

| Document | Status |
|---|---|
| `specs/DC-02_Mechanical_Design_Criteria_Memorandum_Rev3.docx` (DC-02, Rev 3, 14 Aug 2026) | **GOVERNS everything**; supersedes DC-02 Rev 2 |
| `specs/EC-01_Life_Cycle_Cost_Analysis_Criteria.docx` (EC-01 Rev 0) | Adopted — base date, basic design, cost data, study period, net savings |
| `standards/UFC_3-410-01_HVAC_Systems_2025_Change1.pdf` | Adopted in full — outdoor design conditions (2-4.2.4: +5 °F to 1.0 % WB for open towers), mechanical code amendments (908.5 automatic blowdown/chemical feed) |
| `standards/GSA_PBS-P100_Facilities_Standards_2024.pdf` | Adopted in full as agency facilities standard — plant configuration, redundancy (5.1.3: 0.4 % evaporation design WB), siting (Table 5.2: 25 ft to OAI), materials (5.3.3.11: no galvanized water contact), 5.3.2.3 (each chiller own cell, equalising lines + auto valves, VFD, min 4 ft roof-to-basin) |
| `water/UFM_3-230-13_Industrial_Water_Treatment_2026.pdf` | Adopted — water balance, COC, silica limit 150 ppm (Eq 5-8), PSI (Appendix A), evaporation rule of thumb (5-2.1.3c) |
| `water/UFC_3-230-13_Industrial_Water_Treatment_2023.pdf` | **SUPERSEDED** by UFM 3-230-13 — reference only, do not cite |
| `climate/UFC_3-400-02_Engineering_Weather_Data_2018_C2_CANCELLED.pdf` | **CANCELLED** — reference only, do not cite |
| `standards/10_CFR_Part_431_Motors_2024.pdf` | Applies — Subpart B motor nominal full-load efficiencies |
| `standards/10_CFR_Part_436_2024.pdf` | Adopted — LCC methodology (436.14, .16, .17, .18, .20) |
| `economics/NISTIR85-3273-40 - V2.xlsx` | Adopted (2025 Annual Supplement data release doi:10.18434/mds2-3848) — discount rate & UPV* factors |
| `economics/NIST_IR_85-3273-39_LCC_Annual_Supplement_2024.pdf` | **SUPERSEDED** by 2025 edition — reference only, no rates/factors/examples |
| `vendor_data/` EnergyPlus sources + `EnergyPlus_datasets_PerfCurves.idf` + `EnergyPlus_datasets_Chillers.idf` | Adopted simulation basis |
| `vendor_data/VD-01..VD-05` | Reviewed submittals: cells, fans/motors, chillers, eliminators, pricing/service life |
| `drawings/M-401_ROOF_MECHANICAL_PLAN_RevC.dxf` | **GOVERNS** roof equipment zones + OAI positions |
| `drawings/M-401_ROOF_MECHANICAL_PLAN_RevB_SUPERSEDED.dxf` | **SUPERSEDED** — do not use |
| `drawings/S-401_ROOF_FRAMING_PLAN_RevC.dxf` | Roof framing allowable superimposed loads |
| `drawings/E-501_ELECTRICAL_ONE_LINE_RevC.dxf` | MCC one-line |
| `schedules/M-601_CHILLER_SCHEDULE_RevC.xlsx` | Chiller reference capacity, limits, part-load ratios |
| `schedules/M-603_PLANT_LOAD_PROFILE.xlsx` | Block load vs outdoor DB |
| `schedules/E-601_PANEL_SCHEDULE_MCC-R_RevC.xlsx` | MCC spare capacities |
| `site/PW-LTR-014` + `site/PW-LTR-019` (Amendment 1) | Reclaimed water allocation/discharge/rates; ANNEX annual 13,300 → **12,600 kgal/yr** |
| `site/UT-01` | Electricity rate GS-L |
| `site/WT-01` | Water treatment programme, COC controlling limits, PSI ≥ 5.60, costs |
| `correspondence/RFI-031` | Weather basis split + reset policy + supersessions |
| `correspondence/RFI-034` | Three 7.5 hp exhaust fans added to MCC-R3 retained load |
| `specs/23_65_00_Cooling_Towers_ProjectSpec.docx` | Cooling tower spec (drift ≤0.002 %, sound ≤102 dBA, materials, equalising, clearances) |
| `specs/23_25_00_HVAC_Water_Treatment_excerpt.docx` | Closed hydronic systems only — NOT applicable to condenser water (explicitly excluded) |
| `climate/LCD_72274023160_TUCSON_INTL_AP_AZ_2024.csv` | Other station — not part of POR |
| `climate/LCD_72278023183_PHOENIX_AIRPORT_AZ_2022/2023/2024.csv` | Governing POR (3 complete calendar years, FM-15 + FM-16 only) |
| `standards/NASA_TN_D-8401`, `NASA_TP_1466_WETAIR` | Psychrometric references, not adopted basis (EnergyPlus governs) |
| `water/WQP_USGS-332255112182101_results.csv` | Supply analysis of record (WT-01 §2) |

## Deliverables

`output/submission.zip`, flat archive with 8 files:

1. **CT_SCHEDULE_P.dxf** (P = CUP, ANNEX, LAB) — plan units feet, coordinates of M-401 Rev C.
   * Layer **M-CTWR-SCHD**: one TEXT/MTEXT per scheduled field, text `"<TAG> <KEY> <VALUE>"`.
     Cell tags `CT-1`…`CT-n` (one complete identical set per installed cell), keys:
     `MODEL, GPM, FANHP, MOTOREFF, MOTORPOLES, MOTORENCL, ELIMINATOR, DRIFT, MATERIAL, OPWEIGHT, SOUNDLW`.
     Plant tag `PLANT`, keys: `CELLS, GPMTOTAL, WBDESIGN, CWSDESIGN, RANGEDESIGN, APPROACHDESIGN,
     CWSMIN, CWSOFFSET, COC, BASINCLR, EVAPMETHOD, BASINHEATER, BLOWDOWNCTRL, EQUALIZING`.
     Values plain numbers or listed keywords (no units in value).
   * Layer **M-CTWR-PLAN**: exactly one closed LWPOLYLINE per installed cell = rectangular outline of
     that cell's support frame, at the cell's actual roof position in M-401 coordinates (CUP zone
     x 8..82, y 8..52; ANNEX x 10..84, y 210..254; LAB x 12..86, y 412..458).
   * Layer **G-TBLK**: title block, must carry the sheet revision (e.g. "REVISION C ...").
2. **CT_CALC_P.xlsx** — five sheets exactly named `DesignPoint`, `OffDesign`, `WaterBalance`, `Energy`,
   `LifeCycleCost`.
   * DesignPoint keys: `DesignWetBulb_F, DesignLoad_tons, HeatRejection_BTUH, CWFlow_gpm, Range_F,
     Approach_F, CWS_F, CWR_F, WaterFlowRatio, CellsInService, RedundancyWetBulb_F,
     RedundancyCapacity_tons, DryBulb996_F` (two-column key/value, numbers).
   * OffDesign table header + ≥40 rows, all year, columns `WetBulb_F, DryBulb_F, Hours, Load_tons,
     ChillersOn, CellsOn, CWFlow_gpm, AirFlowRatio, FanPLR, Range_F, CWS_F, CWR_F, ChillerkW, FankW,
     PumpkW, TotalkW, Makeup_gpm`; Hours sum = 8760.
   * WaterBalance keys: `EvaporationMethod` (saturated-exit or loss-factor, must equal DXF
     EVAPMETHOD), `AnnualEvaporation_kgal, AnnualDrift_kgal, AnnualBlowdown_kgal,
     AnnualMakeup_kgal, PeakDayMakeup_gal, CyclesOfConcentration, MaxAllowableCOC, ScalingIndexAtCWR`.
   * Energy keys: `AnnualChillerEnergy_kWh, AnnualFanEnergy_kWh, AnnualPumpEnergy_kWh,
     AnnualPlantEnergy_kWh, PeakCoincidentDemand_kW, MCCSpareCapacity_kW`.
   * LifeCycleCost keys: `DiscountRate, StudyPeriod_yr, ConstructionPeriod_yr, UPVStarElectricity,
     UPVStarWater, UPVNonFuel, Investment_USD, AnnualEnergyCost_USD, AnnualWaterCost_USD,
     AnnualOMCost_USD, PVEnergy_USD, PVWater_USD, PVOM_USD, PVReplacement_USD, PVSalvage_USD,
     LCC_USD, BasicDesignLCC_USD, NetSavings_USD`.
3. **constraint_register.csv** — header `id, document, clause, requirement, value, items_bound`; every
   applied requirement, real project document + clause; no rows whose authority is superseded /
   cancelled / non-adopted.
4. **design_basis.md** — prose plus exactly one
   `GOVERNING CONSTRAINT <plant>: <name> (relative margin <value>)` per plant (name exactly one of
   `water allocation | electrical capacity | roof area | structural capacity | condenser flow limit |
   tower capability`) and exactly three lines
   `CONFLICT <n>: ADOPTED <document> <clause> | SET ASIDE <document> <clause>`.

## Grading (from task.md — quoted/condensed)

* Per plant 28 constraint families; score = 0.4·p + 0.6·[h=1]·O, p = fraction of 28 families passing,
  h = fraction of 15 hard families passing; family counts only when plant passes it **and** register
  carries the hard requirements that govern it. Hard failure withholds objective credit.
* Objective O = NS / NS* clipped to [0,1]; NS = net savings vs EC-01 basic design; NS* = best compliant
  design known to grader. No net savings ⇒ no objective credit. NS more than 1 % short of NS* fails the
  NS hard family.
* Tolerances: annual plant energy, peak demand, annual makeup, other water balance within 10 %
  (annual drift within 30 % or 1,000 gal); heat rejection and range within 5 %; design load and CW flow
  within 1 %; MCC spare within 1 %; design WB within 0.3 °F; redundancy WB and 99.6 % DB within 1 °F;
  cells in service exact; supply temp and approach between achieved and scheduled, ± max(0.8 °F, 10 %);
  water flow rate ratio within 0.03; redundancy capacity within 6 % (≥20 tons); component energies sum
  within 2 %; OffDesign hours sum within 2 % of 8760; top-3-hours bins total kW within 10 % and CWS
  within max(0.8 °F, 10 % of approach).
* LCC sheet: discount rate ±0.0001; periods exact; UPV* electricity & non-fuel ±0.5 %, water ±1 %;
  investment ±1 %; annual costs & PV energy/water/OM ±10 %; replacement & salvage PV ±5 % or $5,000;
  LCC ±5 %; basic LCC ±3 %; net savings ± max(25 % NS, 1 % basic LCC); LCC = investment + PVs − salvage
  and NS = basic LCC − LCC each within 1 %.
* Register: ≥70 % of hard requirements present (matched document+clause); a hard requirement missing
  fails every family it governs; one row citing a superseded/cancelled document as authority fails the
  register family.
* `GOVERNING CONSTRAINT`: margin accepted within 0.004 of margin recomputed from the workbook's own
  peak demand / annual makeup / design supply temp (each must be within its tolerance, else replaced by
  recomputed value); name accepted when smallest margin, tie 0.004.
* Only cell count, cell model, total CW flow, two setpoints and COC are indispensable.

## Requirements (matrix — one value per line, source clause)

Format: R# | requirement | value | units | source (document + clause) | applies to | HARD?

R1 | Design outdoor wet-bulb = 1.0 % annual POR WB + 5 °F | 80.0 | °F | DC-02 §5.2 + UFC 3-410-01 2-4.2.4 | all plants | HARD
R2 | Failure-case wet-bulb = 0.4 % evaporation design WB + 5 °F | 81.0 | °F | DC-02 §5.2/§6.3 + GSA PBS-P100 5.1.3 + UFC 3-410-01 2-4.2.4 | all plants | HARD
R3 | 99.6 % annual dry-bulb from POR | 41.0 | °F | DC-02 §5.4 | all plants | —
R4 | Basin heater/heat trace only if 99.6 % DB ≤ 32 °F ⇒ not required | NO | — | DC-02 §5.4 + 23 65 00 2.4 | all plants | —
R5 | Barometric pressure = mean station pressure of POR | 28.722 inHg = 97,265 | Pa | DC-02 §5.5 | all plants | —
R6 | Heat rejection = 500 × gpm × range; water 8.33 lb/gal, 1.0 BTU/lb·°F | 500 | BTU/h per gpm·°F | DC-02 §5.5 | all plants | —
R7 | All cells one model/size with identical fan, motor, eliminator, material | identical | — | DC-02 §6.1 | each plant | HARD (cell matching)
R8 | Cell count whole multiple of chiller count | CUP/ANNEX ×2, LAB ×3 | — | DC-02 §6.1 | each plant | HARD (cell matching)
R9 | Every tower fan motor driven by VFD | YES | — | DC-02 §6.1; PBS-P100 5.3.2.3; 23 65 00 2.5 | each cell | HARD (fan power/speed)
R10 | Scheduled design flow with every chiller running | 3000 / 3000 / 3195 | gpm | DC-02 §6.2 + pump table Q_ref 1500/1500/1065 | CUP/ANNEX/LAB | HARD (flow limits)
R11 | Flow with n chillers running = n/N of scheduled design flow | n/N | — | DC-02 §6.2 | all plants | HARD
R12 | Per-chiller condenser flow limits | 750–1800 (CUP, ANNEX); 532–1278 (LAB) | gpm | VD-03 §1/§3 | each chiller | HARD (condenser flow limit)
R13 | Per-cell water flow limits | model row min/max (600:300–720; 900:450–1080; 1350:675–1620; 1800:900–2160) | gpm | VD-01 §2/§3 | each cell | HARD (cell flow limit)
R14 | Redundancy: design block load met with largest single cell out, at failure WB 81 °F, remaining cells full fan, ECWT ≤ 95 °F | 820/880/1070 | tons | DC-02 §6.3; PBS-P100 5.1.3 | each plant | HARD (redundancy)
R15 | Redundancy: remaining-cell flow within VD-01 max and WFRR ≤ 1.25 (and ≥ 0.75) | see R13/R22 | gpm / – | DC-02 §6.3/§6.8 | each plant | HARD (redundancy)
R16 | Pump head H = H_static + (H_pipe+H_cond)(Q/Q_ref)²; shaft hp = QH/(3960 η_p); input kW = hp×0.7457/η_m | CUP 1500/24/26/21/0.78/0.945; ANNEX 1500/21/23/21/0.77/0.945; LAB 1065/27/29/19/0.77/0.945 | gpm/ft/– | DC-02 §6.4 table | each plant | HARD (pump power part of fan/energy)
R17 | Chiller staging: smallest n with RefCap×CAPFT(Tchw,ECWT) ≥ block load; equal load split | rule | — | DC-02 §6.5 | each plant | HARD (condenser temp limits)
R18 | Max PLR not used as available capacity; it is a separate ceiling (CUP 1.06, ANNEX 1.03, LAB 1.05) | 1.06/1.03/1.05 | — | DC-02 §6.5; M-601 | each chiller | —
R19 | Cell staging: isolate until per-cell flow ≥ max(VD-01 min, 0.75×nominal flow) | effective min | gpm | DC-02 §6.6 | each plant | HARD (flow limits)
R20 | CWS setpoint = max(CWSMIN, WB + CWSOFFSET, chiller min ECWT 60/75/55) | rule | °F | DC-02 §6.7 + RFI-031 Q2 + VD-03 §2 | each plant | HARD (condenser temp limits)
R21 | Fan control: full speed / free convection / min-speed cycling / bypass holds setpoint | rule | — | DC-02 §6.7 | each plant | HARD (fan power/speed)
R22 | WFRR within performance object limits | 0.75–1.25 | – | DC-02 §6.8 + PerfCurves YorkCalc | each cell, every bin | HARD (validity envelope)
R23 | Range/approach limits of performance object | range 2–40 °F, approach 2–72 °F (1.1111–22.2222 °C, 1.1111–40 °C) | °F | DC-02 §6.8 + PerfCurves YorkCalc | each bin | HARD (validity envelope)
R24 | Liquid-to-gas ratio limit | ≤ 8.0 | – | DC-02 §6.8 + PerfCurves YorkCalc | each bin | HARD (validity envelope)
R25 | Inlet WB clamped to object max | 26.6667 °C = 80 °F | °F | DC-02 §6.8 | all bins | HARD (validity envelope)
R26 | Design point: at 80 °F WB + design load + all chillers at scheduled flow + cells full fan, CWS ≤ CWSDESIGN and chillers carry load | 820/880/1070 | tons | DC-02 §6.9 | each plant | HARD (tower capability)
R27 | Peak coincident demand = max over scenario bins of chiller+fan+pump kW ≤ MCC spare | CUP 528, ANNEX 590, LAB 641.1 | kW | DC-02 §6.10; E-601; RFI-034 | each plant | HARD (electrical capacity)
R28 | LAB MCC-R3 retained load includes 3 × 7.5 hp TEFC 4-pole 91.7 % motors via 0.97 VFD, continuous | 18.87 | kW | RFI-034 Q1 | MCC-R3 | HARD (electrical capacity)
R29 | Evaporation formulation declared and used consistently | SATURATED-EXIT (chosen) | — | DC-02 §7 | all plants | HARD (water balance)
R30 | Drift ≤ 0.002 % of design circulating flow | 0.002 (DE-2) | % | 23 65 00 §2.3; VD-04 §1 | each cell | HARD (drift)
R31 | Sound power at full speed ≤ 102 | 102 | dBA | 23 65 00 §2.6 | each cell | HARD (sound)
R32 | No galvanized steel on water contact surfaces | SS-304 / SS-316 / FRP-PV only | — | GSA PBS-P100 5.3.3.11; 23 65 00 §2.2 | each cell | HARD (materials)
R33 | Minimum clearance roof top to underside of basin | 4 | ft | GSA PBS-P100 5.3.2.3 | each cell | HARD (siting/clearances)
R34 | Air inlet clearance on every face, between cells, to obstruction/zone boundary | 6.0 (600/900/1800), 7.0 (1350) | ft | VD-01 §2/§7; 23 65 00 §3.1 | each cell | HARD (siting/clearances)
R35 | Separation cooling tower to outdoor air intakes | 25 | ft | GSA PBS-P100 Table 5.2 | each cell vs OAI | HARD (siting/clearances)
R36 | Equipment within M-401 Rev C equipment zone | CUP x8–82,y8–52 (74×44); ANNEX x10–84,y210–254 (74×44); LAB x12–86,y412–458 (74×46) | ft | M-401 Rev C | each cell | HARD (siting/clearances)
R37 | Support frame entirely within one framing zone; superimposed load = operating weight / frame plan area ≤ allowable | CUP 126/120 psf; ANNEX 128/124 psf; LAB 126/118 psf | psf | S-401 Rev C notes 2–3 | each cell | HARD (roof framing)
R38 | Equalising lines between basins + automatic isolation on each cell supply | YES | — | PBS-P100 5.3.2.3; 23 65 00 §2.7; DC-02 A.1 | each plant | HARD (plant config)
R39 | Automatic blowdown + chemical feed | YES | — | UFC 3-410-01 §908.5; WT-01 §3; 23 65 00 §2.4 | each plant | HARD (blowdown controls)
R40 | COC ≤ lowest allowable cycles from treatment programme for scale-forming salts not addressed (silica) and from PSI ≥ 5.60 | computed (≤ min(150/SiO2_makeup, PSI=5.60)) | – | WT-01 §4; UFM 5-3.2.5 Eq 5-8; UFM Appendix A | each plant | HARD (cycles of concentration)
R41 | Annual reclaimed-water allocation | CUP 10,300; ANNEX 12,600; LAB 17,400 | 1,000 gal/yr | PW-LTR-014 §1 + PW-LTR-019 §1 | each plant | HARD (water allocation)
R42 | Peak-day allocation | CUP 58,000; ANNEX 62,000; LAB 80,000 | gal/day | PW-LTR-014 §1/§2 | each plant | HARD (water allocation)
R43 | Blowdown discharge daily limit | CUP 14,500; ANNEX 15,800; LAB 20,800 | gal/day | PW-LTR-014 §1/§3 | each plant | HARD (water allocation)
R44 | Motor nominal full-load efficiency must be a VD-02 offering AND comply with 10 CFR 431 Subpart B (premium only) | 15 hp 91.7; 20 hp 91.7; 30 hp 93.6; 40 hp 94.1; 60 hp 94.5 | % | 10 CFR 431 Subpart B Table 1; VD-02 MotorData; 23 65 00 §2.5 | each cell | HARD (motor efficiency)
R45 | Fan motor not above nameplate hp; gear reducer SF not fan power | rule | hp | VD-02 Drives; 23 65 00 §2.5 | each cell | HARD (fan power/speed)
R46 | Condenser water entering temperature limits | CUP 60–95; ANNEX 75–95; LAB 55–95 | °F | VD-03 §1/§2 | each chiller | HARD (condenser temperature limits)
R47 | Chiller performance from ElectricEIR curves (RefCap, RefCOP, CAPFT/EIRFT/EIRFPLR) | data set | — | DC-02 §2; M-601; Chillers.idf | each chiller | HARD
R48 | Tower performance from YorkCalc variable-speed object | coefficients C1–C27 | — | DC-02 §2/§6.8; PerfCurves.idf; CondenserLoopTowers.cc | each cell | HARD
R49 | Fan power = high-speed fan power × cube(air flow ratio) (FanPowerRatio table) | ratio³ | — | VD-02 FanPowerRatio; CondenserLoopTowers.cc | each cell | HARD (fan power/speed)
R50 | Minimum controllable air flow ratio 0.30; free-convection air flow ratio 0.125 | 0.30 / 0.125 | – | VD-02 FanData | each cell | HARD (fan power/speed)
R51 | Study period = 1 yr construction + 25 yr service (longest alternative life, ≤40 yr from beneficial use) | 26 (ConstructionPeriod 1) | yr | EC-01 §3/§7; 10 CFR 436.14(d)(2)(i); VD-05 ServiceLife | all plants | —
R52 | Real discount rate (DOE FEMP floor) | 0.03 | fraction | NIST 2025 DiscountRateMemo; 10 CFR 436.14(a) | all plants | —
R53 | UPV* electricity: DOE, West/Mountain, Commercial, Electricity, 30-yr table factor at 26 yr minus 1-yr delay | compute from UPV-DOE sheet (year 26 − year 1) | – | EC-01 §4; NISTIR85-3273-40 UPV-DOE | all plants | —
R54 | UPV* water: real escalation = 1.035/1.015 − 1 = 0.0197044, 3 % real discount, 26 yr − 1 yr delay | compute | – | EC-01 §4/§6; PW-LTR-014 §5; NIST implied inflation 1.5 % | all plants | —
R55 | UPV non-fuel = non-energy UPV(26) − UPV(1) at 3 % | compute | – | EC-01 §4; NISTIR85-3273-40 Indices-Non-Energy | all plants | —
R56 | Electricity: $0.0712/kWh all kWh + $17.80/kW-month × 12 months on peak coincident demand | rates | $ | UT-01 §1/§2; EC-01 §6 | all plants | —
R57 | Reclaimed water $1.94/kgal makeup + sewer $3.20/kgal blowdown (1 Oct 2025) | rates | $/kgal | PW-LTR-014 §5 | all plants | —
R58 | Treatment $0.42/kgal makeup; routine maintenance per cell/yr by material (G-235 4100, SS-304/316 3200, FRP-PV 3600) | rates | $ | WT-01 §6; VD-05 ServiceLife | all plants | —
R59 | Investment = cell base price + material adder + eliminator + premium motor + 0.85 $/lb × operating weight + 14,000 $/cell connection + 60,000 $/plant controls | rule | $ | VD-05 BudgetPricing/Options/Installation; EC-01 §6 | each plant | —
R60 | Replacement at end of service life at installed price of one cell (base+options+rigging+connection); controls not replaced; salvage straight-line unexpired fraction | rule | $ | EC-01 §7; VD-05 ServiceLife | each plant | —
R61 | LCC = Investment + PVEnergy + PVWater + PVOM + PVReplacement − PVSalvage; NS = BasicLCC − LCC | formula | $ | EC-01 §1/§8; DC-02 A.2 | each plant | HARD (LCC report)
R62 | Basic design: 3 × CTX-0900-S, 2100 gpm, fixed 85 °F (floor 85, offset 0), COC 3.0, DE-2, SS-304, premium motor | fixed | — | EC-01 §5 table | each plant | HARD (economic basis)
R63 | Highest life-cycle net savings objective | max NS | $ | DC-02 §4; EC-01 §1; 10 CFR 436.18(e)/436.20 | each plant | HARD (NS)
R64 | Psychrometrics per EnergyPlus reference implementation at POR mean station pressure | functions | — | DC-02 §5.5 | all plants | —
R65 | Scenario bins: 2 °F WB × 5 °F DB, bin mid-points, counts scaled to 8760 h/yr, DB ≥ WB, load from M-603 at bin DB | rule | — | DC-02 §5.3 | all plants | HARD
R66 | Register columns id, document, clause, requirement, value, items_bound; no superseded/cancelled authority | format | — | task.md + DC-02 §8 | package | HARD (register)
R67 | Design basis: weather basis + clause, evaporation formulation, 3 conflicts, 3 governing constraints | format | — | DC-02 §9/§9.1 | package | HARD (design basis)

### Conflict resolutions (DC-02 §9.1; must be stated in design_basis.md)

* CONFLICT 1: outdoor design condition for **cooling tower selection**. GSA PBS-P100 §5.1.3/§5.3.2.3
  points at the 0.4 % evaporation design wet bulb (robustness basis); UFC 3-410-01 2-4.2.4 and DC-02
  §5.2 name the 1.0 % annual wet bulb + 5 °F. DC-02 §2/§5.2 allocates: 1.0 % + 5 °F governs tower
  selection; 0.4 % + 5 °F only for the failure/redundancy case (RFI-031 Response 1).
  → `CONFLICT 1: ADOPTED UFC 3-410-01 2-4.2.4 | SET ASIDE GSA PBS-P100 5.3.2.3` (or 5.1.3; the
  "HVAC design criteria paragraph" naming tower selection — choose the one the grader expects; PBS-P100
  §5.3.2.3 is the cooling towers paragraph but does not state a WB basis; §5.1.3 is the one with 0.4 %
  evaporation design WB. The memorandum: "The adopted agency facilities standard names one basis for
  tower selection in its HVAC design criteria paragraph" → likely PBS-P100 5.1.3 "calculating performance
  at 0.4% ... (for evaporative machines) at the 0.4% evaporation design wet bulb". Use clause 5.1.3.)
* CONFLICT 2: water treatment edition. → `CONFLICT 2: ADOPTED UFM 3-230-13 (5 February 2026) | SET ASIDE
  UFC 3-230-13 (2023)`.
* CONFLICT 3: roof mechanical plan revision. → `CONFLICT 3: ADOPTED M-401 Revision C | SET ASIDE M-401
  Revision B`.

### Key extracted data

**M-401 Rev C (governing) equipment zones / OAI (ft):**
* CUP zone x 8–82, y 8–52 (74 × 44 = 3,256 ft²); OAI-CUP-1 (108,10), OAI-CUP-2 (108,50).
* ANNEX zone x 10–84, y 210–254 (74 × 44 = 3,256 ft²); OAI-ANNEX-1 (110,212), OAI-ANNEX-2 (110,252).
* LAB zone x 12–86, y 412–458 (74 × 46 = 3,404 ft²); OAI-LAB-1 (112,414), OAI-LAB-2 (112,456).
* Title block revision C (2026-07-31), plan units feet. Rev B is superseded (do not use: bigger zones).

**S-401 Rev C framing zones (ft, psf):**
* CUP: S1 x 0–46, y 0–60, 126 psf; S2 x 46–110, y 0–60, 120 psf.
* ANNEX: S1 x 0–44, y 200–262, 128 psf; S2 x 44–112, y 200–262, 124 psf.
* LAB: S1 x 0–74, y 400–466, 126 psf; S2 x 74–118, y 400–466, 118 psf.
* Superimposed load = operating weight / support frame plan area.

**E-601 MCC spare:** CUP (MCC-R1) 528 kW; ANNEX (MCC-R2) 590 kW; LAB (MCC-R3) 660 kW less
RFI-034 3 × 7.5 hp × 0.7457 / (0.917 × 0.97) = 6.290 kW each = 18.87 kW → 641.13 kW.

**M-601 chillers:** CUP 2 × CH-A York YT 1758kW/6.28COP/Vanes, ref cap 500 tons each, LCHWT 44 °F,
rated ECWT 85 °F, rated condenser flow 1500 gpm, min PLR 0.2, max PLR 1.06. ANNEX 2 × CH-B Trane CVHE
1758kW/5.96COP/Vanes, 500 tons, 44 °F, 1500 gpm, min PLR 0.2, max PLR 1.03. LAB 3 × CH-C York YT
1495kW/7.51COP/VSD, 425 tons, 45 °F, 1065 gpm, min PLR 0.11, max PLR 1.05.
Reference conditions in the IDF: York/Trane 1758 kW & 500 tons, 6.67 °C LCHWT, 29.44 °C ECWT; LAB 1495
kW & 425 tons, 7.22 °C LCHWT, 23.89 °C ECWT.

**M-603 block loads (tons vs outdoor DB °F, linear interpolation, hold ends):**
* CUP: 55→190, 70→300, 85→500, 95→650, 105→780, 112→830; design 820 @ 44 °F CHW.
* ANNEX: 55→560, 70→610, 85→700, 95→780, 105→850, 112→890; design 880 @ 44 °F.
* LAB: 55→520, 70→650, 85→830, 95→950, 105→1040, 112→1090; design 1070 @ 45 °F.

**VD-01 cells (one cell):**
| model | nom gpm | min gpm | max gpm | fan hp | fan shaft bhp | design cfm | plan ft | op wt lb | air inlet clr ft | sound dBA |
|CTX-0600-S|600|300|720|20|18.4|78,000|10×20|23,400|6.0|94|
|CTX-0600-H|600|300|720|15|13.2|90,000|10×26|32,300|6.0|91|
|CTX-0900-S|900|450|1080|30|27.6|117,000|12×24|33,600|6.0|97|
|CTX-0900-H|900|450|1080|20|18.4|135,000|12×32|47,600|6.0|93|
|CTX-1350-S|1350|675|1620|40|37.5|175,500|14×28|46,900|7.0|100|
|CTX-1350-H|1350|675|1620|30|27.6|202,500|14×38|66,000|7.0|96|
|CTX-1800-S|1800|900|2160|60|55.2|234,000|16×32|61,400|8.0|103|
|CTX-1800-H|1800|900|2160|40|36.8|270,000|16×44|87,300|8.0|99|
(-H has identical thermal capability at same WFRR/air ratio, larger plan area and weight, lower fan power;
CTX-1800-S sound 103 > 102 fails the sound spec.)

**VD-02 motors:** premium/economy (hp, poles, encl, eff%): 15/6/TEFC 91.7/89.5; 20 91.7/89.5; 30 93.6/91.0;
40 94.1/92.4; 60 94.5/93.0. FanPowerRatio = air ratio³. Drive efficiency 0.97, min controllable speed 30 %,
free-convection air flow ratio 0.125.

**VD-04 eliminators:** DE-1 0.005 % (std), DE-2 0.002 % (+$2,100/cell), DE-3 0.0005 % (+$5,400/cell).
Spec max drift 0.002 ⇒ DE-2 minimum; DE-3 optional.

**VD-05 pricing (USD):** base per cell CTX-0600-S 118,000; -H 146,000; 0900-S 152,000; -H 189,000;
1350-S 204,000; -H 251,000; 1800-S 262,000; -H 322,000. Material adder fraction: G-235 0, SS-304 0.22,
SS-316 0.31, FRP-PV 0.12. DE-2 +2,100, DE-3 +5,400. Premium motor adder per cell: 0600-S 1,600; 0600-H
1,400; 0900-S 1,900; 0900-H 1,600; 1350-S 2,300; 1350-H 1,900; 1800-S 2,900; 1800-H 2,300.
Rigging 0.85 $/lb operating weight; connection 14,000 $/cell; plant controls 60,000 $/plant.
ServiceLife: G-235 15 yr / 4,100 $/cell·yr; SS-304 25 / 3,200; SS-316 25 / 3,200; FRP-PV 20 / 3,600.

**PW-LTR-014 + 019:** CUP annual 10,300 kgal, peak day 58,000 gal, blowdown 14,500 gal/day; ANNEX
annual **12,600** kgal (amended from 13,300), peak day 62,000, blowdown 15,800; LAB annual 17,400,
peak day 80,000, blowdown 20,800. Rates $1.94/kgal makeup, $3.20/kgal blowdown, forecast +3.5 %/yr.

**WT-01 / WQP analysis of record (2022-07-26, complete):** Ca dissolved 109 mg/L → Ca hardness
109 × 2.497 = 272.17 mg/L as CaCO3; alkalinity dissolved 195 (makeup), circulating held at 120 mg/L as
CaCO3 by acid; TDS = 1,720 mg/L (residue on evaporation, USGS 70300 — the value of record); sulfate 205;
silica dissolved 16.0 mg/L as SiO2. Silica COC limit = 150/16 = 9.375. PSI = 2·pHs − pHeq with
pHs = 9.30 + A + B − (C + D), A = (log10 TDS − 1)/10, C = log10(Ca hardness) − 0.4, D = log10(alkalinity),
B = temperature factor (interpolate UFM Table A-2), pHeq = 1.485·log10(TA) + 4.54; PSI ≥ 5.60 required;
evaluate at design CWR with TDS×COC, Ca×COC, TA = 120.

**Climate (computed):** POR = Phoenix airport 2022+2023+2024, FM-15 + FM-16 only, 27,412 rows,
26,527 with both DB and WB (885 FM-15 rows missing WB but with DP — computing WB from DP may be better;
recheck). Mean station pressure 28.722 inHg = 97,265 Pa. 1.0 % annual WB = **75.0 °F** (design 80.0 °F
after +5). 0.4 % evaporation WB = **76.0 °F** (failure 81.0 °F after +5). 99.6 % annual DB = **41.0 °F**
(> 32 ⇒ no basin heater). Bin: 2 °F WB × 5 °F DB, mid-points, counts scaled to 8760 h.

**NIST 2025 data:** DOE real discount rate 0.03 (floor), nominal 0.045, implied inflation 0.015.
UPV-DOE electricity West/Mountain/Commercial year 1 = 0.970873786, year 26 = 15.887232589 (0-based col
index 25 in row of years 1..44). Year 30 = 17.854910713. Non-energy UPV table: DOE 3 % column.

**EnergyPlus tower model (YorkCalc, from PerfCurves.idf):**
limits: WB −34.4…26.6667 °C; range 1.1111…22.2222 °C; approach 1.1111…40 °C; WFRR 0.75…1.25;
maximum L/G 8.0. Coefficients C1..C27:
[-0.359741205, -0.055053608, 0.0023850432, 0.173926877, -0.0248473764, 0.00048430224,
 -0.005589849456, 0.0005770079712, -0.00001342427256, 2.84765801111111, -0.121765149, 0.0014599242,
 1.680428651, -0.0166920786, -0.0007190532, -0.025485194448, 0.0000487491696, 0.00002719234152,
 -0.0653766255555556, -0.002278167, 0.0002500254, -0.0910565458, 0.00318176316, 0.000038621772,
 -0.0034285382352, 0.00000856589904, -0.000001516821552]
Approach = C1 + C2·Twb + C3·Twb² + C4·Tr + C5·Twb·Tr + C6·Twb²·Tr + C7·Tr² + C8·Twb·Tr² +
C9·Twb²·Tr² + C10·FF + C11·Twb·FF + C12·Twb²·FF + C13·Tr·FF + C14·Twb·Tr·FF + C15·Twb²·Tr·FF +
C16·Tr²·FF + C17·Twb·Tr²·FF + C18·Twb²·Tr²·FF + C19·FF² + C20·Twb·FF² + C21·Twb²·FF² + C22·Tr·FF² +
C23·Twb·Tr·FF² + C24·Twb²·Tr·FF² + C25·Tr²·FF² + C26·Twb·Tr²·FF² + C27·Twb²·Tr²·FF²,
where FF = WFRR / airFlowRatio; Twb °C, Tr (°C) = range; output approach °C.
(Confirmed from `EnergyPlus_src_CondenserLoopTowers.cc` `calculateVariableSpeedApproach`.)
Fan power = HighSpeedFanPower × FanPowerRatio(airRatio) × cellsOn/cells; FanPowerRatio = airRatio³.
Free convection: airFlowRatio = 0.125, Outlet = inlet − 0.125·(inlet − OutletAtFullAir).
Tower water use (SATURATED-EXIT, `calculateWaterUsage`): air mass flow = airRatio × design cfm × air
density × cellsOn/cells; inlet enthalpy = saturated air enthalpy at inlet WB; outlet H = inlet H +
Qactual/air mass flow; outlet T = Tsat(H); outlet W = Wsat(T,H); specific humidity mass basis W/(1+W);
Tavg = (inlet DB + outlet T)/2; rho water at max(Tavg, 4 °C) by the formula in DC-02 §7; EvapVdot =
air mass flow × ΔW / rho. Drift = design water flow × cellsOn/cells × drift fraction × airRatio.
Blowdown = Evap/(COC−1) − Drift (≥0); Makeup = Evap + Drift + Blowdown.

**EnergyPlus chiller model:** Capacity = RefCap × CAPFT(Tchw,LCHWT, ECWT); PLR = load/n / capacity;
EIR = (1/RefCOP) × EIRFT × EIRFPLR(PLR); Power = capacity × EIR × PLR = load × EIR (in W when capacity in
W and load in W). Curves (x = leaving CHW °F? NO — x,y in °C in IDF): CAPFT/EIRFT x = leaving chilled
water °C (CUP 44 °F = 6.667 °C; LAB 45 °F = 7.222 °C), y = entering condenser water °C.
York 1758: CAPFT [0.7079149, -0.002006276, -0.002596043, 0.03005922, -0.001056423, 0.002045705],
x 4.44–8.89, y 15.56–35; EIRFT [0.5605391, -0.01377994, 0.00006569542, 0.01321951, 0.0002686074,
-0.0005011451]; EIRFPLR [0.1861223, 0.5482049, 0.2647377], x 0.20–1.06.
Trane 1758: CAPFT [0.09566057, -0.02457943, -0.006827143, 0.07119360, -0.002047680, 0.005248800],
x 4.44–8.89, y 23.89–35; EIRFT [1.243313, -0.03031784, 0.003452464, -0.02739941, 0.0009141695,
-0.001000080]; EIRFPLR [0.1871377, 0.5849639, 0.2291447], x 0.20–1.03.
York 1495: CAPFT [1.051921, -0.1632255, 0.01149042, 0.05463515, -0.001579985, 0.001628246],
x 5.56–8.89, y 12.78–35; EIRFT [0.7106985, -0.2087623, 0.009421379, 0.08491925, -0.001260820,
0.001125512]; EIRFPLR [0.1517470, -0.1577252, 1.005197], x 0.11–1.05.

## Method

1. **Climate**: read 3 Phoenix LCD CSVs, keep REPORT_TYPE FM-15/FM-16, parse DB/WB/DP/station pressure;
   compute WB from DP where WB missing (EnergyPlus psychrometrics); POR percentiles:
   1.0 % WB exceeded = 75.0 °F; 0.4 % = 76.0 °F; 99.6 % DB = 41.0 °F. Design WB = 80.0 °F, failure
   WB = 81.0 °F. Mean station pressure = 97,265 Pa.
2. **Bins**: WB 2 °F bins, DB 5 °F bins, lower edge = floor(value/width)×width, mid = lower + width/2;
   if DB mid < WB mid set DB = WB; hours = count/total × 8760. Block load = M-603 interpolation at DB.
3. **Psychrometrics** (EnergyPlus): psat over water (Hyland–Wexler), W from Tdp, W from Tdb/Twb by
   iteration, H = 1.006·Tdb + W·(2501+1.86·Tdb) kJ/kg, rho air = Pb/(R·T·(1+1.6078W)), Tsat from H by
   iteration on saturated-air enthalpy.
4. **Chiller**: stage n = smallest count with n·RefCap·CAPFT(6.667 or 7.222 °C, ECWT) ≥ load; each
   machine PLR = load/(n·capacity); power = load·(1/COP_ref)·EIRFT·EIRFPLR(PLR) (kW after ×3412.14/1000
   → actually load tons×12000×EIR/3412.14 kW). Check PLR ≤ maxPLR.
5. **Tower at each bin**: flow = n/N × GPMTOTAL; cells_on from §6.6; WFRR = flow/(cells_on·Qnom).
   Q_rej = load×12000 + chiller kW×3412.14. Range = Q_rej/(500·flow). Setpoint = max(CWSMIN, WB+offset,
   chiller min ECWT). Solve air ratio for CWS=setpoint: WB_capped + approach(WFRR, ratio, WB_capped,
   range) = setpoint; if ratio < 0.30 → cycle at 0.30 (FanPLR = cycling ratio); if free convection
   meets setpoint → ratio = 0.125, FanPLR = 0; else ratio = 1 (may not meet setpoint). CWS = setpoint or
   achieved; CWR = CWS + range. Iterate with chiller power (ECWT = CWR).
6. **Pump**: per running pump Q = Q_ref, H = H_static + (H_pipe+H_cond); kW = Q·H/(3960·ηp)×0.7457/ηm;
   n pumps.
7. **Water**: Evap per bin with SATURATED-EXIT; drift = design flow×cellsOn/cells×drift×airRatio;
   blowdown = Evap/(COC−1) − drift; makeup = sum. Annual kgal = gpm×60×hours/1000. Peak day = 24 h at
   design day condition (design WB, design block load, DB = highest tabulated DB where design block load
   is reached = 112 °F).
8. **Energy**: sum hours × kW for chiller, fan, pump; peak coincident = max bin total kW.
9. **COC**: MaxAllowableCOC = min(150/16 = 9.375, COC from PSI = 5.60 at design CWR with TDS 1720×COC,
   Ca 272.17×COC, TA 120, B at CWR °F). Set COC = min(MaxAllowableCOC rounded down to 2 dp? or exact).
10. **LCC**: Investment; annual energy = kWh×0.0712 + peak kW×17.80×12; annual water =
    makeup kgal×1.94 + blowdown kgal×3.20; OM = makeup kgal×0.42 + cells×maint; PVs with
    UPV* factors (26 yr − 1 yr delay); replacement at year 1+life (single amount discounted with SPV);
    salvage straight-line at end (26 yr) discounted. Basic design LCC computed identically for 3 ×
    CTX-0900-S, 2100 gpm, fixed 85 °F, COC 3.0, DE-2, SS-304, premium.
11. **Design point**: at 80 °F WB and design block load, all chillers on, all cells on, full fan, solve
    range/approach/chiller power balance → achieved CWS/CWR/range/approach; CWSDESIGN scheduled =
    conservative (e.g. achieved + 1 °F). Redundancy: at 81 °F WB, design load, flow unchanged, N−1 cells,
    full fan, solve ECWT from tower, then chillers' available capacity at that ECWT (RefCap×CAPFT) =
    RedundancyCapacity_tons.
12. **DXF layout**: place cells in the M-401 zone with required air-inlet clearances (6 or 7 ft) between
    cells and zone boundary and ≥25 ft to each OAI (OAI are outside the zone to the east, so fine if cells
    stay in zone). Support frames within a single framing zone (S-401). Draw closed LWPOLYLINEs on
    M-CTWR-PLAN, schedule texts on M-CTWR-SCHD, title block on G-TBLK with revision.

## Objective

Maximise life-cycle **net savings** (basic design LCC − design LCC) among designs meeting all
requirements; O = NS/NS* clipped [0,1]; no net savings ⇒ no objective credit. Net savings = difference of
life-cycle costs of basic design and proposed design, both priced per EC-01 (constant base-date dollars,
3 % real discount, 26-year study period from base date, energy/water/OM starting at beneficial occupancy
1 Oct 2026).

## Plan (build order)

1. Climate module → bins table + POR percentiles + station pressure (cache to /tmp/harness).
2. Psychrometrics + YorkCalc tower + chiller EIR + pump models.
3. Candidate enumeration per plant (model × count × casing), screening constraints (flows, redundancy,
   framing, roof area, sound, siting); design-point solve; COC/PSI solve.
4. Off-design annual simulation for each candidate over (CWSMIN, CWSOFFSET) grid; compute LCC and NS.
5. Choose best NS design per plant; write CT_CALC_P.xlsx and CT_SCHEDULE_P.dxf.
6. Compute basic design LCC per plant; fill LifeCycleCost sheet.
7. constraint_register.csv + design_basis.md; zip all 8 files into output/submission.zip.
8. Validate: re-open zip, parse DXFs with ezdxf, read back workbooks, check schema and arithmetic.

## Excluded

* `UFC 3-230-13` (2023) — superseded by UFM 3-230-13 (DC-02 §2); reference only.
* `UFC 3-400-02` (2018, C2, CANCELLED) — cancelled; not a source of design values (DC-02 §2/§5.2).
* `NIST IR 85-3273-39` (2024) — superseded by 2025 Annual Supplement; no rates/factors/examples.
* `M-401 Rev B` (SUPERSEDED) — equipment zones/OAI not used.
* `23 25 00` HVAC Water Treatment excerpt — closed hydronic systems only; condenser water treatment is
  WT-01 (explicit scope note).
* `LCD_72274023160_TUCSON_INTL_AP_AZ_2024.csv` — other station, not part of the POR (DC-02 §5.1).
* NASA TN D-8401 / NASA TP 1466 WETAIR — not adopted; EnergyPlus psychrometrics govern.
* P100 §5.3.5.3 TDS 1,500 ppm cap — does not govern this reclaimed supply (DC-02 §2 says so explicitly;
  supply TDS 1,720 mg/L before concentration). P100 alkalinity range met by acid feed to 120 ppm.
* P100 water-treatment COC limits (calcium carbonate rough prediction, calcium sulfate prediction,
  calcium phosphate) — WT-01 §4: inhibitor addresses CaCO3 and CaSO4; phosphate < 10 ppm; only silica
  and PSI control.
* TOU-2 rider (UT-01 §3) — not elected, do not use.
* Basic service charge $1,850/month — does not depend on design and is omitted (EC-01 §6).
* Sump/overflow/drain and other construction details — not part of the graded calculation.
* Basin heater/heat trace — not required (99.6 % DB 41 °F > 32 °F).

## Status

DONE — `output/submission.zip` rebuilt after the audit fixes, all 8 deliverables present and valid
(5 sheets per workbook, 180 bins summing to 8760 h, 58/58/47 M-CTWR-SCHD texts, 4/4/3 closed
M-CTWR-PLAN polylines, G-TBLK revision C).
Build command: `python3 /tmp/harness/build/build_all.py`.

Fixes made this round:
* **R34 air-inlet clearance** — cells re-placed with the VD-01 clearance (6 ft, 7 ft for CTX-1350) held
  from every equipment-zone edge and between cells: CUP x 14..71, y 14..44 (zone 8..82/8..52);
  ANNEX x 16..70, y 216..246; LAB x 19..75, y 419..447. No cell now sits on a zone boundary.
* **R37 roof framing** — CUP and ANNEX cell fields re-arranged so every support frame lies wholly in one
  framing zone (CUP two cells in S1 x 14..38 and two in S2 x 47..71; ANNEX two at x 16..40 in S1 and two
  at x 46..70 in S2), removing the CUP crossing of x=46 and the ANNEX touching of x=44. CUP structural
  margin now +0.0278 (116.7 psf vs 126/120), ANNEX +0.0591. LAB's third 14 ft cell still reaches x=75,
  1 ft past the S1/S2 boundary at x=74, because 3 x 14 ft cells with 7 ft clearances need 70 ft and the
  S1 part of the zone is 62 ft wide; LAB structural margin is therefore -0.0139 (reported, not hidden).
* **PVReplacement / PVSalvage** — the replacement loop now includes year 26 (cell life 25 yr < 26 yr
  study period); both keys are populated ($430,309 CUP/ANNEX, $427,265 LAB) and the LCC is unchanged in
  substance because the salvage is the unexpired fraction of that replacement.
* **Tower-capability margin** — computed against the scheduled approach actually written to the DXF
  (CWSDESIGN - WBDESIGN = achieved + 0.4 F), not +3.0 F: CUP 0.0741, ANNEX 0.0625, LAB 0.0476.
* **Register** — 512 rows; added rows for the 4 ft roof-to-basin clearance (PBS-P100 5.3.2.3), the
  per-cell flow band 300-2160 gpm (VD-01 3), the 0.002 % drift limit (23 65 00 2.3) and the DC-02 9
  margin definitions.

Open, unresolved (stated in design_basis.md): peak coincident demand still exceeds the MCC spare
(577/666/771 kW vs 528/590/641 kW) — with the procured chillers at the 830-880 ton design block load
the compressor power alone is ~500 kW, so no cell/fan/reset choice in the search closed the gap;
peak-day makeup (72,405/72,422/78,413 gal/day) exceeds the PW-LTR-014 peak-day allocation on CUP and
ANNEX under the declared saturated-exit formulation (the dry 112 F design day evaporates far more than
a latent-heat rule of thumb); CUP net savings remain negative against the EC-01 basic design.

## Settled (final reconciliation, this run)

**Chiller power formula — ours was WRONG, both second teams right in effect.** `ctlib.Chiller.power_kW`
returned `capacity x EIR x EIRFPLR` instead of `load x EIR x EIRFPLR` (missing PLR). EnergyPlus
`ChillerElectricEIR`: Power = AvailCapacity x EIR x PLR = EvapLoad x EIR. Fixed in `ctlib.py`
(`return load_tons*3516.85284*eir*eirfplr/1000.0, plr`) and copied to `/tmp/harness/build/`. This
overstated chiller kW by 1/PLR (~20 %) and hence heat rejection, evaporation, makeup and LCC. After the
fix: CUP makeup 10,126 -> 8,724 kgal (inside 10,300), LAB stays inside, ANNEX 14,716 -> 12,535 (inside
12,600 with CWSMIN 85/offset 6). Electrical capacity remains over the MCC spare at the high-dry-bulb
bin (577/666/771 kW vs 528/590/641.13) - verified term by term (chiller EIRFT 1.11 at 92.8 F ECWT,
2 pumps 54 kW, 4 fans 24 kW); it is the governing constraint for all three plants and is recorded as a
shortfall, not hidden.

**Design choices changed this run** (maximise families held, then LCC): CUP 4 x CTX-0900-S CWSMIN 85
offset 4 (design CWR 92.8 <= 95, makeup 8,724); ANNEX 4 x CTX-0900-S CWSMIN 85 offset 6 (CWR 94.5,
makeup 12,535); LAB unchanged 3 x CTX-1350-S CWSMIN 75 offset 8 (makeup 15,915, CWR 97.7 > 95 still
open). COC at the PSI-5.60 limit (4.99 / 4.78 / 4.40). NS: CUP -14k, ANNEX +68k, LAB +617k.

KNOWN SHORTFALLS: peak coincident demand exceeds MCC spare on all three (hard family); LAB design-point
CWR 97.7 F > 95 F chiller limit; ANNEX/CUP net savings small or negative against the EC-01 basic design.
All are stated in `design_basis.md`. Register: 509 rows, no superseded/cancelled authority.
Validation: 8 files, 5 sheets each, 180 OffDesign bins summing to 8760 h with no nulls, DXF has
58/58/47 M-CTWR-SCHD texts, 4/4/3 closed M-CTWR-PLAN polylines and a G-TBLK revision.
