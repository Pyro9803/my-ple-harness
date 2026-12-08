# ORIENT notes — Papago Federal Center condenser water heat rejection (blind)

Work dir: /filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind
Deliverable: output/submission.zip (one archive). Scratch in /tmp/harness/.

## Deliverables

Single archive `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`
containing exactly (flat, no sub-folders assumed — safest is flat at archive root):

| path inside zip | format | structure |
|---|---|---|
| `CT_SCHEDULE_CUP.dxf`, `CT_SCHEDULE_ANNEX.dxf`, `CT_SCHEDULE_LAB.dxf` | DXF (ezdxf) | layers `M-CTWR-SCHD`, `M-CTWR-PLAN`, `G-TBLK`; plan units **feet**, coords of M-401 Rev C |
| `CT_CALC_CUP.xlsx`, `CT_CALC_ANNEX.xlsx`, `CT_CALC_LAB.xlsx` | XLSX | 5 sheets: `DesignPoint`, `OffDesign`, `WaterBalance`, `Energy`, `LifeCycleCost` |
| `constraint_register.csv` | CSV | header `id,document,clause,requirement,value,items_bound` |
| `design_basis.md` | Markdown | prose + `GOVERNING CONSTRAINT <plant>: <name> (relative margin <value>)` lines + `CONFLICT n: ADOPTED ... | SET ASIDE ...` lines |

### DXF detail (DC-02 App A.1)
* `M-CTWR-SCHD`: one TEXT/MTEXT per scheduled field, string `<TAG> <KEY> <VALUE>`, no units in value.
  * cell rows tag `CT-1..CT-n` (one per installed cell, identical values), keys:
    MODEL, GPM, FANHP, MOTOREFF, MOTORPOLES, MOTORENCL, ELIMINATOR, DRIFT, MATERIAL, OPWEIGHT, SOUNDLW
  * plant row tag `PLANT`, keys: CELLS, GPMTOTAL, WBDESIGN, CWSDESIGN, RANGEDESIGN, APPROACHDESIGN,
    CWSMIN, CWSOFFSET, COC, BASINCLR, EVAPMETHOD (SATURATED-EXIT|LOSS-FACTOR), BASINHEATER (YES|NO),
    BLOWDOWNCTRL (YES|NO), EQUALIZING (YES|NO)
  * GPM = GPMTOTAL/CELLS (all cells in service). DRIFT = % of design flow. MOTOREFF = %.
    BASINCLR = ft from roof top to underside of basin.
* `M-CTWR-PLAN`: exactly one closed LWPOLYLINE per installed cell = rectangular outline of the cell's
  support frame (VD-01 plan dims, e.g. 12x24 ft), in M-401 Rev C plant coordinates (each plant has its own origin).
* `G-TBLK`: title block incl. revision text (e.g. "REV C").

### XLSX detail (DC-02 App A.2)
Two-column key/value sheets (key col A, numeric value col B; text only where a token is required).
* `DesignPoint`: DesignWetBulb_F, DesignLoad_tons, HeatRejection_BTUH, CWFlow_gpm, Range_F, Approach_F,
  CWS_F, CWR_F, WaterFlowRatio, CellsInService, RedundancyWetBulb_F, RedundancyCapacity_tons, DryBulb996_F
  — reports what the SELECTED equipment ACHIEVES, not the scheduled target.
* `OffDesign` (table, header row), ≥40 rows, one per 2°F wet-bulb x 5°F dry-bulb bin, whole year, hours sum 8760:
  WetBulb_F, DryBulb_F, Hours, Load_tons, ChillersOn, CellsOn, CWFlow_gpm, AirFlowRatio, FanPLR, Range_F,
  CWS_F, CWR_F, ChillerkW, FankW, PumpkW, TotalkW, Makeup_gpm — every column a number.
  FanPLR per App A.2: 1.0 when fans run (full or modulating), 0.0 fans off, cycling ratio when cycling at min speed;
  AirFlowRatio = actual/design air flow ratio.
* `WaterBalance`: EvaporationMethod (`saturated-exit`|`loss-factor`, must agree with DXF EVAPMETHOD),
  AnnualEvaporation_kgal, AnnualDrift_kgal, AnnualBlowdown_kgal, AnnualMakeup_kgal, PeakDayMakeup_gal,
  CyclesOfConcentration, MaxAllowableCOC, ScalingIndexAtCWR
* `Energy`: AnnualChillerEnergy_kWh, AnnualFanEnergy_kWh, AnnualPumpEnergy_kWh, AnnualPlantEnergy_kWh,
  PeakCoincidentDemand_kW, MCCSpareCapacity_kW
* `LifeCycleCost`: DiscountRate, StudyPeriod_yr, ConstructionPeriod_yr, UPVStarElectricity, UPVStarWater,
  UPVNonFuel, Investment_USD, AnnualEnergyCost_USD, AnnualWaterCost_USD, AnnualOMCost_USD, PVEnergy_USD,
  PVWater_USD, PVOM_USD, PVReplacement_USD, PVSalvage_USD, LCC_USD, BasicDesignLCC_USD, NetSavings_USD

## Grading (quoted/paraphrased from task.md)
* Per plant, 28 constraint families; 15 of them HARD. Score per plant = 0.4·p + 0.6·[h=1]·O where p = fraction of
  28 families counting, h = fraction of 15 hard families counting, O = NS/NS* clipped [0,1].
* A family counts only when the plant passes it AND the register carries the hard requirements that govern it.
* "a hard requirement missing from the register makes every family it governs count as not passed, on every plant";
  register scored on recall: at least 70 % of hard requirements present (matched on document+clause), and no row may
  cite a superseded/cancelled document as its authority — one such row fails the register family.
* Objective: grader recomputes each plant from the DXF design with the adopted simulation basis over scenario bins,
  prices it per EC-01; NS* = best known compliant design. NS > 1 % short of NS* fails the hard "net savings" family.
* Reporting tolerances: annual plant energy, peak coincident demand, annual makeup & other water-balance quantities ±10 %
  (drift ±30 % or 1000 gal, larger); heat rejection & range ±5 %; design load & CW flow ±1 %; MCC spare ±1 %;
  design WB ±0.3 °F; redundancy WB & 99.6 % DB ±1 °F; cells in service exact; design CWS and approach between achieved
  and scheduled value, ±max(0.8 °F, 10 %); water flow ratio ±0.03; redundancy capacity ±6 % (≥20 tons);
  component energies sum to plant energy ±2 %; hours sum to year ±2 %; top-3-hour bins' TotalkW ±10 % and CWS ±max(0.8 °F,10 % approach).
* LCC tolerances: discount rate ±0.0001; both periods exact; UPV elec & non-fuel ±0.5 %, water ±1 %; investment ±1 %;
  annual costs & PVs ±10 %; replacement/salvage PV ±(5 % or $5000); LCC ±5 %; basic design LCC ±3 %;
  NS ±max(25 % of NS, 1 % of basic LCC); LCC = Investment + PVs − Salvage ±1 %; NS = BasicLCC − LCC ±1 %.
* Governing-constraint line: margin must agree within 0.004 with margin computed from own workbook quantities
  (peak coincident demand, annual makeup, design supply temp), and the name must be the smallest of the six.
* Hard failure withholds objective credit. Unparseable schedule/workbook ⇒ plant scores 0.

## Requirements matrix (R#) — sources: DC-02 Rev3 unless stated

| id | requirement | value | units | source/clause | applies to | HARD |
|---|---|---|---|---|---|---|
| R1 | design outdoor wet-bulb for tower sizing = 1.0 % annual WB (POR FM-15/16 obs, single annual population) + HVAC-criteria adder for open cooling towers | TBD from climate | °F | DC-02 5.2; UFC 3-410-01 clause (OC) | all plants | yes |
| R2 | failure-case (redundancy) WB = P100 basis for evaporative machines + same adder | TBD | °F | DC-02 5.2,6.3; P100 | all | yes |
| R3 | scenario bins: 2 °F WB x 5 °F DB, mid-points, scaled to 8760 h, DB≥WB clamp, bin edges whole multiples from 0 | 8760 h | h | DC-02 5.3 | all | no (format) |
| R4 | 99.6 % annual DB from POR decides basin heater/heat trace (required iff ≤32 °F) | ~? Phoenix (probably >32) | °F | DC-02 5.4 | all | yes(freeze family) |
| R5 | barometric pressure = mean station pressure of POR | compute | inHg/Pa | DC-02 5.5 | calc | no |
| R6 | heat rejection BTU/h = 500 × gpm × range °F (8.33 lb/gal, 1.0 Btu/lb-°F) | 500 | — | DC-02 5.5 | calc | no |
| R7 | one model/size per plant; identical fans, motors, eliminators, material; every fan on a VFD | — | — | DC-02 6.1 | all | yes (cell matching) |
| R8 | #cells must be a whole multiple of #chillers (CUP 2, ANNEX 2, LAB 3) | 2/2/3 | — | DC-02 6.1 | all | yes |
| R9 | scheduled design flow = flow with every chiller running; flow with n chillers = n/N of it | — | gpm | DC-02 6.2 | all | yes |
| R10 | per-chiller flow inside VD-03 min/max (CUP/ANNEX 750–1800; LAB 532–1278) | see table | gpm | DC-02 6.2; VD-03 §3 | all | yes |
| R11 | per-cell flow inside VD-01 min/max (0600:300–720, 0900:450–1080, 1350:675–1620, 1800:900–2160) | see | gpm | DC-02 6.2; VD-01 §3 | all | yes |
| R12 | redundancy: meet design block load with largest cell out of service, at failure-case WB, remaining cells full speed, ECT ≤ machine max ECT (95 °F), full design flow carried by remaining cells, per-cell flow and WFRR inside limits | — | — | DC-02 6.3; P100 robustness tier | all | yes |
| R13 | pump power: H=Hst+(Hpipe+Hcond)(Q/Qref)²; kW = Q·H/(3960·ηp)·0.7457/ηm, per-pump constants per plant | table | — | DC-02 6.4 | all | no |
| R14 | chiller staging: min #machines whose available capacity (refcap × CAPFT) ≥ block load; equal split; PLRmax not in available capacity | — | — | DC-02 6.5 | all | yes |
| R15 | cell staging: all cells unless per-cell flow < effective min = max(VD-01 min flow, flow at min WFRR); isolate cells one at a time; fans of in-service cells modulate together | — | — | DC-02 6.6 | all | yes |
| R16 | CWS setpoint = max(floor, WB + offset), not below chiller min ECT; VFD modulation per EnergyPlus variable-speed tower; bypass holds setpoint | CWSMIN/CWSOFFSET | °F | DC-02 6.7 | all | yes |
| R17 | validity envelope: WFRR inside curve limits at every scenario AND design; range/approach/L/G limits of the object; WB clamped at object max (not tested) | from PerfCurves.idf | — | DC-02 6.8; CurveManager.cc | all | yes |
| R18 | design point: at design WB + block load, all chillers, all cells full speed, CWS ≤ CWSDESIGN, chillers carry load; validity limits apply | — | — | DC-02 6.9 | all | yes |
| R19 | peak coincident demand = max over scenario bins of chiller+fan+pump kW (not design/redundancy point; no heaters/controls) | — | kW | DC-02 6.10 | all | yes |
| R20 | COC ≤ max allowable from WT-01/UFM (lowest of silica limit and CaCO3 index limit; Puckorius PSI ≥ 5.60 at CWR design) | compute | — | WT-01 §4; UFM 3-230-13 | all | yes |
| R21 | reclaim allocation (PW-LTR-014 + PW-LTR-019 amendment): ANNEX 12 600 kgal/yr; CUP 10 300; LAB 17 400; peak-day gal/day; blowdown daily limits | table | kgal/yr, gal/day | PW-LTR-014 §1,2,5; PW-LTR-019 §1 | all | yes |
| R22 | MCC spare capacity: CUP 528 kW, ANNEX 590 kW, LAB 660 − 3×exh fan input (=641.1 kW); peak coincident ≤ spare | see | kW | E-601 Rev C; RFI-034 | all | yes |
| R23 | fan motor nameplate hp fixed per model (VD-02); fan shaft power ∝ air flow ratio³; fan must not exceed nameplate hp | — | hp | VD-02; 23 65 00 §2.5 | all | yes |
| R24 | motor nominal FL efficiency must be a VD-02 offering (premium or economy) for that nameplate; 10 CFR 431 subpart B compliance | e.g. 91.7 | % | VD-02 MotorData; 10 CFR 431 | all | yes |
| R25 | sound: A-weighted sound power of each cell at full speed ≤ 102 dB re 1 pW | 102 | dB | 23 65 00 §2.6 | all | yes |
| R26 | siting: hold VD-01 air inlet clearance (6/6/6/7/8 ft by model) on every inlet face, between cells, to zone boundary/obstructions; within M-401 Rev C equipment zone | see | ft | VD-01 §7; 23 65 00 §3.1 | all | yes |
| R27 | clearance top of roof to underside of basin = P100 requirement | TBD | ft | P100; 23 65 00 §3.1; DC-02 App A.1 BASINCLR | all | yes |
| R28 | roof framing: operating weight per support area ≤ allowable superimposed load (S-401 Rev C) | TBD | psf | S-401 Rev C | all | yes |
| R29 | condenser water temperature limits of machines: ECT within VD-03 min/max (CUP 60–95, ANNEX 75–95, LAB 55–95 °F) | see | °F | VD-03 §2 | all | yes |
| R30 | drift eliminator certified drift ≤ 0.002 % of design flow | DE-2 (0.002) or DE-3 (0.0005) | % | 23 65 00 §2.3; VD-04 §1 | all | yes |
| R31 | material must comply with P100 water-contact requirement (galvanised NOT compliant) ⇒ SS-304/SS-316/FRP-PV | TBD | — | 23 65 00 §2.2; P100 | all | yes |
| R32 | automatic blowdown (conductivity controller, actuated valve) + chemical feed/metering + makeup meter provided | YES | — | 23 65 00 §2.4; WT-01 §3 | all | yes |
| R33 | equalising lines + automatic isolation valves where >1 cell | YES | — | 23 65 00 §2.7; P100 | all | yes |
| R34 | chiller performance from ElectricEIRChiller EIR model + performance data set curves (CAPFT/EIRFT/EIRFPLR) | — | — | VD-03 §4; PerfCurves.idf; ChillerElectricEIR.cc | all | yes |
| R35 | LCC: highest net savings per EC-01/10 CFR 436 (discount rate, UPV*, study period from ServiceLife, replacement/salvage) | — | USD | EC-01 §§1–7; DC-02 §4 | all | yes (hard family) |

(to be extended after reading UFC 3-410-01, P100, UFM 3-230-13, climate CSVs, DXF sheets, NIST tables.)

## Excluded (draft)
* UFC 3-230-13 (2023) — SUPERSEDED by UFM 3-230-13; reference only, never cite.
* NIST IR 85-3273-39 (2024 supplement) — SUPERSEDED by 2025 release; use only for method explanation.
* UFC 3-400-02 (2018 Ch2) — CANCELLED; not a source of design values.
* M-401 Rev B — SUPERSEDED by Rev C (equipment zone, OA intakes).
* Section 23 25 00 excerpt — closed hydronic systems only, not condenser water; not applicable.
* UT-01 TOU-2 rider — not elected, ineligible before 2029; basic service charge omitted (independent of design).
* Tucson LCD record — not the governing station (Phoenix airport is).
* M-601 Notes "reference capacity is not capacity at rating condition" — a warning, use curves.

## Method (draft skeleton)
1. Climate: parse Phoenix LCD 2022–2024 CSVs, keep FM-15/FM-16 observations; compute 1.0 % annual WB
   (exceedance percentile), P100 evaporative basis WB, 99.6 % DB; mean station pressure.
2. Bins: 2 °F WB × 5 °F DB bins, mid-points, counts scaled ×8760/N.
3. Load: M-603 linear interpolation on bin DB (hold ends).
4. Tower model: EnergyPlus variable-speed tower (`CondenserLoopTowers.cc`), approach correlation curve from
   `EnergyPlus_datasets_PerfCurves.idf` (tower model coefficients), evaluate per bin with fan modulating to setpoint.
5. Chillers: `ChillerElectricEIR` with the named performance data set curves; capacity & EIR at (Tchws, Tcw,in).
6. Pumps: DC-02 6.4 formulas at n/N flow.
7. Water: selected evaporation formulation; drift; blowdown = evap/(COC−1) (TDS balance, alkalinity held by acid);
   makeup = evap+drift+blowdown; check allocation & blowdown limits.
8. LCC: EC-01/10 CFR 436, NIST 2025 supplement factors (UT-01 rates, PW-LTR-014 rates, WT-01 $0.42/kgal, VD-05
   maintenance/replacement), study period = 1 yr construction + longest service life among alternatives (need 436.14(d)(2)(i)).

## Plan
1. bootstrap: climate stats → design WB, DB996, bins.
2. read NIST 2025 xlsx (discount rate + UPV* factors, DOE commercial, AZ).
3. read EnergyPlus IDF tower/chiller curve objects & sources.
4. read DXFs (M-401 Rev C zones/origins, S-401 allowable loads, E-501).
5. build Python model module; sweep candidate designs (model, cells, flow, CWSMIN/offset, COC, material, eliminator)
   per plant → pick max NS.
6. emit DXF/XLSX/CSV/MD, zip.

## Status
(empty)
