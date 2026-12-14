# ORIENT NOTES — Condenser water heat rejection replacement (Papago Federal Center, Phoenix AZ)

Role: ORIENT. No deliverable built yet. Everything below is from the project library; extracted text is in
`/tmp/harness/sources/` (one .txt per document; DXF dumps `*.dxf.txt`; XLSX dumps `*.txt`), normative
sentences in `/tmp/harness/normative.txt` (5843 lines).

## Deliverables

ONE final file: `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`
(already in /tmp/harness/deliverables.txt). Inside the zip, exact names:
- `CT_SCHEDULE_CUP.dxf`, `CT_SCHEDULE_ANNEX.dxf`, `CT_SCHEDULE_LAB.dxf`
- `CT_CALC_CUP.xlsx`, `CT_CALC_ANNEX.xlsx`, `CT_CALC_LAB.xlsx`
- `constraint_register.csv` (columns exactly `id, document, clause, requirement, value, items_bound`)
- `design_basis.md`

### CT_SCHEDULE_P.dxf (plan units FEET, coordinates of M-401 Rev C; three plants on one sheet, each at its own origin)
Layers read: `M-CTWR-SCHD`, `M-CTWR-PLAN`, `G-TBLK`.
- M-CTWR-SCHD: one TEXT/MTEXT per field, string `<TAG> <KEY> <VALUE>`; TAG = `CT-1`..`CT-n` (one set of rows per
  installed cell, all identical values) and `PLANT`.
  Cell keys: MODEL, GPM, FANHP, MOTOREFF, MOTORPOLES, MOTORENCL, ELIMINATOR, DRIFT, MATERIAL, OPWEIGHT, SOUNDLW.
  Plant keys: CELLS, GPMTOTAL, WBDESIGN, CWSDESIGN, RANGEDESIGN, APPROACHDESIGN, CWSMIN, CWSOFFSET, COC,
  BASINCLR, EVAPMETHOD (SATURATED-EXIT|LOSS-FACTOR), BASINHEATER (YES|NO), BLOWDOWNCTRL (YES|NO), EQUALIZING (YES|NO).
  GPM = GPMTOTAL/CELLS. No units inside values. DRIFT = percent of design water flow. MOTOREFF = percent.
- M-CTWR-PLAN: exactly one closed LWPOLYLINE per installed cell = rectangular plan outline of that cell's
  support frame (plan dimensions from VD-01), inside the Rev C equipment zone, in M-401 coordinates.
- G-TBLK: title block must carry a revision (put e.g. "REVISION C" / a REV text on G-TBLK).

### CT_CALC_P.xlsx — exactly five sheets (extra sheets/keys ignored)
- `DesignPoint` (key col A, numeric value col B): DesignWetBulb_F, DesignLoad_tons, HeatRejection_BTUH,
  CWFlow_gpm, Range_F, Approach_F, CWS_F, CWR_F, WaterFlowRatio, CellsInService, RedundancyWetBulb_F,
  RedundancyCapacity_tons, DryBulb996_F.
- `OffDesign` (header row + one row per 2°F-WB × 5°F-DB scenario bin; >=40 rows; every column numeric):
  WetBulb_F, DryBulb_F, Hours, Load_tons, ChillersOn, CellsOn, CWFlow_gpm, AirFlowRatio, FanPLR, Range_F,
  CWS_F, CWR_F, ChillerkW, FankW, PumpkW, TotalkW, Makeup_gpm. Hours must sum to 8760 (the year DC-02 5.3 scales to).
- `WaterBalance`: EvaporationMethod (`saturated-exit` or `loss-factor`, must agree with DXF EVAPMETHOD),
  AnnualEvaporation_kgal, AnnualDrift_kgal, AnnualBlowdown_kgal, AnnualMakeup_kgal, PeakDayMakeup_gal,
  CyclesOfConcentration, MaxAllowableCOC, ScalingIndexAtCWR.
- `Energy`: AnnualChillerEnergy_kWh, AnnualFanEnergy_kWh, AnnualPumpEnergy_kWh, AnnualPlantEnergy_kWh,
  PeakCoincidentDemand_kW, MCCSpareCapacity_kW.
- `LifeCycleCost`: DiscountRate, StudyPeriod_yr, ConstructionPeriod_yr, UPVStarElectricity, UPVStarWater,
  UPVNonFuel, Investment_USD, AnnualEnergyCost_USD, AnnualWaterCost_USD, AnnualOMCost_USD, PVEnergy_USD,
  PVWater_USD, PVOM_USD, PVReplacement_USD, PVSalvage_USD, LCC_USD, BasicDesignLCC_USD, NetSavings_USD.

### design_basis.md
Three lines exactly:
`GOVERNING CONSTRAINT <plant>: <name> (relative margin <value>)` — name one of
`water allocation`, `electrical capacity`, `roof area`, `structural capacity`, `condenser flow limit`, `tower capability`;
margin must match the workbook-reported quantities within 0.004 and the name must be the smallest margin (tie 0.004).
Plus three lines:
`CONFLICT <n>: ADOPTED <document> <clause> | SET ASIDE <document> <clause>` for n = 1,2,3 in DC-02 §9.1 order.
Free prose must also state the weather basis + clause and the evaporation formulation used.

## Grading (verbatim key points from task.md)

- Per plant 28 constraint families; score per plant = 0.4·p + 0.6·[h=1]·O; p = fraction of 28 families that count;
  h = fraction of 15 hard families that count; a family counts when the plant passes it AND the register carries the
  hard requirements that govern it. A hard failure withholds objective credit. Task score = mean over plants.
  A plant whose schedule or workbook cannot be parsed scores 0.
- Hard families gate the objective; objective credit O = NS/NS* clipped [0,1] where NS = net savings vs EC-01 basic
  design and NS* = best known compliant design; NS is itself a hard family: a plant whose NS falls >1% short of NS*
  fails it.
- Register: >=70% of the hard requirements present (matched on document + clause); a row citing a superseded/cancelled
  document as its authority fails the whole register family; recording a supersession while naming the governing
  document is not such a row; citing a standard that an adopted document itself brings in is fine. Extra correct rows
  neutral. A hard requirement missing from the register makes every family it governs count as not passed, on every
  plant.
- Tolerances (workbook vs grader recomputation of your own design): annual plant energy, peak coincident demand,
  annual makeup and other water-balance quantities 10% (annual drift 30% or 1,000 gal, larger); heat rejection and
  range 5%; design load and CW flow 1%; MCC spare 1%; design WB 0.3°F; redundancy WB and 99.6% DB 1°F; cells in
  service exact; design CWS and approach between achieved and scheduled value, larger of 0.8°F and 10%; water flow
  rate ratio 0.03; redundancy capacity 6% (>=20 tons); three component energies sum to plant energy 2%; off-design
  hours sum 8760 2%; for the 3 bins with most hours (by bin mid-points): total kW 10%, CWS within larger of 0.8°F and
  10% of that bin's approach. LCC: discount rate 0.0001; periods exact; electricity and non-fuel factors 0.5%, water
  factor 1%; investment 1%; annual costs and PVs 10%; replacement/salvage 5% or $5,000; LCC 5%; basic LCC 3%; net
  savings within larger of 25% of NS and 1% of basic LCC; LCC = investment + PVs − salvage within 1%; NS = basic LCC −
  LCC within 1%.
- COC may not exceed allowable at design CWR; a value written to 2 dp is accepted up to 0.01 above; beyond fails.
- Only cell count, cell model, total CW flow, the two setpoint numbers and COC are indispensable.
- Schema names matched case-insensitively and separator-insensitively; units in brackets ignored; tag numbering may be
  zero-padded; numbers may have thousands separators/trailing units but must not be text.

## Requirements (numbered matrix; HARD flagged where violating it is a safety/feasibility failure)

Sources: DC-02 Rev 3 (governing criteria memorandum), EC-01 Rev 0, VD-01..VD-05, WT-01, PW-LTR-014/019, UT-01,
RFI-031/034, M-401 Rev C, S-401 Rev C, E-501 Rev C, E-601 Rev C, M-601 Rev C, M-603, UFM 3-230-13 (2026),
UFC 3-410-01 (2025 Ch1), PBS-P100 (2024), 10 CFR 431/436, NIST 2025 data release, EnergyPlus sources/datasets.

| # | Requirement | Value | Units | Source (doc + clause) | Applies to | HARD |
|---|---|---|---|---|---|---|
| R1 | Design outdoor WB for tower sizing = 1.0% annual WB (POR, FM-15/16) + 5°F adder | 75 + 5 = **80.0** | deg F | UFC 3-410-01 §2-4.2.4; DC-02 §5.2; RFI-031 A1 | all plants | HARD |
| R2 | Failure-case (redundancy) WB = 0.4% annual WB (evaporation design WB) + same 5°F adder | 76 + 5 = **81.0** | deg F | PBS-P100 §5.1.3; DC-02 §5.2/§6.3; RFI-031 A1 | all plants | HARD |
| R3 | 99.6% annual dry-bulb (POR) for freeze determination | **41.0** (>32 → BASINHEATER NO) | deg F | DC-02 §5.4 | all plants | — |
| R4 | Scenario bins: WB in 2°F bins, DB in 5°F bins from whole multiples of width from zero; midpoint = lower edge + half width; scale counts to 8760 h/yr | 180 bins, 26,527 obs | — | DC-02 §5.3 | all plants | HARD (reporting) |
| R5 | Bin DB = M-603 block load at bin DB; if DB midpoint < WB midpoint then DB = WB midpoint | — | — | DC-02 §5.3; M-603 | all | — |
| R6 | Psychrometrics per EnergyPlus reference implementation, barometric pressure = mean station pressure of POR (NOT sea level) | 28.7221 inHg = 97,262 Pa | — | DC-02 §5.5 | all | HARD |
| R7 | Water 8.33 lb/gal, 1.0 BTU/lb-°F → heat rejection BTU/h = 500 × gpm × range°F | 500 | BTU/h per gpm·°F | DC-02 §5.5 | all | — |
| R8 | Cells: all one model/size, identical fan, motor, eliminator, material; every fan on a VFD | — | — | DC-02 §6.1; PBS-P100 §5.3.2.3 | all | HARD |
| R9 | Number of cells = whole multiple of number of chillers (CUP 2, ANNEX 2, LAB 3 chillers) | n = k·N | — | DC-02 §6.1, §3 | CUP/ANNEX k·2, LAB k·3 | HARD |
| R10 | Each chiller has its own matching tower cell (PBS) → k ≥ 1; equalizing lines + automatic isolation valves | EQUALIZING YES | — | PBS-P100 §5.3.2.3 | all | HARD |
| R11 | Dedicated constant-speed CW pump per chiller; design flow with all chillers running; flow with n chillers = n/N of design | — | gpm | DC-02 §6.2 | all | — |
| R12 | Per-chiller condenser flow limits: CUP 750–1800, ANNEX 750–1800, LAB 532–1278 gpm (per machine) | see left | gpm | VD-03 §1 (also DC-02 §6.2) | CUP/ANNEX/LAB | HARD |
| R13 | Per-cell water flow limits by model: 0600 300–720; 0900 450–1080; 1350 675–1620; 1800 900–2160 gpm | see left | gpm | VD-01 §2/§3; DC-02 §6.2 | per model | HARD |
| R14 | Redundancy: meet design block load with largest single cell out, at failure WB (81°F), remaining cells full fan, ECWT ≤ chiller max entering (95°F); remaining-cell flow within VD-01 per-cell limits AND WFRR 0.75–1.25 (no clamping of WFRR) | — | — | DC-02 §6.3; VD-03 §2 | all | HARD |
| R15 | CW pump power: H = H_static + (H_pipe+H_cond)(Q/Q_ref)^2 ft; shaft hp = Q·H/(3960·η_pump); elec kW = hp·0.7457/η_motor; per-pump Q = GPMTOTAL/N | constants below | — | DC-02 §6.4 | all | — |
| R16 | Pump constants: CUP Qref 1500, Hstatic 24, Hpipe 26, Hcond 21, ηp 0.78, ηm 0.945; ANNEX 1500/21/23/21/0.77/0.945; LAB 1065/27/29/19/0.77/0.945 | see left | gpm/ft/– | DC-02 §6.4 table | per plant | — |
| R17 | Chiller staging: smallest number of machines whose available capacity = ref capacity × CAPFT(LCWT, ECWT) (no max-PLR) ≥ block load; load split equally | — | — | DC-02 §6.5; M-601 note 5 | all | HARD |
| R18 | Chiller max PLR (running limit): CUP 1.06, ANNEX 1.03, LAB 1.05; min PLR 0.20/0.20/0.11 | see left | — | M-601; VD-03 §4 | per plant | — |
| R19 | Cell staging: distribute to all cells unless per-cell flow < effective min = max(VD-01 min flow, flow at WFRR_min 0.75); isolate cells one at a time until ≥ effective min; fans of cells in service modulate together | WFRR_min 0.75 | — | DC-02 §6.6; PerfCurves YorkCalc | all | HARD |
| R20 | CWS setpoint = max(CWSMIN, outdoor WB + CWSOFFSET), never below chiller minimum entering condenser water temperature: CUP 60°F, ANNEX 75°F, LAB 55°F; bypass holds setpoint (never below) | see left | deg F | DC-02 §6.7; VD-03 §1/§2; RFI-031 A2 | per plant | HARD |
| R21 | Chiller max entering condenser water temperature 95°F (all machines) | 95 | deg F | VD-03 §1/§2 | all | HARD |
| R22 | Fan model: full speed if setpoint not met; free convection air-flow ratio 0.125; min controllable air-flow ratio 0.30 with cycling below; fan shaft power ∝ air-flow ratio³ (table FanPowerRatio in VD-02 is air flow³) | see left | — | VD-02 FanData/Drives/FanPowerRatio; DC-02 §6.7; EnergyPlus CondenserLoopTowers.cc | all | — |
| R23 | Validity envelope (must hold at every scenario and at design point): WFRR 0.75–1.25; range 2.0–40.0 °F (1.1111–22.2222 °C); approach ≥ 1.1111 °C (2°F) and ≤ 40°C; liquid-to-gas ratio ≤ 8.0; inlet WB clamped at max 26.6667°C = 80°F (design WB lands exactly on it; clamping not a violation; WB limit not tested as envelope) | see left | — | DC-02 §6.8; PerfCurves.idf CoolingTowerPerformance:YorkCalc | all | HARD |
| R24 | Design point: at design WB 80°F and design block load, all chillers running at scheduled flow, all cells at full fan: achieved CWS ≤ CWSDESIGN; chillers carry block load at that ECWT; validity limits apply | — | — | DC-02 §6.9 | all | HARD |
| R25 | Peak coincident demand = max over scenario bins only of chiller+fans+pumps kW (not design point, not redundancy) | — | kW | DC-02 §6.10; task schema | all | — |
| R26 | Evaporation: choose SATURATED-EXIT or LOSS-FACTOR; declare in DXF EVAPMETHOD and WaterBalance; use consistently; LCC water quantities always priced with SATURATED-EXIT | — | — | DC-02 §7; EC-01 §6 | all | HARD |
| R27 | COC ≤ lowest allowable from UFM 3-230-13 (silica limit = 150/M_Si; PSI ≥ 5.60 per WT-01) at design CWR; 2 dp accepted up to +0.01; report MaxAllowableCOC and ScalingIndexAtCWR | silica 9.375; PSI limit ≈ f(CWR) | — | WT-01 §4; UFM 3-230-13 §5-3.2.5 Eq 5-8, App A | all | HARD |
| R28 | Circulating M-alkalinity held at 120 ppm as CaCO3 by acid feed at all COC (alkalinity does not cycle up); TDS and Ca hardness cycle up proportionally | 120 | ppm as CaCO3 | WT-01 §3 | all | HARD |
| R29 | Makeup analysis of record = most recent COMPLETE analysis in WQP set (Ca, alkalinity, TDS mg/L, sulfate, silica same date); dissolved fraction; TDS residue on evaporation = 1720 mg/L (USGS 70300; 1610 is sum-of-constituents) | Ca 109 mg/L, alkalinity 195 (makeup), TDS 1720, sulfate 205, silica 16.0 mg/L | mg/L | WT-01 §2; WQP 2022-07-26 | all | HARD |
| R30 | Calcium hardness = dissolved Ca × 2.497 = 272.17 ppm as CaCO3 (not 'Hardness, Ca, Mg') | 272.17 | ppm as CaCO3 | WT-01 §2 | all | HARD |
| R31 | Water balance: B = E/(COC−1); makeup = E + drift + blowdown | — | — | UFM 3-230-13 Eq 5-4; EnergyPlus water usage | all | HARD |
| R32 | Annual makeup ≤ firm annual allocation: CUP 10,300; ANNEX 12,600 (amended by PW-LTR-019, was 13,300); LAB 17,400 kgal/yr | see left | 1,000 gal/yr | PW-LTR-014 §1; PW-LTR-019 §1 | per plant | HARD |
| R33 | Peak-day makeup ≤ allocation: CUP 58,000; ANNEX 62,000; LAB 80,000 gal/day (24 h at design-day condition: design WB, design block load, highest M-603 tabulated DB 112°F for air-state quantities) | see left | gal/day | PW-LTR-014 §1/§2 | per plant | HARD |
| R34 | Peak-day blowdown ≤ discharge limit: CUP 14,500; ANNEX 15,800; LAB 20,800 gal/day (same peak-day basis) | see left | gal/day | PW-LTR-014 §1/§3 | per plant | HARD |
| R35 | Drift rate per eliminator class: DE-1 0.005%, DE-2 0.002%, DE-3 0.0005% of design circulating flow; proportional to air flow ratio; certified at design air flow | see left | % | VD-04 §1 | all | HARD |
| R36 | Casing/basin material: galvanized steel prohibited on water contact surfaces → G-235 not admissible; SS-304, SS-316 or FRP-PV | — | — | PBS-P100 §5.3.3.11 | all | HARD |
| R37 | Fill must be F-VF vertical flute film (reclaimed water); capability coefficients are for F-VF | F-VF | — | VD-04 §2 | all | HARD |
| R38 | Basin clearance top of roof to underside of basin ≥ 4 ft | ≥ 4.0 | ft | PBS-P100 §5.3.2.3 | all | HARD |
| R39 | Automatic blowdown and chemical feed to all cooling towers | BLOWDOWNCTRL YES | — | UFC 3-410-01 §3-2.8.2 (IMC 908.5); UFM 3-230-13 | all | HARD |
| R40 | Min separation cooling tower ↔ outdoor air intake = 25 ft (7 m); OAI positions on M-401 Rev C | 25 | ft | PBS-P100 Table 5.2; M-401 Rev C | all | HARD |
| R41 | Air inlet clearance (VD-01): 6.0 ft for 0600/0900, 7.0 ft for 1350, 8.0 ft for 1800, clear on every air inlet face, between adjacent cells, and between a cell and any obstruction or zone boundary | per model | ft | VD-01 §2/§7 | all | HARD |
| R42 | Equipment must lie inside the M-401 Rev C equipment zone: CUP 74×44 ft SW corner (8,8); ANNEX 74×44 (10,210); LAB 74×46 (12,412) | see left | ft | M-401 Rev C (sheet notes/zones) | per plant | HARD |
| R43 | Support frames entirely within one S-401 framing zone; allowable superimposed load = operating weight / plan support area: CUP-S1 126 psf (x 0–46), CUP-S2 120 psf (x 46–110); ANNEX-S1 128 (x 0–44), ANNEX-S2 124 (x 44–112); LAB-S1 126 (x 0–74), LAB-S2 118 (x 74–118); all y in plant band | see left | psf | S-401 Rev C notes 2/3 + zone tables; VD-01 §2 | per cell | HARD |
| R44 | MCC spare capacity for whole new plant (chillers+tower fans+CW pumps, coincident): MCC-R1 528 kW; MCC-R2 590 kW; MCC-R3 660 − 3×7.5 hp fans (eff 91.7%, VFD 0.97, continuous) = 641.2 kW | 528 / 590 / 641.2 | kW | E-601 Rev C; RFI-034 A1 | CUP/ANNEX/LAB | HARD |
| R45 | Fan motor nameplate fixed by cell model; nominal full-load efficiency must be one of the two VD-02 offerings; economy offerings below 10 CFR 431 Table 1 minima → premium only: 15 hp 91.7, 20 hp 91.7, 30 hp 93.6, 40 hp 94.1, 60 hp 94.5 (6-pole TEFC enclosed minima 91.7/91.7/93.0/94.1/94.5) | see left | % | VD-02 MotorData; 10 CFR 431 Subpart B Table 1; DC-02 §2 | per model | HARD |
| R46 | Fan motor must not be operated above nameplate horsepower | — | hp | VD-02 Drives note | all | HARD |
| R47 | VFD efficiency 0.97 at rated load; min controllable speed 30% of design; fan cycles below | 0.97 / 0.30 | — | VD-02 Drives | all | — |
| R48 | Sound power level at full speed per model (CTX-0600-S 94, -H 91, 0900-S 97, -H 93, 1350-S 100, -H 96, 1800-S 103, -H 99) | see left | dBA | VD-01 §2 | per model | — |
| R49 | Water rates: reclaimed $1.94/1,000 gal makeup; sewer $3.20/1,000 gal blowdown (base 1 Oct 2025), Authority forecast +3.5%/yr in then-current $ (real ≈ 1.9704%/yr with 1.5% inflation) | see left | USD | PW-LTR-014 §5 | all | — |
| R50 | Electricity: energy $0.0712/kWh all hours; demand $17.80/kW/month × 12 months (ratchet); basic service charge omitted; TOU rider not elected | see left | USD | UT-01 §1/§2/§3 | all | — |
| R51 | Water treatment $0.42 per 1,000 gal makeup (constant $, general inflation only) | 0.42 | USD/kgal | WT-01 §6 | all | — |
| R52 | Routine maintenance per material: G-235 $4,100/cell/yr; SS-304 $3,200; SS-316 $3,200; FRP-PV $3,600 | see left | USD/cell/yr | VD-05 ServiceLife | all | — |
| R53 | Service lives: G-235 15 yr; SS-304 25; SS-316 25; FRP-PV 20 yr | see left | yr | VD-05 ServiceLife | all | — |
| R54 | LCC base date 1 Oct 2025; construction 1 yr; beneficial occupancy 1 Oct 2026; constant dollars; real discount rate = 3.0% (2025 FEMP floor); implied inflation 1.5% | 0.03 / 1.5% | — | EC-01 §2/§4; NIST 2025 DiscountRateMemo | all | — |
| R55 | Study period = longest-lived admitted alternative (SS-304/316 = 25 yr) + 1 yr construction = 26 yr from base date | 26 (and 1) | yr | 10 CFR 436.14(d)(2)(i); EC-01 §7; VD-05 | all | — |
| R56 | UPV* factors (2025 release, AZ = West/Mountain, Commercial, Electricity): UPV*(26)=16.306097, UPV*(1)=0.970874 → delayed factor 15.335223; non-fuel annuity factor = a(26,3%)−a(1,3%) = 16.9061; water = direct with real escalation 1.9704% over yrs 2..26 ≈ 21.775 | see left | — | NIST 2025 data release (`UPV - DOE (new Ba)`); 10 CFR 436.16(c) | all | — |
| R57 | Investment = cell base price + options (material fraction of base, eliminator adder, premium motor adder) + rigging 0.85 USD/lb operating weight + 14,000 USD/cell connection + 60,000 USD/plant controls | — | USD | VD-05 BudgetPricing/Options/Installation | all | — |
| R58 | Replacement: at end of service life, installed price of one cell (base + same options + rigging + connection); plant controls not replaced; salvage straight-line = replacement cost × unexpired fraction of life; single amounts discounted from year incurred | — | USD | EC-01 §7; VD-05 ServiceLife | all | — |
| R59 | Basic design (EC-01 §5): 3 cells CTX-0900-S, 2,100 gpm, fixed 85°F (floor 85, offset 0), COC 3.0, DE-2, SS-304, premium motor; same simulation/scenario/staging/control and priced identically | see left | — | EC-01 §5 | per plant | — |
| R60 | Objective: maximize net savings NS = BasicDesignLCC − LCC, highest NS among compliant designs | — | USD | DC-02 §4; EC-01 §1; 10 CFR 436.18/436.20 | all | HARD |
| R61 | Number of cells whole multiple of chillers also implies each cell model's nominal flow sets WFRR: WFRR = (GPMTOTAL/CELLS)/nominal flow | — | — | VD-01 §1 | all | — |
| R62 | Condenser flow limit margin uses exactly 4 limits (VD-03 min/max per machine, VD-01 min/max per cell); WFRR limits are NOT a margin candidate | — | — | DC-02 §9 | all | — |
| R63 | Roof-area margin uses equipment zone area vs area occupied by cell supports + required clearances | — | ft² | DC-02 §9 | all | — |
| R64 | Register: cite only adopted docs; do not cite UFC 3-230-13 (2023), M-401 Rev B, NIST IR 85-3273-39 rates/factors, or UFC 3-400-02 as authority | — | — | DC-02 §2; task.md | package | HARD |

Key computed site values (from POR = Phoenix Airport FM-15/FM-16, 2022+2023+2024, 26,527 obs):
1.0% annual WB = 75.0°F → design WB 80.0°F; 0.4% annual WB = 76.0°F → failure-case WB 81.0°F;
99.6% annual DB = 41.0°F (no basin heater); 0.4% DB = 114°F; max DB 119°F; mean station pressure 28.7221 inHg.
Scenario bins: 180 (WB 2°F × DB 5°F), counts sum 26,527 → scale factor 8760/26527 = 0.33023 h/count.

## Method

### 1. Weather & bins (done in /tmp/harness/bin/climate.py; bins JSON at /tmp/harness/sources/phoenix_bins.json)
- Read `climate/LCD_72278023183_PHOENIX_AIRPORT_AZ_2022/2023/2024.csv`; keep REPORT_TYPE FM-15 or FM-16 only;
  require HourlyWetBulbTemperature and HourlyDryBulbTemperature present (strip trailing flags `s`, `*`).
- Percentile "exceeded p% of observations": sort ascending, index k = ceil((1−p/100)·n) (1-based) → 75.0 / 76.0 / 41.0.
- Bins: WB lower edge = floor(WB/2)·2; DB lower = floor(DB/5)·5; midpoints +1 / +2.5; hours = count × 8760/26527.
- DC-02 5.2 design WB = 75 + 5 = 80°F (lands on the YorkCalc max WB 26.6667°C = 80°F, as DC-02 6.8 states).
- Tucson CSV must NOT be used (not the station serving the site; DC-02 5.1).

### 2. Tower model (EnergyPlus variable-speed tower, YorkCalc; DC-02 §2, §6.7-6.9)
Performance object: `CoolingTowerPerformance:YorkCalc` "YorkCalc Default Tower Model" (27 coefficients, listed
in vendor_data/EnergyPlus_datasets_PerfCurves.idf and hard-coded in CondenserLoopTowers.cc lines 1071-1113).
Limits: WB −34.4…26.6667 °C, range 1.1111…22.2222 °C, approach 1.1111…40 °C, WFRR 0.75…1.25, max L/G 8.0.
Approach [°C] (calculateVariableSpeedApproach):
```
FlowFactor = WFRR / AFR          (WFRR = water flow / nominal cell flow; AFR = air flow ratio)
Ta = C0 + C1*Twb + C2*Twb² + C3*Tr + C4*Twb*Tr + C5*Twb²*Tr + C6*Tr² + C7*Twb*Tr² + C8*Twb²*Tr²
   + C9*F + C10*Twb*F + C11*Twb²*F + C12*Tr*F + C13*Twb*Tr*F + C14*Twb²*Tr*F + C15*Tr²*F
   + C16*Twb*Tr²*F + C17*Twb²*Tr²*F + C18*F² + C19*Twb*F² + C20*Twb²*F² + C21*Tr*F²
   + C22*Twb*Tr*F² + C23*Twb²*Tr*F² + C24*Tr²*F² + C25*Twb*Tr²*F² + C26*Twb²*Tr²*F²
```
Coefficients C1..C27 as in the IDF (C0=-0.359741205, C1=-0.055053608, C2=0.0023850432, C3=0.173926877,
C4=-0.0248473764, C5=0.00048430224, C6=-0.005589849456, C7=0.0005770079712, C8=-0.00001342427256,
C9=2.84765801111111, C10=-0.121765149, C11=0.0014599242, C12=1.680428651, C13=-0.0166920786,
C14=-0.0007190532, C15=-0.025485194448, C16=0.0000487491696, C17=0.00002719234152, C18=-0.0653766255555556,
C19=-0.002278167, C20=0.0002500254, C21=-0.0910565458, C22=0.00318176316, C23=0.000038621772,
C24=-0.0034285382352, C25=0.00000856589904, C26=-0.000001516821552). Twb, Tr, Ta in °C.
Outlet water temp = Twb + Ta (or inlet − range when fans off / at limits).
Fan control: compute outlet at full air (AFR=1); if > setpoint → fan full speed, FanPLR=1, AFR=1;
else compute at min AFR 0.30; if outlet < setpoint → cycle at min speed: FanPLR = (T_off − T_set)/(T_off − T_min),
AFR = FanPLR·0.30 + (1−FanPLR)·0.125, fan power = 0.30³·P_design·FanPLR; else solve AFR in [0.30,1] for
Ta = T_set − Twb (root find); fan power = AFR³·P_design. Free convection: AFR = 0.125, fan power 0.
Fan power: design fan shaft bhp (VD-02) → electric input = bhp·0.7457/(motor eff·VFD eff 0.97); per cell
× cells on. (Check: fan motor must not exceed nameplate hp; design shaft bhp × service factor ≥.)
L/G check: WFRR/AFR ≤ 8.0 (only when AFR > 0.30).

### 3. Chiller model (EnergyPlus ElectricEIRChiller; DC-02 §6.5, EC-01)
Data sets (vendor_data/EnergyPlus_datasets_Chillers.idf):
- CUP: `ElectricEIRChiller York YT 1758kW/6.28COP/Vanes`, ref cap 1,758,300 W (500 tons), ref COP 6.28,
  ref LCWT 6.67°C, ref ECWT 29.44°C, ref cond flow 0.09464 m³/s (1500 gpm), min PLR 0.20, max PLR 1.06.
- ANNEX: `ElectricEIRChiller Trane CVHE 1758kW/5.96COP/Vanes`, 1,758,300 W, COP 5.96, same ref temps/flows,
  min PLR 0.20, max 1.03.
- LAB: `ElectricEIRChiller York YT 1495kW/7.51COP/VSD`, 1,494,500 W (425 tons), COP 7.51, ref LCWT 7.22°C,
  ref ECWT 23.89°C, ref cond flow 0.06719 m³/s (1065 gpm), min PLR 0.11, max 1.05.
Curves: CAPFT(x=LCWT °C, y=ECWT °C), EIRFT(x,y), EIRFPLR(x=PLR); coefficients in Chillers.idf at the blocks
noted in sources; curves clamp x,y to their stated min/max (CurveManager.cc).
Available capacity = RefCap × CAPFT(LCWT, ECWT) · [no max-PLR factor] (DC-02 §6.5).
Chiller electric power = Q_evap × (1/RefCOP) × EIRFT × EIRFPLR(PLR), with Q_evap = cap_available × PLR.
Condenser heat rejection = Q_evap + P_chiller (fraction rejected by condenser = 1.0).
At 44°F/85°F the CAPFT is < 1 (M-601 note 5); do not use the reference capacity as available capacity.

### 4. Off-design bin simulation (per bin)
1. Load = M-603 interpolation at bin DB (hold ends); design block loads 820/880/1070 tons.
2. LCWT = design chilled water supply (44/44/45°F).
3. Guess CWS = setpoint = max(CWSMIN, WB + CWSOFFSET) but ≥ chiller min entering condenser temp.
4. Stage chillers: smallest n with n·RefCap·CAPFT(LCWT, CWR) ≥ Load; PLR = Load/(n·cap); must be ≤ maxPLR
   (if load/n > cap×maxPLR, more chillers needed).
5. Cells on: start all N; while per-cell flow < max(VD-01 min flow, 0.75×nominal) reduce cells by 1.
   Per-cell flow = GPMTOTAL/CellsOn (design flow with all chillers running).
6. Range = Q_cond /(500 × GPMTOTAL) °F (heat rejection BTU/h = 500·gpm·range); note range uses full flow.
7. Solve tower outlet/setpoint by fan control (iterate because Q_cond depends on CWR = CWS + range and CAPFT/EIRFT
   depend on CWR). If tower cannot meet setpoint, outlet floats (fans full).
8. CWR = CWS + range; check CWR ≤ 95°F (max entering condenser).
9. Power: chillers (each running machine PLR), fans, pumps (n pumps × constant per-pump power).
10. Makeup gpm from evaporation method + drift + blowdown.

### 5. Water balance (DC-02 §7; WT-01; UFM 3-230-13)
- LOSS-FACTOR: E = 0.001 × R(gpm) × range(°F) (manual §5-2.1.3: 1% of recirculation per 10°F; worked
  example 5000 gpm × 14°F → 72 gpm; equivalently E = R·ΔT(°C)/555 = 0.0018·R·ΔT°C).
- SATURATED-EXIT (EnergyPlus calculateWaterUsage, EvapLoss::MoistTheory): AirMassFlow = AFR·design air flow
  (cfm→kg/s via PsyRhoAirFnPbTdbW at AirPress, AirTemp=DB bin, AirHumRat) × cells on;
  InletAirEnthalpy = PsyHFnTdbRhPb(WB, RH=1, Pb); OutletAirEnthalpy = Inlet + Q_actual/AirMassFlow;
  OutletAirTSat = PsyTsatFnHPb(OutletAirEnthalpy, Pb); OutletAirHumRatSat = PsyWFnTdbH(TSat, H);
  specific humidity = w/(1+w); TairAvg = (DB + TSat)/2; rho = water density formula
  rho = 1000·(1 − (T+288.9414)/(508929.2·(T+68.12963))·(T−3.9863)²) kg/m³, T °C, floored at 4°C;
  EvapVdot = AirMassFlow·(w_out−w_in)/rho (m³/s). Convert to gpm/kgal.
- Drift = design water flow × (cells on/N) × drift fraction × AFR.
- Blowdown = E/(COC−1) − drift (EnergyPlus Concentration mode) → note B = E/(COC−1) in the manual is
  evaporative blowdown only; EnergyPlus subtracts drift. WT-01 says makeup = evaporation + drift + blowdown.
  Pick one convention and be consistent (recommend EnergyPlus: Blowdown = E/(COC−1) − drift, so
  makeup = E·COC/(COC−1)). Document the choice.
- Annual: sum over bins hours × gpm → gallons; 1 kgal = 1000 gal.
- Peak day: 24 h at design WB 80°F, design block load, DB = 112°F (highest M-603 tabulated DB), plant as
  scheduled (setpoint CWSMIN, full flow); compute E, drift, blowdown, makeup gal/day; check allocations.

### 6. COC / scaling (WT-01 §4, §4.1; UFM 3-230-13 App A)
Makeup: TDS 1720 mg/L (residue on evaporation, USGS 70300), Ca 109 mg/L → Ca hardness 272.17 ppm as CaCO3,
alkalinity 195 ppm (makeup; circulating held at 120 by acid), silica 16.0 mg/L, sulfate 205 mg/L.
- Silica limit: COC_si = 150/16.0 = 9.375 (UFM Eq 5-8).
- CaCO3/PSI limit: PSI = 2·pHs − pHeq, pHeq = 1.485·log10(TA_circ) + 4.54 (App A-2.2.b, TA=120 →
  pHeq = 7.6276); pHs = 9.30 + A + B − (C + D), A = (log10(TDS_m·COC) − 1)/10,
  C = log10(272.17·COC) − 0.4, D = log10(120) = 2.0792, B from Table A-2 linear interpolation at CWR (°F).
  Require PSI ≥ 5.60 → solve for COC (≈4.5 at CWR 95°F; ≈3.9 at 100°F; ≈5.1 at 90°F). MaxAllowableCOC =
  min(9.375, PSI-limited COC). Schedule COC to 2 dp just below this at the design CWR.
- Rough CaCO3 (Eq 5-5), CaSO4 (Eq 5-7) and CaPO4 (Eq 5-6) limits are NOT controlling per WT-01 §4.

### 7. Energy / demand
Annual chiller/fan/pump kWh = Σ bins hours × kW; AnnualPlantEnergy = sum. PeakCoincidentDemand = max over bins
of TotalkW. MCC spare: CUP 528, ANNEX 590, LAB 660 − 18.86 = 641.14 kW.

### 8. Life-cycle cost (EC-01)
- Investment at base date: per cell base price (VD-05 BudgetPricing) + material adder (fraction × base) +
  eliminator adder (DE-2 2100, DE-3 5400) + premium motor adder (by model) + rigging 0.85 × operating weight +
  connection 14,000; plus plant controls 60,000.
- Annual energy cost = AnnualPlantEnergy_kWh × $0.0712 + 12 × $17.80 × PeakCoincidentDemand_kW.
- Annual water cost = AnnualMakeup_kgal × 1.94 + AnnualBlowdown_kgal × 3.20.
- Annual O&M = AnnualMakeup_kgal × 0.42 + cells × maintenance rate (by material).
- PV: each annual cost × UPV* factor for years 2..26 (electricity 15.335223; water ≈21.775 with real 1.9704%;
  non-fuel 16.9061).
- Replacement: if service life < 25, one replacement at year (1+life) at installed price of one cell × cells;
  PV = amount/(1.03)^year. Salvage = replacement-installed-price × unexpired fraction at year 26,
  PV = salvage/(1.03)^26; subtract in LCC.
- LCC = Investment + PVEnergy + PVWater + PVOM + PVReplacement − PVSalvage.
- Basic design evaluated identically (3×CTX-0900-S, 2100 gpm, fixed 85°F, COC 3.0, DE-2, SS-304, premium);
  BasicDesignLCC. NetSavings = BasicLCC − LCC.

### 9. DXF construction
- Use ezdxf. Copy the Rev C geometry context (plants at their own origins: CUP around (8,8)-(82,52), ANNEX
  (10,210)-(84,254), LAB (12,412)-(86,458)). Place each plant's cells inside its zone with VD-01 clearance to
  the zone boundary, between cells, and 25 ft from the Rev C OAI positions (CUP (108,10),(108,50); ANNEX
  (110,212),(110,252); LAB (112,414),(112,456)). Closed LWPOLYLINE per cell on M-CTWR-PLAN; one TEXT per field
  on M-CTWR-SCHD; title block text/box on G-TBLK carrying "REVISION C".
- Keep plant origins: CUP y≈8–52, ANNEX y≈210–254, LAB y≈412–458 (M-401 Rev C coordinates).

### 10. Governing constraint margins (DC-02 §9)
water allocation = (alloc − annual makeup)/alloc; electrical = (spare − peak kW)/spare;
roof area = (zone area − occupied incl. clearances)/zone area; structural = min over cells
(allowable psf − op weight/plan area)/allowable; condenser flow limit = min over the four equipment limits of
(limit − scheduled value)/limit; tower capability = (scheduled approach − recomputed approach)/scheduled approach.
Report the smallest; values must agree within 0.004 with margins computed from the workbook's peak demand,
annual makeup and design CWS.

## Objective
Maximize net savings NS = BasicDesignLCC − LCC over compliant designs, per plant. Score O = NS/NS* clipped [0,1];
NS must be within 1% of NS* (hard family) or objective credit is withheld. Not lowest energy / lowest first cost.

## Plan (build order; a complete v1 early)
1. Write the simulation engine (Python): climate bins (done), psychrometrics (Hyland-Wexler + PsyTsatFnHPb,
   PsyWFnTdbH, PsyRhoAirFnPbTdbW with Pb = 97,262 Pa), YorkCalc tower, chiller EIR curves, pump power, staging,
   bin loop, water balance (both formulations), energy roll-up. Validate against a hand case.
2. Candidate design enumeration per plant: models {0600,0900,1350,1800}×{S,H}, cell counts k·N, GPMTOTAL within
   per-machine limits, CWSMIN ≥ chiller min ECWT (CUP 60, ANNEX 75, LAB 55) and CWSOFFSET 0..15, COC up to
   allowable, materials {SS-304,SS-316,FRP-PV}, eliminators {DE-1,DE-2,DE-3}, premium motors, layout feasible
   (roof area/clearance/structural/OAI separation). Check every hard constraint; compute LCC; pick max NS.
3. Write the six DXF/XLSX files with ezdxf/openpyxl; constraint_register.csv; design_basis.md; zip.
4. Iterate: verify workbook numbers against engine; verify register coverage; verify margins.

## Excluded (requirements not applicable / superseded / out of scope)
- UFC 3-230-13 Industrial Water Treatment (2023): SUPERSEDED by UFM 3-230-13 (2026) (DC-02 §2; RFI-031 A3). Do not cite.
- M-401 Roof Mechanical Plan Rev B: SUPERSEDED by Rev C (DC-02 §2; RFI-031 A3). Rev B zones (92×54 etc.) and OAI
  positions must not be used.
- NIST IR 85-3273-39 (2024 edition): SUPERSEDED by 2025 data release; its rates/factors/example numbers must not
  be used (only its explanation of method is retained).
- UFC 3-400-02 Engineering Weather Data (2018, C2): CANCELLED; not a source of design values (DC-02 §2; RFI-031).
- Tucson LCD station: not the governing station (DC-02 §5.1).
- PBS-P100 §5.3.5.3 TDS cap 1,500 ppm: does not govern reclaimed supply (already >1,500 before concentration);
  alkalinity range met by acid feed (DC-02 §2).
- PBS-P100 §5.3.1 cooling-tower-selection basis (0.4% dew point + MCDB): set aside in conflict 1 for tower
  selection; PBS 0.4% evaporation design WB still governs the failure-case calculation (DC-02 §5.2/§6.3).
- Rough CaCO3 / CaSO4 / CaPO4 COC limits of UFM 3-230-13: not controlling (programme addresses CaCO3 and CaSO4;
  orthophosphate held < 10 ppm) (WT-01 §4).
- UFM 3-230-13 UserFactor (loss-factor) evaporation path of EnergyPlus: not used (input not set); LOSS-FACTOR means
  the manual's rule of thumb (DC-02 §7).
- TOU-2 rider: not elected, not applicable (UT-01 §3).
- Basic service charge: omitted from LCC (UT-01; EC-01 §6).
- Basin heaters: not required (99.6% DB = 41°F > 32°F) (DC-02 §5.4) → BASINHEATER NO.
- G-235 galvanized casing: prohibited on water contact surfaces (PBS-P100 §5.3.3.11).
- Economy fan motors: below 10 CFR 431 Table 1 minimum efficiencies (VD-02; 10 CFR 431 Subpart B).
- F-CF and F-SP fill: not permitted / not rated for reclaimed water (VD-04 §2); F-VF required.

## Status
Orientation complete for governing documents, vendor data, schedules, drawings, climate, water chemistry and
economics. NOT yet done by ORIENT: numerical bin simulation/optimisation, DXF/XLSX build, register, design basis.
Key constants to reuse: design WB 80.0°F; failure WB 81.0°F; 99.6% DB 41.0°F; Pb 97,262 Pa; 180 bins, 26,527 obs;
design loads 820/880/1070 tons; chiller min ECWT 60/75/55°F; max 95°F; MCC spare 528/590/641.14 kW;
allocations 10,300/12,600/17,400 kgal/yr; peak day 58,000/62,000/80,000 gal/day; blowdown 14,500/15,800/20,800 gal/day;
zones CUP 74×44 @(8,8), ANNEX 74×44 @(10,210), LAB 74×46 @(12,412); structural limits 126/120, 128/124, 126/118 psf.

## Appendix — computed constants (verified with code in this container)

- Percentiles confirmed by nearest-rank and by linear interpolation: 1.0% WB = 75.0°F; 0.4% WB = 76.0°F;
  99.6% DB = 41.0°F. Design WB = 80.0°F; failure-case WB = 81.0°F. Mean station pressure 28.72205 inHg =
  97,262 Pa. Bins: 180; scale 8760/26527 h per count.
- Practical (Puckorius) Scaling Index limit COC (silica 9.375 not binding) at design CWR:
  CWR 80°F → 6.74; 85°F → 5.78; 90°F → 5.09; 92°F → 4.83; 95°F → 4.48; 97°F → 4.25; 100°F → 3.94; 105°F → 3.56.
  pHeq = 1.485·log10(120)+4.54 = 7.6276. Schedule COC to 2 dp at or just below this value at the reported design CWR.
- 2025 LCC factors: real discount rate 0.03; implied inflation 1.5%; electricity UPV* (26 yr − 1 yr,
  West/Mountain/Commercial/Electricity) = 16.306097 − 0.970874 = **15.335223**; non-fuel delayed annuity
  a(26,3%)−a(1,3%) = **16.90597**; water real escalation 1.035/1.015−1 = 1.97044%/yr → delayed UPV* = **21.7770**.
- Pump electrical input (per pump, constant whenever running): CUP (Q=1500 gpm) 27.21 kW × 2 = 54.42 kW;
  ANNEX 25.23 kW × 2 = 50.46 kW; LAB (Q=1065 gpm) 20.67 kW × 3 = 62.01 kW.
- MCC-R3 spare = 660 − 3×(7.5 hp×0.7457/0.917/0.97) = 660 − 18.86 = **641.14 kW**.
- Design fan power at AFR=1 = VD-02 design fan shaft bhp; electric input per cell = bhp×0.7457/(MOTOREFF×0.97);
  all design bhp values are below the furnished nameplate hp (20/15/30/20/40/30/60/40 hp rows).
- Basic design (EC-01 §5) cells CTX-0900-S: GPM per cell 2100/3 = 700 gpm = WFRR 0.778 (inside 0.75–1.25);
  fixed CWS 85°F; COC 3.0; DE-2; SS-304; premium motor 93.6%.
