# ORIENT NOTES — Papago Federal Center condenser water heat rejection (blind batch4 / mechanical task3)

Task dir: `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind`
Deliverable: `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`
(see `/tmp/harness/deliverables.txt`). Extracted text of every document is in `/tmp/harness/sources/`
(one .txt per docx/pdf/xlsx; originals must be re-read where a detail matters).

## Deliverables

`output/submission.zip` (a real zip). Contents:
For each plant P in {CUP, ANNEX, LAB}:
1. `CT_SCHEDULE_P.dxf` — schedule + roof layout, plan units FEET, coordinates of M-401 Rev C.
   * Layer `M-CTWR-SCHD`: one TEXT/MTEXT per scheduled field, string `<TAG> <KEY> <VALUE>`.
     TAG = `CT-1`…`CT-n` (one set of identical rows per installed cell) and `PLANT`.
     Cell keys: MODEL, GPM, FANHP, MOTOREFF (%), MOTORPOLES, MOTORENCL, ELIMINATOR, DRIFT (% of
     design flow), MATERIAL, OPWEIGHT (lb), SOUNDLW (dB).
     Plant keys: CELLS, GPMTOTAL, WBDESIGN, CWSDESIGN, RANGEDESIGN, APPROACHDESIGN, CWSMIN, CWSOFFSET,
     COC, BASINCLR (ft roof→underside of basin), EVAPMETHOD (`SATURATED-EXIT`|`LOSS-FACTOR`),
     BASINHEATER/BLOWDOWNCTRL/EQUALIZING (`YES`|`NO`).
     Values plain numbers/keywords, no units in the value.
   * Layer `M-CTWR-PLAN`: exactly one CLOSED LWPOLYLINE per installed cell = plan outline of the cell's
     support frame, in M-401 coordinates (each plant on its own origin in one sheet).
   * Layer `G-TBLK`: title block, must carry a revision.
2. `CT_CALC_P.xlsx` — five sheets:
   * `DesignPoint` (key col A / value col B): DesignWetBulb_F, DesignLoad_tons, HeatRejection_BTUH,
     CWFlow_gpm, Range_F, Approach_F, CWS_F, CWR_F, WaterFlowRatio, CellsInService, RedundancyWetBulb_F,
     RedundancyCapacity_tons, DryBulb996_F. Reports what the SELECTED equipment ACHIEVES at the design
     point (not the scheduled target).
   * `OffDesign` (header row + ≥40 rows, one per scenario bin, Hours summing to 8760): WetBulb_F, DryBulb_F,
     Hours, Load_tons, ChillersOn, CellsOn, CWFlow_gpm, AirFlowRatio, FanPLR, Range_F, CWS_F, CWR_F,
     ChillerkW, FankW, PumpkW, TotalkW, Makeup_gpm — every cell a number.
   * `WaterBalance`: EvaporationMethod (`saturated-exit`|`loss-factor`, must agree with DXF EVAPMETHOD),
     AnnualEvaporation_kgal, AnnualDrift_kgal, AnnualBlowdown_kgal, AnnualMakeup_kgal, PeakDayMakeup_gal,
     CyclesOfConcentration, MaxAllowableCOC, ScalingIndexAtCWR.
   * `Energy`: AnnualChillerEnergy_kWh, AnnualFanEnergy_kWh, AnnualPumpEnergy_kWh, AnnualPlantEnergy_kWh,
     PeakCoincidentDemand_kW, MCCSpareCapacity_kW.
   * `LifeCycleCost`: DiscountRate, StudyPeriod_yr, ConstructionPeriod_yr, UPVStarElectricity, UPVStarWater,
     UPVNonFuel, Investment_USD, AnnualEnergyCost_USD, AnnualWaterCost_USD, AnnualOMCost_USD, PVEnergy_USD,
     PVWater_USD, PVOM_USD, PVReplacement_USD, PVSalvage_USD, LCC_USD, BasicDesignLCC_USD, NetSavings_USD.
Also once per package:
3. `constraint_register.csv` — header `id,document,clause,requirement,value,items_bound`; ≥70 % of the hard
   requirements, matched on document+clause; ONE row citing a superseded/cancelled doc as authority fails
   the whole register family.
4. `design_basis.md` — prose + exactly these line forms:
   `GOVERNING CONSTRAINT <plant>: <name> (relative margin <value>)` ×3
   `CONFLICT <n>: ADOPTED <document> <clause> | SET ASIDE <document> <clause>` ×3 (n = 1,2,3 in DC-02 order)

## Grading (from task.md, condensed but quoted where it matters)

* Score per plant = 0.4·p + 0.6·[h=1]·O ; p = fraction of 28 families passed, h = fraction of 15 hard
  families; O = NS/NS* clipped [0,1]. A hard failure withholds objective credit. Task score = mean over plants.
* Register: "at least 70 % of the hard requirements must be present, matched on document + clause"; "a hard
  requirement missing from the register makes every family it governs count as not passed, on every plant";
  "a single such row [citing a superseded/cancelled doc as authority] fails the register family".
* Indispensable values: cell count, cell model, total condenser water flow, the two setpoint numbers
  (CWSMIN, CWSOFFSET) and COC.
* Tolerances on reporting families: energy/peak/makeup 10 % (drift 30 % or 1000 gal); heat rejection & range
  5 %; design load & CW flow 1 %; MCC spare 1 %; design WB 0.3 °F; redundancy WB and 99.6 % DB 1 °F; cells in
  service exact; CWS/approach between achieved and scheduled with max(0.8 °F, 10 %); WFRR 0.03; redundancy
  capacity 6 % (≥20 tons); component energies sum to plant ±2 %; Hours sum to year ±2 %; top-3-hour bins:
  total kW 10 %, CWS max(0.8 °F, 10 % of bin approach). LCC: discount rate 0.0001; periods exact; UPV* elec &
  non-fuel 0.5 %, water 1 %; investment 1 %; annual & PV costs 10 %; replacement/salvage 5 % or $5k; LCC 5 %;
  basic LCC 3 %; NS larger of 25 % of NS and 1 % of basic LCC; identities (LCC = Inv + PVs − salvage, NS =
  basic − LCC) within 1 %.
* COC: may not exceed the allowable cycles the treatment programme gives at the design CWR; 2 dp accepted to
  +0.01.
* Governing-constraint line: margin accepted within 0.004 of margin computed from our own workbook-reported
  peak demand / annual makeup / design supply temperature (each within its tolerance, else recomputed); name
  accepted when it is the smallest computed margin (ties 0.004).
* A plant whose schedule or workbook cannot be parsed scores 0. First complete version fast, then iterate.

## Document map (which governs what)

GOVERNING / ADOPTED (DC-02 Rev 3 §2 table is the allocation of record):
| document | status | governs |
|---|---|---|
| DC-02 Rev 3 (2026-08-14) | project memorandum, supersedes Rev 2 in full | criteria, conventions, deliverable format (App A), margins (§9), conflicts (§9.1) |
| UFC 3-410-01 (28 Jul 2025, Change 1) | adopted in full | outdoor design conditions (§2-4.2), mechanical code amendments |
| GSA PBS-P100 (2024) | adopted in full | plant configuration/redundancy, siting separations (Table 5.2), materials (§5.3.3.11), roof-mounted eqpt, 4 ft basin clearance (§5.3.2.3) |
| UFM 3-230-13 (5 Feb 2026) | adopted | water treatment, water balance, scaling indices, silica/COC limits, LOSS-FACTOR rule |
| UFC 3-230-13 (2023) | SUPERSEDED by UFM 2026 — reference only, do not cite | — |
| UFC 3-400-02 (2018 C2) | CANCELLED — reference only, do not cite | — |
| 10 CFR Part 431 Subpart B | applies | motor efficiency (premium efficiency required) |
| 10 CFR Part 436 Subpart A | adopted | LCC methodology (436.14, .16, .17, .18, .20), study period (d)(2)(i) |
| EC-01 Rev 0 | adopted | base date, schedule, basic design, cost data, study period, replacement/salvage |
| NIST Handbook 135 Annual Supplement 2025 (doi:10.18434/mds2-3848), file `economics/NISTIR85-3273-40 - V2.xlsx` | adopted data release | discount rate + UPV/UPV* factors |
| NIST IR 85-3273-39 (2024) | SUPERSEDED (method explanation only; no rates/factors/examples) | — |
| EnergyPlus source + datasets in vendor_data/ | adopted simulation basis | tower approach correlation (YorkCalc) & limits, fan power, water use, chiller EIR model, psychrometrics |
| VD-01..VD-05 | reviewed submittals | cell models, flows, weights, sound, fans/motors, drift/fill, chiller condenser data, pricing/life |
| M-601 Rev C, M-603, E-601 Rev C | schedules | chiller performance/limits, block load vs DB, MCC spare capacity |
| M-401 Rev C | roof mechanical plan — governs equipment zones + OAI positions (Rev B SUPERSEDED) | |
| S-401 Rev C | roof framing allowable superimposed loads | |
| E-501 Rev C | electrical one-line | |
| PW-LTR-014 + PW-LTR-019 | allocation/discharge limits/rates (019 amends ANNEX annual to 12,600 kgal) | |
| UT-01 | electricity rates (GS-L: $0.0712/kWh, $17.80/kW-month, 12-month ratchet, basic charge $1,850/mo omitted) | |
| WT-01 Rev 1 | treatment programme, COC limits, PSI ≥ 5.60, $0.42/kgal | |
| RFI-031 | design WB basis split, reset policy, supersessions | |
| RFI-034 | MCC-R3 spare reduced by 3 × 7.5 hp EF fans (18.87 kW) | |
| 23 65 00 | cooling tower spec: drift ≤0.002 %, material, sound ≤102 dBA, fan hp, equalising, basin |
| 23 25 00 (excerpt) | CLOSED hydronic systems only — NOT condenser water (excluded) | |

## Key numbers already established (verify before use)

* Governing station: PHX airport (72278023183), three complete years 2022+2023+2024, REPORT_TYPE FM-15/FM-16
  only → 27,412 observations (26,513 with both WB and DB). 2022/2023/2024 files; Tucson file NOT the POR.
* 1.0 % annual WB (exceeded 1 % of POR obs) = **75.0 °F**; +5 °F adder (UFC 3-410-01 §2-4.2.4) →
  **design wet bulb = 80.0 °F** (= the YorkCalc max inlet WB 26.6667 °C, as DC-02 §6.8 says).
* 0.4 % annual WB = **76.0 °F**; +5 °F → **failure-case/redundancy WB = 81.0 °F** (PBS-P100 §5.1.3 calc basis).
* 99.6 % annual DB (exceeded 99.6 % of obs) = **41.0 °F** > 32 °F → **BASINHEATER = NO** (DC-02 §5.4).
* Mean station pressure of POR = **28.722 inHg = 97.26 kPa** (DC-02 §5.5 barometric basis).
* Scenario bins: 2 °F WB × 5 °F DB, mid-points, lower edge included, DB mid < WB mid ⇒ DB = WB mid;
  counts scaled 8760/total. 180 bins occupied; scale factor 8760/26513 = 0.33040 h/obs. Hours column must sum 8760.
* Heat rejection: BTU/h = 500 × gpm × range (°F); water 8.33 lb/gal, 1.0 BTU/lb-°F (DC-02 §5.5).
* M-603 block load (tons vs outdoor DB): CUP 55→190, 70→300, 85→500, 95→650, 105→780, 112→830 (design 820);
  ANNEX 55→560, 70→610, 85→700, 95→780, 105→850, 112→890 (design 880); LAB 55→520, 70→650, 85→830, 95→950,
  105→1040, 112→1090 (design 1070). Linear interpolation, hold ends outside range.
* Chillers (M-601/VD-03): CUP 2×CH-A "ElectricEIRChiller York YT 1758kW/6.28COP/Vanes", ref cap 500 t,
  rated/design flow 1500 gpm, min 750, max 1800, EWT 60–95 °F, LCHW 44 °F, min PLR 0.2 max 1.06.
  ANNEX 2×CH-B "ElectricEIRChiller Trane CVHE 1758kW/5.96COP/Vanes", 500 t, 1500 gpm (750–1800), EWT 75–95,
  min PLR 0.2 max 1.03. LAB 3×CH-C "ElectricEIRChiller York YT 1495kW/7.51COP/VSD", 425 t, 1065 gpm
  (532–1278), EWT 55–95, LCHW 45, min PLR 0.11 max 1.05.
  NOTE the data-set names in VD-03 are truncated ("York YT 1758kW/6.28COP/Vanes" etc.) — match the full
  object names in `vendor_data/EnergyPlus_datasets_Chillers.idf` (e.g. `ElectricEIRChiller York YT
  1758kW/6.28COP/Vanes`), take its CAPFT/EIRFT/EIRFPLR curve coefficients and limits.
* Cells (VD-01): CTX-0600-S/H 600 gpm nom, min 300, max 720, 20/15 hp, 10×20 / 10×26 ft, 23,400 / 32,300 lb,
  sound 94/91 dBA, 6.0 ft clearance; CTX-0900-S/H 900 nom, 450–1080, 30/20 hp, 12×24 / 12×32 ft,
  33,600 / 47,600 lb, 97/93 dBA, 6.0 ft; CTX-1350-S/H 1350 nom, 675–1620, 40/30 hp, 14×28 / 14×38 ft,
  46,900 / 66,000 lb, 100/96 dBA, 7.0 ft; CTX-1800-S/H 1800 nom, 900–2160, 60/40 hp, 16×32 / 16×44 ft,
  61,400 / 87,300 lb, 103/99 dBA, 8.0 ft. WFRR limits of the performance object 0.75–1.25 of nominal flow.
  Both casings of one size have identical thermal capability at the same WFRR/AFRR; -H needs less fan power,
  more area and weight.
* Fan data (VD-02): nameplate is fixed per model; design shaft bhp per model; min controllable AFRR 0.3,
  free-convection AFRR 0.125; fan shaft power ∝ AFRR³ (FanPowerRatio table given); VFD eff 0.97;
  motor data: 15 hp 91.7/89.5, 20 hp 91.7/89.5, 30 hp 93.6/91.0, 40 hp 94.1/92.4, 60 hp 94.5/93.0
  (premium/economy), all 6 pole TEFC. Economy offering is a price deduct but 10 CFR 431 Subpart B +
  premium-efficiency requirement force the premium motor (economy fails the federal minimum).
* Drift (VD-04): DE-1 0.005 %, DE-2 0.002 %, DE-3 0.0005 % of design circulating flow; spec 23 65 00 §2.3
  caps at 0.002 % ⇒ DE-2 or DE-3 only. Fill F-VF (vertical flute) is the rated/furnished fill.
* Materials (VD-01 §5): G-235 (P100 §5.3.3.11 forbids galvanised on water contact ⇒ INADMISSIBLE),
  SS-304 (add 0.22 × base), SS-316 (0.31), FRP-PV (0.12). Service life (VD-05): G-235 15 yr, SS-304 25,
  SS-316 25, FRP 20. Maintenance $/cell-yr: 4100 / 3200 / 3200 / 3600.
* Pricing (VD-05): base price/cell by model (see sheet), options, rigging $0.85/lb operating weight,
  connections $14,000/cell, plant controls $60,000/plant. Replacement = installed price of one cell.
* MCC spare (E-601 Rev C + RFI-034): CUP MCC-R1 528 kW; ANNEX MCC-R2 590 kW; LAB MCC-R3 660 kW less the
  three new 7.5 hp EF fans = 3 × (7.5 × 0.7457 / (0.917 × 0.97)) = 18.87 kW ⇒ **641.1 kW**.
  (Bus at 80 % continuous: 798.1 / 798.1 / 1064.2 kW; retained 270.1 / 208.1 / 404.2 kW.)
* Zones (M-401 Rev C): CUP 74 × 44 ft SW (8,8) → x 8–82, y 8–52; ANNEX 74 × 44 SW (10,210) → x 10–84,
  y 210–254; LAB 74 × 46 SW (12,412) → x 12–86, y 412–458. OAI positions: CUP (108,10) & (108,50);
  ANNEX (110,212) & (110,252); LAB (112,414) & (112,456). Rev B zones were 92 × 54 — superseded, do NOT use.
* Framing (S-401 Rev C): CUP-S1 x0–46,y0–60: 126 psf; CUP-S2 x46–110: 120 psf; ANNEX-S1 x0–44,y200–262:
  128 psf; ANNEX-S2 x44–112: 124 psf; LAB-S1 x0–74,y400–466: 126 psf; LAB-S2 x74–118: 118 psf.
  Superimposed load of a unit = operating weight ÷ support-frame plan area; supports must lie wholly inside
  one framing zone.
* PBS-P100 siting: Table 5.2 min 25 ft between cooling towers and outdoor air intakes; §5.3.2.3 min 4 ft
  between roof top and underside of basin; equalising lines + automatic control valves for multiple towers;
  §5.3.3.11 no galvanised steel on water contact surfaces; §5.1.3 Tier 1 = "failure of one machine … will
  not result in a rise of building dry bulb" (cooling robustness, calc at 0.4 % evaporation design WB).
* UFC 3-410-01 §2-4.2.4: add 5 °F (3 °C) to the 1.0 % outdoor WB for open cooling towers and wet closed
  circuit towers. This is the "adder" DC-02 §5.2 refers to. CBS-P100 §5.3 "Design conditions … cooling tower
  selection … 0.4 percent dew point" is the conflicting basis (conflict 1).
* Chiller condenser min EWT (CWSMIN floor): CUP 60, ANNEX 75, LAB 55 °F; max EWT 95 °F.
* Water: most recent COMPLETE WQP analysis = 2022-07-26 (dissolved Ca 109, alkalinity 195, TDS 1720 and
  1610 mg/L + 2.34 tons/ac-ft, sulfate 205, silica 16.0 mg/L). Earlier complete analysis 2021-04-05
  (Ca 156, alk 190/193, TDS 2140/2050, sulfate 289, silica 16.2) is SUPERSEDED and must not be used.
  2023 visits are field-parameter-only (not complete). Ca hardness = 109 × 2.497 = 272.2 ppm as CaCO3.
  Silica COC limit = 150 / 16.0 = 9.375 (UFM Eq 5-8). PSI = 2·pHs − pHeq ≥ 5.60 (WT-01 §4), pHs =
  9.30 + A + B − (C + D) with A from TDS (Table A-1), B from temperature (Table A-2), C from Ca hardness
  (Table A-3), D from M-alkalinity; closed forms (WT-01 §4.1): A = (log10 TDS − 1)/10,
  C = log10(CaH) − 0.4, D = log10(M-alk), pHeq = 1.485·log10(TA) + 4.54. Circulating M-alk held at 120 ppm
  by acid feed (does not cycle up); TDS and CaH cycle up with COC.
* Water allocation (PW-LTR-014 §1 + PW-LTR-019 §1): annual kgal CUP 10,300 / ANNEX **12,600** / LAB 17,400;
  peak day gal/day 58,000 / 62,000 / 80,000; blowdown discharge gal/day 14,500 / 15,800 / 20,800.
  Rates $1.94/kgal makeup, $3.20/kgal blowdown (1 Oct 2025); forecast +3.5 %/yr nominal.
* Treatment cost $0.42 per kgal makeup (WT-01 §6), general inflation only.
* UT-01: $0.0712/kWh; demand $17.80/kW-month applied to peak coincident demand for all 12 months (ratchet);
  basic service charge $1,850/mo omitted (does not depend on design). TOU-2 not elected.
* NIST 2025: DOE real discount rate 0.03; nominal 0.045; implied long-term inflation 0.015 (Use 3 % real).
  Water escalation 3.5 % nominal ⇒ real ≈ 1.035/1.015 − 1 = 1.970 %/yr. Non-fuel O&M: no escalation (real
  escalation 0), costs start at beneficial occupancy (year 2 from base date).
  UPV* factors from `NISTIR85-3273-40 - V2.xlsx` sheet "UPV - DOE (new Ba)": filter Release Year 2025,
  Case ref, Region West, Division Mountain, Sector Commercial, Fuel Type Electricity, column = year count.
* Study period (EC-01 §7 + 10 CFR 436.14(d)(2)(i)): longest-lived admissible alternative = SS-304/SS-316 at
  25 yr ⇒ StudyPeriod_yr = 26 (1 construction + 25), ConstructionPeriod_yr = 1.
* Basic design (EC-01 §5) identical for all three plants: 3 × CTX-0900-S, 2100 gpm, fixed 85 °F setpoint
  (floor 85, offset 0), COC 3.0, DE-2, SS-304, premium-efficiency motor; priced the same way; not required to
  meet the criteria.
* Evaporation: declare one. SATURATED-EXIT is the EnergyPlus tower water-use routine (CondenserLoopTowers.cc
  with Psychrometrics.cc/.hh) with water density ρ = 1000·(1 − (T+288.9414)/(508929.2·(T+68.12963))·(T−3.9863)²),
  T in °C, at the mean of inlet DB and saturated outlet air temperature (min 4 °C). LOSS-FACTOR is UFM 2026
  §5-2.1.3(c): E = R × ΔT × 0.0011 (gpm, °F) — its worked example 5000 gpm × 14 °F = 77 gpm confirms the
  0.0011/°F constant (NOT the EnergyPlus user-factor path). EC-01 §6 prices water using SATURATED-EXIT
  regardless of which the workbook declares; the allocation/discharge checks use the declared one.
* Fuel/pump power (DC-02 §6.4): H = H_static + (H_pipe + H_cond) × (Q/Q_ref)² (ft);
  shaft hp = Q·H/(3960·η_p); electrical kW = shaft hp × 0.7457/η_motor.
  Constants: CUP Q_ref 1500, H_static 24, H_pipe 26, H_cond 21, η_p 0.78, η_m 0.945;
  ANNEX 1500, 21, 23, 21, 0.77, 0.945; LAB 1065, 27, 29, 19, 0.77, 0.945. Q is per pump (one chiller each);
  flow with n chillers = n/N of scheduled design flow.
* Chiller staging (DC-02 §6.5): smallest number of machines whose available capacity = ref capacity × CAPFT
  (at operating LCHW and EWT) meets block load; load split equally; max PLR is NOT used for availability.
  Operating kW = capacity/COP_ref × EIRFT × EIRFPLR(PLR) with PLR = load/capacity, capped by max PLR rules.
* Cell staging (DC-02 §6.6): distribute to all installed cells unless per-cell flow < effective minimum =
  max(VD-01 min flow, 0.75 × nominal); then isolate cells one at a time. Fans of cells in service modulate
  together. CWS setpoint (DC-02 §6.7) = max(floor, OAT WB + offset), never below the chillers' min EWT;
  fans full speed → free convection → min speed with cycling; bypass valve holds setpoint.
* PeakCoincidentDemand = max over scenario bins only (not the design point, not redundancy) of
  chiller + fan + pump kW.

## Method (governing calculation procedures)

1. Climate: build bins from FM-15/FM-16 POR observations (2 °F WB × 5 °F DB, mid-points, DB mid raised to WB
   mid if below), scale counts ×8760/Σcounts. Design WB = 1 % WB + 5 °F = 80 °F; redundancy WB = 0.4 % +5 °F
   = 81 °F; 99.6 % DB = 41 °F.
2. Tower model (EnergyPlus variable-speed tower, YorkCalc object): approach = f(WB, range, WFRR, AFRR) from
   the 27 YorkCalc coefficients; limits: WB −34.4…26.6667 °C, range 1.1111…22.2222 °C, approach
   1.1111…40 °C, WFRR 0.75…1.25, L/G ≤ 8.0. Inlet WB is CLAMPED to the max (80 °F design lands on it);
   WFRR is clamped by CurveManager but DC-02 forbids relying on that (validity).
   Fan power: shaft = design bhp × FanPowerRatio(AFRR) with the cube law; electrical = shaft × 0.7457/η_motor
   / η_VFD(0.97). Free convection AFRR 0.125, min controllable 0.3 (below it cycling ratio FanPLR).
3. Chiller: EIR model from ChillerElectricEIR.cc with the named data-set curves; capacity = ref × CAPFT;
   power = capacity/COP_ref × EIRFT × EIRFPLR; PLR limits per M-601; available capacity ignores max PLR.
4. Pumps: DC-02 §6.4 equation above; n running pumps at n/N flow.
5. Water balance: E per declared formulation, hourly per bin; drift = certified % × design circulating flow
   (VD-04: proportional to AFRR in principle, but "certified rate applies to design circulating flow");
   B = E/(COC−1) (UFM Eq 5-4); makeup = E + B (+ drift, per UFM Eq 5-1 note B includes drift/leaks — decide
   and be consistent with WT-01/PW-LTR-014 §1 "all makeup: evaporation, drift and blowdown").
   Annual totals /1000 gal; PeakDayMakeup from the PW-LTR-014 §2 design-day basis (design WB + design block
   load + highest M-603 DB = 112 °F for all plants).
6. Energy: sum over bins hours × kW (chiller + fan + pump); peak coincident = max over bins.
7. LCC: investment (VD-05) at base date; annual energy cost = kWh × 0.0712 + 12 × $17.80 × peak kW;
   annual water cost = makeup kgal × 1.94 + blowdown kgal × 3.20; annual O&M = treatment 0.42 × makeup kgal
   + maintenance $/cell; PV factors: electricity UPV*(AZ commercial electricity, 26 yr), water UPV* at real
   escalation 1.97 %, non-fuel UPV at 0 escalation, all for costs that begin at year 2 (the NIST UPV*/UPV
   factors are for costs beginning at the base date — need the 436.16(c)/436.17(b) treatment: multiply by
   SPV(1) ≈ 1/1.03 or use the factors indexed to the accrual start; record the convention in the design basis).
   Replacement: cell replaced at year 16 (15-yr life) etc., discounted from that year with SPV; salvage =
   replacement cost × unexpired fraction, discounted. LCC = Inv + PV(E+W+OM+Repl) − PVSalvage;
   NS = BasicLCC − LCC.
8. Design point: at 80 °F WB and design block load, all chillers, all cells in service at full fan: compute
   CWS achieved = WB + approach, range = HR/(500·gpm); report achieved values; schedule a conservative
   CWSDESIGN ≥ achieved (and ≥ chiller min EWT).
9. Margins (§9): water allocation (alloc − makeup)/alloc; electrical (spare − peak)/spare; roof area
   (zone − area incl. clearances)/zone; structural min over cells (allow − OPW/area)/allow; condenser flow
   limit min over the four equipment limits; tower capability (scheduled approach − recomputed)/scheduled.

## Conflicts (DC-02 §9.1) — must appear in design_basis.md, one line each

1. Outdoor design condition for COOLING TOWER SELECTION. PBS-P100 §5.3 (0.4 % dew point / MCWB) vs
   UFC 3-410-01 §2-4.2.4 + DC-02 §5.2 (1.0 % WB + 5 °F). DC-02 §2 allocates outdoor design conditions to
   UFC 3-410-01 ⇒ ADOPT UFC 3-410-01 §2-4.2.4, SET ASIDE PBS-P100 Chapter 5 (5.3) basis for tower selection.
   (The PBS 0.4 % basis is retained for the failure-case/redundancy calculation via §5.1.3.)
2. Water treatment criteria edition: UFM 3-230-13 (2026) adopted vs UFC 3-230-13 (2023) superseded.
3. Roof mechanical plan revision: M-401 Rev C vs M-401 Rev B (superseded; zones/OAI must not be used).

## Excluded

* UFC 3-400-02 (cancelled) — no design values from it (DC-02 §2, RFI-031).
* UFC 3-230-13 (2023) — superseded by UFM 2026, do not cite (DC-02 §2, RFI-031 Q3).
* NIST IR 85-3273-39 (2024) — superseded; method explanation only, no rates/factors (DC-02 §2, EC-01 §4).
* M-401 Rev B — superseded equipment zones/OAI (RFI-031 Q3).
* 23 25 00 excerpt — closed hydronic systems only, not condenser water (its own §1).
* PBS-P100 §5.3.5.3 TDS 1500 ppm cap — cannot govern a reclaimed supply already above it (DC-02 §2 says so
  explicitly); alkalinity range met by acid feed.
* PBS-P100 5.3.5.x TDS/alkalinity limits in general — water chemistry governed by UFM 2026 + WT-01.
* UT-01 TOU-2 rider — not elected, inapplicable.
* Tucson station record — not the POR (DC-02 §5.1).
* 2023 WQP field visits / 2021 analysis — not complete / superseded (WT-01 §2).
* EnergyPlus user-factor evaporation path — not adopted (DC-02 §7).
* Chiller max PLR as an availability limit — DC-02 §6.5 says it is not part of available capacity.
* WFRR limits as a "margin candidate" — DC-02 §9 excludes them from the condenser flow limit margin.

## Plan (build order)

1. Parse climate → bins table (WB/DB mid, hours, load) once, shared by all plants; store as JSON/CSV.
2. Implement the simulation core (psychrometrics, YorkCalc tower, chiller EIR, pumps, staging, reset) and
   validate against the YorkCalc reference numbers in the EnergyPlus source comments (CondenserLoopTowers.cc)
   and NASA/psychrometric checks.
3. Optimisation search per plant over {model size/casing, cell count (multiple of chillers), CWS floor/offset,
   COC, eliminator, material, layout position}: screen by feasibility (structural, roof area, clearances,
   OAI 25 ft, flow limits, WFRR, sound, drift, EWT min), then price every feasible design with the full LCC
   and pick max NetSavings. Basic design priced the same way.
4. Emit DXF (ezdxf), XLSX (openpyxl), CSV, MD; zip; run conform.py; iterate.

## Status

- ORIENT pass done: document map, key numbers, conflicts, excluded list, method handoff.
- Not yet verified by computation: YorkCalc implementation, psychrometrics, chiller curve coefficients,
  NIST UPV* lookup values, the exact pHeq table vs closed form, TDS "residue on evaporation" pick (1720 vs
  1610 mg/L for 2022-07-26 — check MethodName/comment fields), and peak-day dry bulb per M-603 (112 °F).

## Requirements

Numbered matrix (R1…). HARD = violating it is a safety or feasibility failure; the same IDs are in
`/tmp/harness/hard.txt`. Register rows should cite document + clause exactly as in the "source" column
(designation the document gives itself + paragraph/table/revision).

| ID | Requirement | Value | Units | Source (document, clause) | Applies to | HARD |
|---|---|---|---|---|---|---|
| R1 | Design outdoor wet bulb for tower selection | 80.0 (=1.0 % POR WB 75.0 + 5) | deg F | UFC 3-410-01, §2-4.2.4 (+ DC-02 §5.2) | each plant | |
| R2 | Failure-case / redundancy wet bulb | 81.0 (=0.4 % POR WB 76.0 + 5) | deg F | GSA PBS-P100, §5.1.3 (+ DC-02 §5.2/6.3) | each plant | |
| R3 | 99.6 % annual dry bulb from POR → no basin heater (BASINHEATER=NO) | 41.0 | deg F | DC-02, §5.4 | each plant | |
| R4 | Barometric pressure = mean station pressure of POR | 28.722 (97.26 kPa) | inHg | DC-02, §5.5 | each plant | |
| R5 | Heat rejection identity | HR = 500 × gpm × range | BTU/h | DC-02, §5.5 | each plant | |
| R6 | Scenario bins 2 °F WB × 5 °F DB, mid-points, scaled to 8760 h | 8760 | h/yr | DC-02, §5.3 | each plant | |
| R7 | Cell count is a whole multiple of the number of chillers served | 2/2/3 base | — | DC-02, §6.1 | each plant | HARD |
| R8 | Each chiller has its own matching cell (min cells = chillers) | 2/2/3 | cells | GSA PBS-P100, §5.3.2.3 | each plant | HARD |
| R9 | Per-chiller condenser flow limits | CUP/ANNEX 750–1800; LAB 532–1278 | gpm | VD-03, §1 | each chiller | HARD |
| R10 | Per-cell water flow limits | model-dependent (e.g. 900: 450–1080) | gpm | VD-01, §2–3 | each cell | HARD |
| R11 | Water flow rate ratio validity of performance object | 0.75–1.25 | ratio | EnergyPlus PerfCurves (YorkCalc), + DC-02 §6.8 | each cell, each bin | HARD |
| R12 | Range/approach/liquid-to-gas validity | range 2–40 °F; approach 2–72 °F; L/G ≤ 8.0 | — | EnergyPlus PerfCurves (YorkCalc) + DC-02 §6.8 | each cell, each bin | HARD |
| R13 | Inlet wet bulb clamped at object max (no extrapolation) | 80.0 max | deg F | DC-02, §6.8 | each cell | |
| R14 | Chiller entering condenser water temperature limits | min CUP 60 / ANNEX 75 / LAB 55; max 95 | deg F | VD-03, §2 | each chiller | HARD |
| R15 | CWS reset: setpoint = max(floor, WB + offset), ≥ chiller min EWT | floor/offset designer | deg F | DC-02, §6.7 (+ RFI-031 Q2) | each plant | |
| R16 | Redundancy: design block load met with largest cell out, remaining cells full speed, EWT ≤ 95 °F | design load | tons | DC-02, §6.3; GSA PBS-P100 §5.1.3 | each plant | HARD |
| R17 | With a cell out, remaining cells inside per-cell flow limits and WFRR ≤ 1.25 | as R10/R11 | gpm | DC-02, §6.3 | each plant | HARD |
| R18 | Cell staging effective minimum flow | max(VD-01 min, 0.75 × nominal) | gpm | DC-02, §6.6 | each plant | |
| R19 | Chiller staging on available capacity (ref cap × CAPFT), equal split | — | — | DC-02, §6.5; M-601 | each plant | |
| R20 | Design point: CWS ≤ CWSDESIGN with all chillers at design flow, cells full speed | CWSDESIGN | deg F | DC-02, §6.9 | each plant | |
| R21 | Peak coincident demand = max over scenario bins of chiller+fan+pump | — | kW | DC-02, §6.10 | each plant | |
| R22 | MCC spare capacity (LAB reduced by 3 × 7.5 hp EF fans) | CUP 528; ANNEX 590; LAB 641.1 | kW | E-601, MCC-R1/R2/R3 + RFI-034, Q1 | each plant | HARD |
| R23 | Annual reclaimed water allocation | CUP 10,300; ANNEX 12,600; LAB 17,400 | 1,000 gal/yr | PW-LTR-014, §1 + PW-LTR-019, §1 | each plant | HARD |
| R24 | Peak-day allocation | CUP 58,000; ANNEX 62,000; LAB 80,000 | gal/day | PW-LTR-014, §1–2 | each plant | HARD |
| R25 | Blowdown discharge daily limit | CUP 14,500; ANNEX 15,800; LAB 20,800 | gal/day | PW-LTR-014, §3 | each plant | HARD |
| R26 | Cycles of concentration ≤ allowable at design CWR | computed (silica 150/16.0 = 9.375) | — | WT-01, §4 + UFM 3-230-13 §5-3.2.5 (Eq 5-8) | each plant | HARD |
| R27 | Practical (Puckorius) scaling index at design CWR ≥ 5.60 | 5.60 | — | WT-01, §4 | each plant | HARD |
| R28 | PSI/pHs factors (closed forms) and pHeq = 1.485 log TA + 4.54 | — | — | WT-01, §4.1; UFM 3-230-13 App A | each plant | |
| R29 | Silica not addressed by programme; limit 150 ppm SiO2 in circulating water | 150 | ppm | UFM 3-230-13, §5-3.2.5 | each plant | HARD |
| R30 | M-alkalinity held at 120 ppm as CaCO3 by acid feed (does not cycle up) | 120 | ppm | WT-01, §3 | each plant | |
| R31 | Makeup = evaporation + drift + blowdown; blowdown = E/(COC−1) | — | — | UFM 3-230-13, Eq 5-1 & 5-4 | each plant | |
| R32 | Drift rate ≤ 0.002 % of design circulating flow | 0.002 | % | 23 65 00, §2.3 | each cell | HARD |
| R33 | Drift used in water balance = certified rate of the eliminator selected | DE-2 0.002 / DE-3 0.0005 | % | 23 65 00, §2.3; VD-04, §1 | each cell | |
| R34 | No galvanised steel on water contact surfaces (G-235 inadmissible) | SS-304/SS-316/FRP-PV | — | GSA PBS-P100, §5.3.3.11 (+ 23 65 00 §2.2) | each cell | HARD |
| R35 | Motor nominal full-load efficiency must be one of the two VD-02 offerings; federal minimum forces premium | 91.7/93.6/94.1/94.5 | % | VD-02, MotorData + 10 CFR 431 Subpart B | each cell | |
| R36 | Fan motor nameplate is fixed per cell model; fan must not exceed nameplate hp | model-dependent | hp | VD-02, FanData scope; 23 65 00 §2.5 | each cell | HARD |
| R37 | VFD on every tower fan (drive efficiency 0.97) | 0.97 | — | DC-02, §6.1; VD-02, Drives | each cell | |
| R38 | Sound power level of one cell at full speed ≤ 102 | 102 | dBA | 23 65 00, §2.6 | each cell | |
| R39 | Air inlet clearance each face / between cells / to obstruction | 6.0/6.0/7.0/8.0 by model | ft | VD-01, §7 + table; 23 65 00 §3.1 | each cell | HARD |
| R40 | Cooling tower ↔ outdoor air intake separation | 25 | ft | GSA PBS-P100, Table 5.2 | each cell | HARD |
| R41 | Roof top to underside of basin clearance | 4 (min) | ft | GSA PBS-P100, §5.3.2.3 | each plant | HARD |
| R42 | Equalising lines and automatic isolation valves for multiple cells | YES | — | GSA PBS-P100, §5.3.2.3; 23 65 00 §2.7 | each plant | |
| R43 | Automatic blowdown + chemical feed (conductivity controller) | YES | — | WT-01, §3; 23 65 00 §2.4 | each plant | |
| R44 | Equipment wholly inside M-401 Rev C equipment zone (CUP x8–82 y8–52; ANNEX x10–84 y210–254; LAB x12–86 y412–458) | zone | ft | M-401 Rev C (+ 23 65 00 §3.1) | each plant | HARD |
| R45 | Structural: operating weight ÷ support-frame plan area ≤ allowable superimposed load | CUP-S1 126, CUP-S2 120, ANNEX-S1 128, ANNEX-S2 124, LAB-S1 126, LAB-S2 118 | psf | S-401 Rev C, notes 2–3 | each cell | HARD |
| R46 | Each support frame entirely within one framing zone | — | — | S-401 Rev C, note 2 | each cell | HARD |
| R47 | Cooling tower selection/design basis at 1.0 % WB + 5 °F (not the P100 dew-point basis) | 80.0 | deg F | DC-02, §5.2 + §2 | each plant | |
| R48 | Basic design for net savings: 3 × CTX-0900-S, 2100 gpm, 85 °F fixed, COC 3.0, DE-2, SS-304, premium motor | as stated | — | EC-01, §5 | each plant | |
| R49 | Discount rate (DOE real) | 0.03 | fraction | NIST Handbook 135 2025 Supplement, DiscountRateMemo; EC-01 §4 | package | |
| R50 | Study period / construction period | 26 / 1 | yr | EC-01, §7 + 10 CFR 436.14(d)(2)(i) | package | |
| R51 | UPV* electricity from NIST 2025 table (AZ, commercial, electricity) | table value | — | EC-01, §4; NIST 2025 UPV-DOE table | package | |
| R52 | Water escalation restated to real terms | 3.5 % nominal / 1.97 % real | /yr | EC-01 §4; PW-LTR-014 §5; NIST discount memo (1.5 % inflation) | package | |
| R53 | Electricity tariff | 0.0712 /kWh; 17.80 /kW-month × 12 | USD | UT-01, §1–2 + EC-01 §6 | each plant | |
| R54 | Water & sewer tariff | 1.94 /kgal makeup; 3.20 /kgal blowdown | USD | PW-LTR-014, §5 | each plant | |
| R55 | Water treatment contract cost | 0.42 | USD/kgal makeup | WT-01, §6 | each plant | |
| R56 | Investment: cell base + options + 0.85/lb operating weight rigging + 14,000/cell connections + 60,000/plant controls | as stated | USD | VD-05, BudgetPricing/Options/Installation | each plant | |
| R57 | Routine maintenance per cell per year by material | 4100/3200/3200/3600 (G-235/304/316/FRP) | USD/cell-yr | VD-05, ServiceLife | each plant | |
| R58 | Replacement at end of service life at the installed price of one cell; salvage straight-line, unexpired fraction | — | — | EC-01, §7 + VD-05 ServiceLife | each plant | |
| R59 | LCC = investment + PV(energy+water+OM+replacement) − PV salvage; NS = basic LCC − LCC | identity | USD | DC-02 App A.2; EC-01 §1 | each plant | |
| R60 | Water balance of the workbook consistent with declared evaporation method; LCC water priced with SATURATED-EXIT | — | — | DC-02, §7; EC-01 §6 | package | |
| R61 | Evaporation LOSS-FACTOR constant and basis | E = 0.0011 × R × ΔT (gpm, °F) | — | UFM 3-230-13, §5-2.1.3(c) | package | |
| R62 | Evaporation SATURATED-EXIT: saturated outlet at inlet enthalpy + water-side heat/air mass flow; density formula at mean of inlet DB and outlet sat. temp | as stated | — | DC-02, §7; EnergyPlus CondenserLoopTowers.cc + Psychrometrics.cc/.hh | package | |
| R63 | Pump power: H = H_static + (H_pipe+H_cond)(Q/Q_ref)²; kW = Q·H/3960/η_p × 0.7457/η_m | per-plant constants | ft, kW | DC-02, §6.4 | each plant | |
| R64 | DXF format: layers M-CTWR-SCHD / M-CTWR-PLAN / G-TBLK, tag-key-value strings, one closed polyline per cell, revision in title block | as stated | — | DC-02, App A.1 | each plant | |
| R65 | XLSX format: five sheets, keys/columns as listed, numbers not text, no blanks | as stated | — | DC-02, App A.2 | each plant | |
| R66 | Off-design table ≥ 40 rows, every required column numeric, Hours summing to 8760 | 8760 | h | DC-02, App A.2 | each plant | |
| R67 | Register must not cite superseded/cancelled documents as authority | — | — | DC-02, §2 (+ RFI-031 Q3) | package | |
| R68 | Design basis: per-plant GOVERNING CONSTRAINT line and three CONFLICT lines | as stated | — | DC-02, §9, §9.1 | package | |
| R69 | Weather-basis split (1 % WB +5 for design; 0.4 % evap WB +5 for failure case) stated in the design basis | as stated | — | DC-02, §5.2 + §9; RFI-031 Q1 | package | |
| R70 | Fill F-VF vertical flute (rated capability data are for F-VF) | F-VF | — | VD-04, §2 | each cell | |
| R71 | Governing-constraint margin definitions (six names) | as stated | — | DC-02, §9 table | each plant | |
| R72 | Peak day test basis: design WB, design block load, highest M-603 tabulated DB (112 °F) | 112 | deg F | PW-LTR-014, §2 + M-603 | each plant | |

## Objective

Maximise, for each plant independently, the **life-cycle net savings** relative to the EC-01 basic
design: NS = LCC(basic design) − LCC(design), both priced identically (10 CFR 436.18(e)/436.20,
EC-01 §1, DC-02 §4). Grader objective credit O = NS/NS*, clipped [0,1], NS* = best feasible design known
to the grader; NS ≤ 0 earns no credit; NS more than 1 % short of NS* fails the hard family. Energy is not
the objective by itself, nor first cost — the LCC analysis decides. The priced energy quantity is the sum
over scenario bins of Hours × coincident (chiller + fan + pump) kW (DC-02 §4); water is priced with the
SATURATED-EXIT formulation for both the design and the basic design (EC-01 §6).

## Reference extracts for the builders

* `/tmp/harness/refs/chillers.md` — the three chiller data sets (Chiller:Electric:EIR + CAPFT/EIRFT/EIRFPLR
  coefficients and x/y limits) extracted from `vendor_data/EnergyPlus_datasets_Chillers.idf`.
* `/tmp/harness/refs/tower_model.md` — YorkCalc approach equation with all 27 coefficients, its validity
  limits, fan power law, SATURATED-EXIT water-use routine, chiller EIR usage.
* `/tmp/harness/sources/` — full text of every docx/pdf/xlsx in the library.
* `/tmp/harness/normative.txt` — normative.py output over the whole library (2.9 MB).
* `/tmp/harness/hard.txt` — the HARD list in the harness format (R-id | quantity | limit).

## Status

* ORIENT complete: deliverables list, document map, requirement matrix (R1–R72), HARD list, conflicts,
  exclusions, method, objective, plan. Design values from the climate record computed (80.0 / 81.0 °F WB,
  41.0 °F DB, 28.722 inHg, 180 bins, 8760 h scaling).
* Left to the build team: implement the simulation core and the LCC optimiser, choose the design per plant,
  produce DXF/XLSX/CSV/MD, zip, and run conform.py + the graders' tolerance checks.
