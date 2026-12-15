# ORIENT notes — Condenser water heat rejection replacement (Papago Federal Center)

Task root: `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/`
Deliverable: `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`

Source text extracts: `/tmp/harness/sources/*.txt` (one per document; all DOCX/XLSX + key PDFs).
Normative sentences: `/tmp/harness/normative.txt`

---

## Deliverables

One archive: `output/submission.zip`. Inside, at the archive root (flat):

| file | format | content |
|---|---|---|
| `CT_SCHEDULE_CUP.dxf`, `CT_SCHEDULE_ANNEX.dxf`, `CT_SCHEDULE_LAB.dxf` | DXF (R2000+; plan units FEET, coordinates of M-401 Rev C) | 3 layers read: `M-CTWR-SCHD`, `M-CTWR-PLAN`, `G-TBLK` |
| `CT_CALC_CUP.xlsx`, `CT_CALC_ANNEX.xlsx`, `CT_CALC_LAB.xlsx` | XLSX, exactly 5 sheets: `DesignPoint`, `OffDesign`, `WaterBalance`, `Energy`, `LifeCycleCost` | see below |
| `constraint_register.csv` | CSV header `id,document,clause,requirement,value,items_bound` | every requirement applied |
| `design_basis.md` | prose + exact lines | `GOVERNING CONSTRAINT <plant>: <name> (relative margin <value>)` ×3 and `CONFLICT <n>: ADOPTED <document> <clause> \| SET ASIDE <document> <clause>` ×3 |

### `CT_SCHEDULE_P.dxf`
* **`M-CTWR-SCHD`** — one TEXT/MTEXT per scheduled field, string `<TAG> <KEY> <VALUE>`.
  * `<TAG>` = `CT-1`...`CT-n` (one set per installed cell, all identical) and `PLANT`.
  * cell keys: `MODEL, GPM, FANHP, MOTOREFF, MOTORPOLES, MOTORENCL, ELIMINATOR, DRIFT, MATERIAL, OPWEIGHT, SOUNDLW`
  * plant keys: `CELLS, GPMTOTAL, WBDESIGN, CWSDESIGN, RANGEDESIGN, APPROACHDESIGN, CWSMIN, CWSOFFSET, COC, BASINCLR, EVAPMETHOD, BASINHEATER, BLOWDOWNCTRL, EQUALIZING`
  * values plain numbers or keywords; NO units in the value. `EVAPMETHOD` ∈ {SATURATED-EXIT, LOSS-FACTOR}; `BASINHEATER`, `BLOWDOWNCTRL`, `EQUALIZING` ∈ {YES,NO}.
  * GPM = GPMTOTAL / CELLS (flow per cell with all cells in service).
* **`M-CTWR-PLAN`** — one closed LWPOLYLINE per installed cell = rectangular plan outline of that cell's support frame, in M-401 Rev C plan coordinates (the sheet draws all three plants, each on its own origin). Count = CELLS exactly.
* **`G-TBLK`** — title block carrying a revision.

### `CT_CALC_P.xlsx`
* `DesignPoint` (key in col A, value col B, numeric):
  `DesignWetBulb_F, DesignLoad_tons, HeatRejection_BTUH, CWFlow_gpm, Range_F, Approach_F, CWS_F, CWR_F, WaterFlowRatio, CellsInService, RedundancyWetBulb_F, RedundancyCapacity_tons, DryBulb996_F`
* `OffDesign` table (header row + ≥40 data rows, all 17 columns numeric, covering whole year, `Hours` sums to 8760):
  `WetBulb_F, DryBulb_F, Hours, Load_tons, ChillersOn, CellsOn, CWFlow_gpm, AirFlowRatio, FanPLR, Range_F, CWS_F, CWR_F, ChillerkW, FankW, PumpkW, TotalkW, Makeup_gpm`
* `WaterBalance`:
  `EvaporationMethod` (`saturated-exit` or `loss-factor`; must agree with DXF EVAPMETHOD), `AnnualEvaporation_kgal, AnnualDrift_kgal, AnnualBlowdown_kgal, AnnualMakeup_kgal, PeakDayMakeup_gal, CyclesOfConcentration, MaxAllowableCOC, ScalingIndexAtCWR`
* `Energy`:
  `AnnualChillerEnergy_kWh, AnnualFanEnergy_kWh, AnnualPumpEnergy_kWh, AnnualPlantEnergy_kWh, PeakCoincidentDemand_kW, MCCSpareCapacity_kW`
* `LifeCycleCost`:
  `DiscountRate, StudyPeriod_yr, ConstructionPeriod_yr, UPVStarElectricity, UPVStarWater, UPVNonFuel, Investment_USD, AnnualEnergyCost_USD, AnnualWaterCost_USD, AnnualOMCost_USD, PVEnergy_USD, PVWater_USD, PVOM_USD, PVReplacement_USD, PVSalvage_USD, LCC_USD, BasicDesignLCC_USD, NetSavings_USD`

Fixed definitions from the brief (schema contract):
* `PeakCoincidentDemand_kW` = max over the **scenario bins only** of (chiller + tower fan + CW pump kW). Design point and redundancy case do NOT enter it.
* `DesignPoint` = what the selected equipment **achieves** at the design point (achieved range/approach/CWS/CWR/WaterFlowRatio), not the scheduled target. DXF carries the scheduled (possibly conservative) values.
* Cell-row `GPM` = GPMTOTAL ÷ CELLS always, even where staging isolates a cell at some bins.

### `design_basis.md` exact lines
* `GOVERNING CONSTRAINT CUP: <name> (relative margin <value>)` etc. `<name>` ∈ {`water allocation`, `electrical capacity`, `roof area`, `structural capacity`, `condenser flow limit`, `tower capability`}; must be the smallest of the six recomputed margins (tie 0.004); accepted if within 0.004 of margin computed from workbook-reported peak demand, annual makeup, design supply.
* `CONFLICT 1: ADOPTED <doc> <clause> | SET ASIDE <doc> <clause>`
* `CONFLICT 2: ...` (water treatment edition)
* `CONFLICT 3: ...` (roof plan revision)
* also must state weather basis used + clause, and evaporation formulation used.

---

## Grading (quoted from the task brief)

* Score per plant = 0.4·p + 0.6·[h = 1]·O, where p = fraction of the **28 families** that count, h = fraction of the **15 hard families** that count; a family counts when the plant passes it AND the register carries the hard requirements that govern it. Hard failure withholds objective credit.
* O = NS / NS* clipped to [0,1]; NS = net savings vs the EC-01 basic design; NS* = best compliant design known to grader. A design with no net savings earns no objective credit. A plant whose NS falls **more than 1 % short of NS*** fails the hard family "highest net savings".
* Task score = mean over graded plants. Unparseable schedule/workbook scores 0.
* Register: recall ≥ 70 % of hard requirements matched on **document + clause**; a single row whose **document** cell cites a superseded/cancelled document as authority **fails the register family**; recording that a document is superseded while naming the governing one is not such a row; citing a standard an adopted document itself brings in is fine. `value` column not scored. Extra correct rows neutral.
* Tolerances (workbook vs grader recomputation of own design): annual plant energy, peak demand, annual makeup & other water-balance quantities 10 % (drift 30 % or 1,000 gal); heat rejection & range 5 %; design load & CW flow 1 %; MCC spare capacity 1 %; design wet bulb 0.3 °F; redundancy wet bulb & 99.6 % dry bulb 1 °F; cells in service exact; design supply temp & approach "anywhere between what the selected cells achieve and the conservative scheduled value" ± max(0.8 °F, 10 %); water flow rate ratio 0.03; redundancy capacity 6 % (≥20 tons); component energies sum to plant energy 2 %; off-design Hours sum to year 2 %; top-3-hours bins: total kW 10 %, supply temp ± max(0.8 °F, 10 % of that bin's approach).
* LifeCycleCost tolerances: discount rate 0.0001 (fraction or %), periods exact, electricity & non-fuel factors 0.5 %, water factor 1 %; investment 1 %; annual costs and PVs 10 %; replacement & salvage PV 5 % or $5,000; LCC 5 %; basic design LCC 3 %; net savings max(25 % of NS, 1 % of basic-design LCC); LCC = investment + PVs − salvage within 1 %; NS = basic LCC − LCC within 1 %.
* COC: may not exceed allowable cycles at design CWR; value written to 2 decimals accepted up to 0.01 above.
* Objective families are gated by hard families.

---

## Requirements matrix (see also /tmp/harness/hard.txt)

### Adopted / governing documents (DC-02 §2 Table 1)
| document | status |
|---|---|
| UFC 3-410-01 HVAC Systems (28 Jul 2025, Ch.1) | adopted in full — outdoor design conditions for sizing, mechanical code amendments |
| GSA PBS-P100 Facilities Standards (2024) | adopted in full — agency facilities standard: plant configuration, redundancy, siting separations, materials, roof-mounted equipment |
| UFM 3-230-13 Industrial Water Treatment (5 Feb 2026) | adopted — treatment programme, water balance, scaling indices |
| UFC 3-230-13 (2023) | **SUPERSEDED** by UFM 3-230-13 — reference only, DO NOT CITE |
| UFC 3-400-02 Engineering Weather Data (2018 C2) | **CANCELLED** — reference only, DO NOT CITE |
| 10 CFR Part 431 Subpart B | applies to motors furnished |
| 10 CFR Part 436 Subpart A | adopted — LCC selection methodology |
| EC-01 Life-Cycle Cost Analysis Criteria Rev 0 | adopted — base date, schedule, basic design, cost data, study period |
| Annual Supplement to NIST Handbook 135, 2025 edition (NISTIR85-3273-40 V2.xlsx) | adopted — discount rate & PV factors (10 CFR 436.14) |
| NIST IR 85-3273-39 (2024 edition) | **SUPERSEDED** by 2025 data release — explanation only; none of its rates/factors/examples may be used |
| EnergyPlus source (CondenserLoopTowers.cc, ChillerElectricEIR.cc, Psychrometrics.cc/.hh, CurveManager.cc) + datasets (Chillers.idf, PerfCurves.idf) | adopted simulation basis |
| DC-02 Rev 3 itself | supersedes DC-02 Rev 2 in its entirety |
| M-401 Rev B | SUPERSEDED by Rev C (conflict 3) |
| M-601 Rev C | current (supersedes Rev B) |
| E-601 Rev C | current |
| VD-01/VD-02/VD-03/VD-04/VD-05 | reviewed submittals, current |
| PW-LTR-014 + PW-LTR-019 Amendment 1 | current; Amendment 1 cuts ANNEX annual allocation to 12,600 kgal/yr |
| UT-01 | current electric rate confirmation |
| WT-01 Rev 1 | current treatment programme |
| RFI-031, RFI-034 | current (answers) |
| 23 65 00 Cooling Towers project spec | current |
| 23 25 00 HVAC Water Treatment excerpt | **closed hydronic systems only** — NOT the condenser water programme (explicitly excluded) |

### The three documented conflicts (DC-02 §9.1 Table 5)
1. Outdoor design condition for **cooling tower selection**: PBS-P100 §5.3.1 says 0.4 % dew point + MCDB; UFC 3-410-01 §2-4.2.4 (and DC-02 §5.2) say 1.0 % annual wet bulb + 5 °F adder. DC-02 §2 allocates "outdoor design conditions for equipment sizing" to UFC 3-410-01. → **ADOPTED UFC 3-410-01 2-4.2.4 | SET ASIDE GSA PBS-P100 5.3.1** (decide at write time, but this is the clear reading; RFI-031 Response 1 confirms: size on the HVAC criteria basis (1.0 % WB + adder); failure case on the PBS-P100 "0.4 % evaporation design wet bulb" basis with the same adder).
2. Water treatment edition: **ADOPTED UFM 3-230-13 (2026) | SET ASIDE UFC 3-230-13 (2023)**.
3. Roof mechanical plan revision: **ADOPTED M-401 Rev C | SET ASIDE M-401 Rev B**.

### Key numeric requirements

**Climate basis (DC-02 §5)**
- Station: NCEI LCD record of the airport station serving the site = **PHOENIX AIRPORT (72278023183)**, three complete calendar years in library: **2022, 2023, 2024**. (Tucson 2024 file is NOT the POR.)
- Only report types **FM-15 or FM-16** count as observations; daily/monthly summary rows excluded (NCEI doc).
- Percentile = value exceeded that % of observations over whole POR, single annual population.
- 1.0 % annual wet bulb (design) **+ 5 °F** (UFC 3-410-01 §2-4.2.4) → `WBDESIGN`.
- Failure-case / redundancy WB: PBS-P100 §5.1.3 "0.4 % evaporation design wet bulb" + same 5 °F adder → `RedundancyWetBulb_F`.
- 99.6 % annual dry bulb from POR → `DryBulb996_F`. Freeze protection (basin heater + heat-traced makeup) required only if 99.6 % DB ≤ 32 °F (Phoenix → probably NO).
- Scenario bins (§5.3): WB in **2 °F** bins, DB in **5 °F** bins; bin mid-points; counts scaled so bins total **8760 h/yr**; load from M-603 at bin DB (linear interp, hold ends); if DB mid < WB mid then DB := WB mid; bin edges at whole multiples of bin width from 0 °F; lower edge belongs to bin (mid = lower + half width).
- Barometric pressure = **mean station pressure of governing POR** (not sea level/standard). Use `HourlyStationPressure` of FM-15/16 obs.
- Water 8.33 lb/gal, 1.0 BTU/lb·°F: **HeatRejection [BTU/h] = 500 × gpm × range [°F]**.

**Plant configuration (DC-02 §6)**
- §6.1: all cells of a plant one model/size, identical fan, motor, eliminator, material. Every fan motor on a VFD. **Number of cells must be a whole multiple of the number of chillers served** (CUP 2 chillers → cells multiple of 2; ANNEX 2 → multiple of 2; LAB 3 → multiple of 3).
- §6.2: each chiller has a dedicated constant-speed CW pump. Design flow = all chillers running; flow with n chillers = n/N × design flow. Per-chiller flow within VD-03 limits; per-cell flow within VD-01 limits.
  - VD-03 (per machine): CUP/ANNEX **750–1800 gpm**, LAB **532–1278 gpm**.
  - VD-01 (per cell): min = 0.5 × nominal, max = 1.2 × nominal: CTX-0600 300–720; CTX-0900 450–1080; CTX-1350 675–1620; CTX-1800 900–2160 gpm.
- §6.3 redundancy: meet design block load with largest single cell out of service, at failure-case WB (0.4 % evap WB + 5 °F), remaining cells full fan speed, entering CW temp ≤ machines' published max (95 °F, VD-03). With a cell out, design flow unchanged (all chillers running) → remaining cells carry it; per-cell flow must be within VD-01 limits AND within performance object's water flow rate ratio limits. NO clamping of flow ratio (clamping applies to inlet WB only).
- §6.4 pump power: H = H_static + (H_pipe + H_condenser)·(Q/Q_ref)²; shaft hp = Q·H/(3960·η_pump); electrical kW = shaft hp × 0.7457 / η_motor. Per-plant constants in DC-02 Table 3:
  - CUP: Q_ref 1500, H_static 24, H_pipe 26, H_cond 21, η_pump 0.78, η_motor 0.945
  - ANNEX: 1500, 21, 23, 21, 0.77, 0.945
  - LAB: 1065, 27, 29, 19, 0.77, 0.945
  Q = flow through ONE pump (per chiller).
- §6.5 chiller staging: smallest number of machines whose **available capacity** at the operating LCWT and ECT meets block load; load divided equally. Available capacity = reference capacity × CAPFT curve at the operating point. Max PLR is NOT applied to this capacity test.
  - Reference capacities from M-601: CH-A 500 tons, CH-B 500 tons, CH-C 425 tons.
  - Max PLR (independent limit): CH-A 1.06, CH-B 1.03, CH-C 1.05. Min PLR: 0.2 (A/B), 0.11 (C).
- §6.6 cell staging: distribute to every installed cell unless per-cell flow < effective min = max(VD-01 min per cell, flow at performance object's minimum water flow rate ratio). Then isolate cells one at a time until per-cell flow ≥ effective min. Fans of cells in service modulate together.
- §6.7 CWS control: setpoint = max(scheduled floor CWSMIN, outdoor WB + CWSOFFSET), never below chiller minimum entering CW temp (CUP 60 °F, ANNEX 75 °F, LAB 55 °F). Fans modulate per EnergyPlus variable-speed tower: full speed when setpoint can't be met, free convection when fans not needed, min speed cycling below that. CW bypass valve holds setpoint so CWS never falls below setpoint.
- §6.8 validity: water flow rate ratio within performance object's limits (CurveManager clamps inputs → out-of-limit = unsubstantiated); range, approach and liquid-to-gas ratio limits apply at every scenario. Inlet WB is clamped to the object's range (WB limit NOT tested; design WB lands on max).
- §6.9 design point: at design WB + design block load, all chillers running at design flow, cells in service at full fan speed: cells deliver CWS ≤ CWSDESIGN and chillers carry design block load at that ECT. Validity limits apply at the design point too. Schedule may be conservative.
- §6.10 peak coincident demand: max over scenario bins only of chiller+fan+pump electrical demand. Basin heaters, controls, lighting excluded.

**Water (DC-02 §7)**
- Two evaporation formulations: **SATURATED-EXIT** (EnergyPlus tower water-use routine; rho formula given) or **LOSS-FACTOR** (UFM 3-230-13 ch.5 rule of thumb: ~1 % of recirculating rate per 10 °F drop → E = 0.01·R·ΔT_F/10 = R·ΔT/1000; worked example 5000 gpm × 14 °F → 72 gpm stated; condensed E = R·ΔT·0.0018 [°C], E = R·ΔT ÷ 555 [°C]).
- Whichever declared must be used consistently (WaterBalance + DXF EVAPMETHOD).
- **EC-01 §6**: the water quantities PRICED in the life-cycle cost analysis are those of the SATURATED-EXIT formulation for proposed and basic design alike; allocation & discharge limits of PW-LTR-014 are checked in the formulation the workbook declares.

**Water chemistry (WT-01 + UFM 3-230-13)**
- Analysis of record: most recent COMPLETE analysis in WQP file = **2022-07-26** (nwisaz.01.02200426). (2021-04-05 is complete but superseded; 2023 visits are field-parameter-only, incomplete.)
  - Ca (dissolved) = **109 mg/L as Ca** → Ca hardness = 109 × 2.497 = **272.17 ppm as CaCO3**.
  - Alkalinity (dissolved) = 195 mg/L CaCO3 (makeup), but circulating M-alkalinity held at **120 ppm as CaCO3** by acid feed (does not cycle up).
  - TDS of record = **1720 mg/L** (measured residue on evaporation, ROE 180 °C by weight); NOT the 1610 computed value, NOT 2.34 tons/ac-ft / 308 tons/day.
  - Sulfate (dissolved) = **205 mg/L as SO4**.
  - Silica (dissolved) = **16.0 mg/L as SiO2**.
  - (Hardness, Ca, Mg = 470 mg/L CaCO3 is TOTAL hardness — must not be used for calcium hardness.)
- Circulating: TDS and Ca hardness cycle up ∝ COC; alkalinity fixed 120; pH 8.0–8.6.
- Silica limit (UFM Eq 5-8): COC ≤ 150 / 16.0 = **9.375**.
- CaCO3 index limit (PSI, Appendix A): PSI = 2·pHs − pHeq ≥ **5.60** (WT-01 supplier qualification).
  - pHs = 9.30 + A + B − (C + D); A = (log10 TDS − 1)/10; C = log10(Ca hardness) − 0.4; D = log10(M-alk 120); B from Table A-2 (linear interpolation) at **design CWR** (the CWR the DesignPoint sheet reports).
  - pHeq = 1.485·log10(TA) + 4.54 (with TA = 120) = 7.6276.
  - first-pass: max COC by PSI ≈ 3.9 at CWR ≈ 100 °F (recompute exactly).
- MaxAllowableCOC = min(silica limit, CaCO3 index limit). Calcium sulfate, calcium phosphate and the rough CaCO3 formula are NOT controlling (programme addresses CaCO3 and CaSO4; orthophosphate < 10 ppm).
- Treatment programme cost: $0.42 per 1,000 gal makeup (WT-01 §6), inflation only.
- PW-LTR-014 allocations (annual kgal/yr, peak day gal/day, blowdown gal/day):
  - CUP 10,300 / 58,000 / 14,500
  - ANNEX **12,600** (amended by PW-LTR-019) / 62,000 / 15,800
  - LAB 17,400 / 80,000 / 20,800
  - Peak day tested as 24 h at design-day condition: design WB + design block load + highest tabulated DB of the block-load schedule (dry bulb where the design block load is reached).
  - Rates: reclaimed water $1.94/kgal makeup; sewer $3.20/kgal blowdown (1 Oct 2025). Forecast +3.5 %/yr then-current (includes general inflation).
  - Annual allocation covers evaporation + drift + blowdown (all makeup).

**Electrical (E-601 + RFI-034)**
- MCC spare capacity available to the new plant: MCC-R1 528 kW, MCC-R2 590 kW, MCC-R3 **660 kW minus the three new exhaust fans** (EF-L7/L8/L9: 7.5 hp, 4-pole, TEFC, η_motor 91.7 %, VFD η 0.97 at rated load, continuous at full nameplate, coincident at every hour). Fan input = 7.5 hp × 0.7457 / (0.917 × 0.97) = 6.283 kW each → 18.85 kW total → MCC-R3 spare = 660 − 18.85 = **641.15 kW**. (Verify exact: 7.5*0.7457=5.59275 kW shaft; /0.917 = 6.0990; /0.97 = 6.2876 kW each; ×3 = 18.863 → 641.14 kW.)
- Bus rating at 80 % continuous loading: given as 798.1 / 798.1 / 1064.2 kW (do not recompute).
- Spare capacity is the coincident electrical demand limit for the whole new plant (chillers + tower fans + CW pumps).

**Cooling tower submittal VD-01 (CTX Series C)**
| model | nominal gpm | min | max | fan hp | design bhp | design cfm | plan ft | op wt lb | ship wt | clearance ft | sound dBA |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CTX-0600-S | 600 | 300 | 720 | 20 | 18.4 | 78,000 | 10×20 | 23,400 | 13,100 | 6.0 | 94 |
| CTX-0600-H | 600 | 300 | 720 | 15 | 13.2 | 90,000 | 10×26 | 32,300 | 18,200 | 6.0 | 91 |
| CTX-0900-S | 900 | 450 | 1080 | 30 | 27.6 | 117,000 | 12×24 | 33,600 | 19,000 | 6.0 | 97 |
| CTX-0900-H | 900 | 450 | 1080 | 20 | 18.4 | 135,000 | 12×32 | 47,600 | 26,900 | 6.0 | 93 |
| CTX-1350-S | 1350 | 675 | 1620 | 40 | 37.5 | 175,500 | 14×28 | 46,900 | 26,500 | 7.0 | 100 |
| CTX-1350-H | 1350 | 675 | 1620 | 30 | 27.6 | 202,500 | 14×38 | 66,000 | 37,300 | 7.0 | 96 |
| CTX-1800-S | 1800 | 900 | 2160 | 60 | 55.2 | 234,000 | 16×32 | 61,400 | 34,700 | 8.0 | **103** |
| CTX-1800-H | 1800 | 900 | 2160 | 40 | 36.8 | 270,000 | 16×44 | 87,300 | 49,400 | 8.0 | 99 |

- Nominal flow = reference flow of the variable-speed performance object → water flow rate ratio = actual flow / nominal.
- Plan dimension = plan of support frame = area over which operating weight is distributed.
- −H casing = high-efficiency casing: same thermal capability at same flow ratio & air flow ratio; less fan power; more roof area and weight.
- Air inlet clearance must be held on every air inlet face, between adjacent cells, and to any obstruction or equipment-zone boundary.
- Sound power at full fan speed ≤ **102 dB** (23 65 00 §2.6) → CTX-1800-S (103) excluded.
- Drift eliminators (VD-04): DE-1 0.005 %, DE-2 **0.002 %**, DE-3 **0.0005 %** — spec §2.3 requires ≤ 0.002 % → DE-2 or DE-3. Drift ∝ air flow rate ratio; certified rate applies to design flow of the cell.
- Fill F-VF (vertical flute) is the project fill, included, capability data for it.
- Materials (VD-01 §5): G-235 (galvanised), SS-304, SS-316, FRP-PV. **PBS-P100 §5.3.3.11: galvanized steel is PROHIBITED on water contact surfaces** → G-235 excluded. FRP-PV has type 304 SS basin → compliant (verify).
- Sound power levels: also in VD-01 (dBA re 1 pW at full speed).

**Fan / motor (VD-02)**
- Each cell model's fan motor nameplate hp is fixed (see table). Motor poles = 6, enclosure TEFC for all.
- Motor efficiency offerings for each nameplate: premium (15:91.7, 20:91.7, 30:93.6, 40:94.1, 60:94.5) and economy (15:89.5, 20:89.5, 30:91, 40:92.4, 60:93). Only those two values may be scheduled. 10 CFR Part 431 Subpart B applies to motors.
- Fan power ratio vs air flow ratio: table (≈ cube law; FanPowerRatio sheet tabulates 0→0, 1→1). Air flow ratio min controllable = 0.3 (below: fan cycles); free convection air flow ratio = **0.125**. VFD efficiency 0.97. Minimum controllable speed 30 % of design speed; below this the fan cycles. Gear reducer service factor NOT available as fan power; **fan must not draw more than motor nameplate hp** at any operating point.
- Fan shaft power = design bhp × FanPowerRatio(AirFlowRatio) [cube law]; electrical = shaft hp × 0.7457 / (η_motor × η_VFD).

**Chiller submittal VD-03**
| | CUP | ANNEX | LAB |
|---|---|---|---|
| performance data set | ElectricEIRChiller York YT 1758kW/6.28COP/Vanes | ElectricEIRChiller Trane CVHE 1758kW/5.96COP/Vanes | ElectricEIRChiller York YT 1495kW/7.51COP/VSD |
| nominal capacity (tons) | 500 | 500 | 425 |
| rated condenser flow (gpm) | 1500 | 1500 | 1065 |
| min / max condenser flow (gpm) | 750 / 1800 | 750 / 1800 | 532 / 1278 |
| min / max entering CW temp (°F) | 60.0 / 95.0 | 75.0 / 95.0 | 55.0 / 95.0 |
| condenser ΔP at rated flow (ft w.g.) | 21 | 21 | 19 |

**Cooling tower project spec 23 65 00**
- §1.2 CTI STD-201 certification (else ATC-105 field test).
- §2.1 CTX Series C in VD-01, or approved equal of same certified capability, plan dimensions and operating weight.
- §2.2 water contact surfaces comply with agency facilities standard material requirement (PBS-P100 §5.3.3.11: no galvanized steel); dunnage hot-dip galvanized (not a water contact surface).
- §2.3 drift eliminators cellular PVC, removable in sections, certified drift ≤ 0.002 % of design flow.
- §2.4 basin & blowdown: sloped sump, sweeper piping, overflow, drain, makeup with actuated valve & air gap, actuated automatic blowdown valve from conductivity controller, chemical metering pump connections; basin heater & heat-traced makeup only where DC-02 requires.
- §2.5 axial propeller fans, right-angle gear reducers, VFD on each fan motor, TEFC squirrel cage NEMA Design B inverter duty, federal motor efficiency standard; fan ≤ nameplate hp.
- §2.6 sound power ≤ 102 dB re 1 pW at full fan speed.
- §2.7 >1 cell: equalising lines between cold water basins and automatic isolation valves on supply to each cell.
- §3.1 install on S-401 roof framing zones within equipment zone of M-401 Rev C; maintain VD-01 air inlet clearances on every face and between adjacent cells; maintain roof-to-basin-underside clearance required by agency facilities standard.

**PBS-P100**
- §5.1.3 cooling robustness: failure of largest machine evaluated "(for evaporative machines) at the **0.4 % evaporation design wet bulb** temperature at mean coincident dry bulb temperature" → redundancy WB basis.
- §5.3.2.3: **each chiller must have its own matching cooling tower or cell**, condenser, and chilled water pump; multiple cooling towers need equalising lines and automatic control valves; VFDs on tower fans; **minimum 4-foot clearance between top of roof and underside of cooling tower basin** → `BASINCLR` ≥ 4 ft.
- §5.3.3.11: galvanized steel prohibited on water contact surfaces.
- Table 5.2: **cooling tower ≥ 25 ft from outdoor air intakes** (siting).
- §5.3.5.3: TDS cap 1,500 ppm — **does not govern** (reclaimed supply already exceeds; DC-02 §2 excludes it); its alkalinity range is met by acid feed.

**UFC 3-410-01**
- §2-4.2.4: add **5 °F** to the 1.0 % outdoor wet-bulb for sizing open cooling towers / wet closed-circuit cooling towers.
- §2-4.2.1: 1.0 % occurrence dry-bulb + MCWB, 1.0 % humidity ratio + MCDB; (evaporative equipment at 1.0 % occurrence WB + MCDB).
- §2-4.2.3: heating 99 % DB (not adopted for the 99.6 % freeze test — DC-02 §5.4 uses 99.6 %).

**EC-01 economics**
- Base date 1 Oct 2025; constant-dollar; real discount rate (10 CFR 436.14(a)); end-of-year tables.
- 1-year design & construction from base date; beneficial occupancy 1 Oct 2026; investment lump sum at base date; energy/water/OM begin at occupancy and are discounted from there (436.16(c), 436.17(b),(d)).
- Discount rate & PV factors: **2025 edition data release** (NISTIR85-3273-40 V2.xlsx), DOE/FEMP factors, Arizona, commercial general service sector, electricity.
- Basic design (EC-01 §5 Table 1): **each plant 3 × CTX-0900-S, 2,100 gpm, fixed 85 °F (floor 85, offset 0), COC 3.0, DE-2, SS-304, premium efficiency motor**. Evaluated with same simulation basis/bins/staging/control; priced as a proposed design; reference for net savings only.
- Study period: 10 CFR 436.14(d)(2)(i) for mutually exclusive alternatives (i.e. lowest life-cycle cost analysis period of the alternatives...); with service lives from VD-05 ServiceLife: G-235 15 yr, SS-304 25, SS-316 25, FRP-PV 20. Study period = 1 yr (design & construction) + service period. (Check 436.14(d)(2)(i) wording: probably "the minimum of the expected life of the alternative or 25 years"?)
- Replacement at end of service life at installed price of one cell (base price + same options + rigging + connection); plant controls not replaced. Salvage straight-line: replacement cost × unexpired fraction of service life.
- Costs: investment = VD-05 budgetary: cell base price, options, rigging (0.85 $/lb of operating weight), connections (14,000 $/cell), plant controls (60,000 $/plant); electricity = annual plant electrical energy + peak coincident demand added to billing demand of all 12 months (ratchet), demand $17.80/kW-month, energy $0.0712/kWh; basic service charge omitted; water = PW-LTR-014 §5 makeup $1.94/kgal, blowdown $3.20/kgal, escalated at Authority's 3.5 % then-current forecast restated constant-dollar using long-term inflation implied by the governing supplement's DOE discount rates; treatment $0.42/kgal makeup (non-fuel OM, no escalation); routine maintenance per cell per year by material (G-235 4100, SS-304 3200, SS-316 3200, FRP-PV 3600), non-fuel OM.
- UT-01: TOU rider not elected → all kWh at $0.0712; demand $17.80/kW-month; ratchet: plant peak coincident demand added to billing demand of every month (12 months a year).

**Design-basis margins (DC-02 §9 Table 4)**
| name | formula |
|---|---|
| water allocation | (annual allocation − annual makeup) / annual allocation |
| electrical capacity | (spare capacity − peak coincident demand) / spare capacity |
| roof area | (equipment zone area − area occupied by cell supports and their required clearances) / equipment zone area |
| structural capacity | min over cells of (allowable superimposed load − operating weight per unit support area) / allowable superimposed load |
| condenser flow limit | min over the 4 equipment flow limits (VD-03 min/max per machine, VD-01 min/max per cell) of (limit − scheduled value)/limit, on whichever side binds. NOT water flow rate ratio. |
| tower capability | (scheduled design approach − recomputed design approach) / scheduled design approach |

---

## Method (to be filled from the EnergyPlus source)

### Chiller model (ChillerElectricEIR.cc)
- CAPFT, EIRFT, EIRFPLR biquadratic/quadratic curves per chiller; reference capacity 1758.3 kW / 1495 kW; reference COP 6.28/5.96/7.51.
- Available capacity = ReferenceCapacity × CAPFT(T_lchw, T_ect) (clamped).
- PLR = load / available capacity; EIR = EIRFT(T_lchw,T_ect) × EIRFPLR(PLR).
- Power = available capacity × EIR × PLR ... (standard EIR formulation; check source).

### Tower model (CondenserLoopTowers.cc) — variable speed
- Approach correlation: `Tower:VariableSpeed` with coefficients; WB clamp; range/approach/LGR limits; water flow ratio limits; fan power ∝ air flow ratio (cube via fan power ratio curve or exp); free convection; cycling at min speed.

### Psychrometrics
- Saturation pressure over water, humidity ratio from DB/WB, moist air enthalpy, density, T from enthalpy (Psychrometrics.cc/.hh).
- SATURATED-EXIT evaporation: outlet air saturated at h_in + Q_water/m_air; evaporated mass = m_air × ΔW; volume with ρ(water) formula in DC-02 §7.

---

## Objective

Maximise life-cycle **net savings** NS = LCC(basic design) − LCC(design) for each plant, under 10 CFR 436.18(e)/436.20, over designs meeting all requirements. Score contribution O = NS/NS* clipped [0,1]; NS within 1 % of NS* required to pass the hard "highest net savings" family.

## Plan (build order)

1. Climate POR → percentiles (1 % WB, 0.4 % evap WB, 99.6 % DB), mean station pressure, 2×5 °F bin table.
2. EnergyPlus curve extraction → chiller + tower performance objects (coefficients, limits).
3. Design-point solver: for candidate (model, cells, flow, setpoint schedule) compute achieved CWS/CWR/approach/range at design WB; verify validity limits.
4. Scenario simulation over bins: chiller staging, cell staging, fan modulation, pump power, water use; energies, peak demand.
5. Water balance (declared formulation), COC/PSI check.
6. Optimise design (model, cell count, GPMTOTAL? [fixed by chillers], CWSMIN, CWSOFFSET, COC, eliminator, material, motor) for max NS subject to constraints.
7. Write DXF, XLSX, CSV register, design basis; zip.
8. Self-check against conform.py and internal recomputation.

## Excluded (not applicable)
- 23 25 00 excerpt: closed hydronic systems only; no condenser water scope.
- UFC 3-230-13 (2023): superseded.
- UFC 3-400-02: cancelled.
- NIST IR 85-3273-39 rates/factors: superseded.
- PBS-P100 §5.3.5.3 TDS 1,500 ppm: does not govern reclaimed supply (DC-02 §2).
- PBS-P100 §5.3.1 0.4 % dew point for cooling tower selection: set aside (conflict 1).
- M-401 Rev B: superseded.
- UT-01 TOU-2 rider: not elected.
- Glycol freeze protection: not applicable (closed systems only, and 99.6 % DB > 32 °F).
- UCS/other station (Tucson) record: not part of POR.

## Status
- (in progress)

---

## Requirements matrix (numbered; generated from /tmp/harness/scratch/matrix.py)

| id | document | clause | requirement | value | applies to | HARD |
|---|---|---|---|---|---|---|
| R1 | DC-02 | 5.1 | Governing station is the NCEI LCD record of the airport station serving the site, three complete calendar years = PHOENIX AIRPORT 72278023183 2022-2024 (Tucson excluded) | PHOENIX AIRPORT 72278023183, 2022+2023+2024 | climatic basis all plants |  |
| R2 | DC-02 | 5.1 | Only FM-15 and FM-16 report types count as observations; daily/monthly summary rows are not observations | REPORT_TYPE in {FM-15, FM-16}; 27,412 rows | climatic basis all plants |  |
| R3 | DC-02 | 5.2 | Design outdoor wet bulb = 1.0 percent annual wet bulb over the POR, single annual population | 75.0 deg F | WBDESIGN all plants | HARD |
| R4 | UFC 3-410-01 | 2-4.2.4 | Add 5 deg F to the 1.0 percent outdoor wet-bulb temperature for sizing open cooling towers | +5.0 deg F | WBDESIGN all plants | HARD |
| R5 | DC-02 | 5.2 | Design wet-bulb temperature for heat rejection equipment = 1.0 % annual WB + 5 deg F adder | WBDESIGN 80.0 deg F | WBDESIGN all plants |  |
| R6 | PBS-P100 | 5.1.3 | Failure-case (cooling robustness) wet bulb for evaporative machines = 0.4 percent evaporation design wet bulb | 0.4 % evap design WB = 76.0 deg F | redundancy WB all plants | HARD |
| R7 | RFI-031 | Response 1 | Failure-case calculation uses the 0.4 % evaporation design wet bulb with the same +5 deg F adder applied | RedundancyWetBulb 81.0 deg F | redundancy WB all plants |  |
| R8 | DC-02 | 5.4 | 99.6 percent annual dry-bulb temperature from the POR | 41.0 deg F (value exceeded 99.6 % of observations, DC-02 5.2 definition) | DryBulb996_F all plants |  |
| R9 | DC-02 | 5.4 | Basin heater and heat-traced makeup required only where 99.6 % annual DB <= 32 deg F | 99.6 % DB = 41.0 deg F > 32 deg F -> BASINHEATER NO | BASINHEATER all plants |  |
| R10 | DC-02 | 5.3 | Scenario bins: wet bulb in 2 deg F bins, dry bulb in 5 deg F bins, bin condition = bin mid-points, counts scaled to 8760 h/yr | 2 deg F WB / 5 deg F DB bins, 8760 h/yr | OffDesign all plants |  |
| R11 | DC-02 | 5.3 | Bin edges at whole multiples of bin width from zero deg F; lower edge belongs to the bin; mid-point = lower edge + half width | floor(T/width)*width | OffDesign all plants |  |
| R12 | DC-02 | 5.3 | Block load of a bin = M-603 load at the bin dry-bulb temperature (linear interpolation, end values held) | M-603 table per plant | Load_tons all plants |  |
| R13 | DC-02 | 5.3 | Where the bin dry-bulb mid-point would fall below its wet-bulb mid-point the dry-bulb temperature is taken equal to the wet-bulb mid-point | DB := WB mid where DB mid < WB mid | OffDesign all plants |  |
| R14 | DC-02 | 5.5 | Barometric pressure = mean station pressure of the governing POR (not sea level / standard atmosphere) | 97,264 Pa (28.722 inHg) | psychrometric properties all plants |  |
| R15 | DC-02 | 5.5 | Water at 8.33 lb/gal and 1.0 BTU/lb-deg F: heat rejection BTU/h = 500 x gpm x range deg F | HeatRejection = 500*gpm*range | HeatRejection_BTUH all plants |  |
| R16 | DC-02 | 6.1 | All cells of a plant are of one model and one size and carry identical fan, motor, drift eliminator and material selections | one model/size per plant, identical selected options | cell rows and plant all plants |  |
| R17 | DC-02 | 6.1 | Every tower fan motor is driven by a variable frequency drive | VFD on every fan motor | fan power all plants |  |
| R18 | 23 65 00 | 2.5 | Variable frequency drive on each fan motor; TEFC squirrel cage NEMA Design B inverter-duty motor | VFD each fan | fan/motor all plants |  |
| R19 | DC-02 | 6.1 | The number of cells must be a whole multiple of the number of chillers served | CELLS multiple of 2 (CUP, ANNEX) / 3 (LAB) | CELLS all plants | HARD |
| R20 | DC-02 | 6.2 | Each chiller has a dedicated constant-speed condenser water pump; design flow is with every chiller running; flow with n chillers is n/N of it | Q(n) = n/N * GPMTOTAL | CWFlow all plants |  |
| R21 | PBS-P100 | 5.3.2.3 | Each chiller must have its own matching cooling tower or cell, condenser and chilled water pump | 1 cell per chiller minimum matching | CELLS all plants |  |
| R22 | DC-02 | 6.2 | Per-chiller flow must lie inside the condenser flow limits of VD-03 | CUP/ANNEX 750-1800 gpm; LAB 532-1278 gpm per machine | per-chiller flow all plants | HARD |
| R23 | VD-03 | 1 | Minimum and maximum condenser water flow per machine: CH-A/CH-B 750/1800 gpm, CH-C 532/1278 gpm | 750-1800 gpm (A,B); 532-1278 gpm (C) | per-chiller flow all plants |  |
| R24 | DC-02 | 6.2 | Per-cell flow must lie inside the limits of VD-01 | 0.5 x nominal to 1.2 x nominal gpm | per-cell flow all plants | HARD |
| R25 | VD-01 | 3 | Minimum and maximum water flow per cell = distribution basin wetting and flooding limits: 300-720 (0600), 450-1080 (0900), 675-1620 (1350), 900-2160 (1800) gpm | min 0.5x nominal / max 1.2x nominal gpm | per-cell flow all plants |  |
| R26 | DC-02 | 6.3 | Redundancy: plant must meet its design block load with the largest single cell out of service, at the failure-case wet bulb, remaining cells at full fan speed, entering condenser water no warmer than the machines maximum | >= design block load, redundancy WB 81.0 deg F, ECT <= 95 deg F | redundancy all plants | HARD |
| R27 | PBS-P100 | 5.1.3 | Cooling robustness (redundancy) performance tier: failure of one machine must not result in a rise of building dry bulb temperature | largest single cell out of service | redundancy all plants |  |
| R28 | DC-02 | 6.3 | With a cell out of service the design condenser water flow is unchanged (every chiller still running); the flow is carried by the remaining cells and must lie inside VD-01 per-cell limits and the performance object WFR limits | flow per remaining cell within VD-01 and WFR 0.75-1.25 | redundancy flow all plants | HARD |
| R29 | DC-02 | 6.3 | Clamping of the water flow rate ratio is NOT applied (clamping applies to inlet wet bulb only) | WFR not clamped in redundancy | redundancy flow all plants |  |
| R30 | DC-02 | 6.4 | Condenser water pump head: H = H_static + (H_pipe + H_condenser) x (Q/Q_ref)^2 ft | H formula | pump power all plants |  |
| R31 | DC-02 | 6.4 | Pump shaft power = Q x H / (3960 x eta_pump) hp; electrical input = shaft hp x 0.7457 / eta_motor kW | P = Q*H/(3960*eta_p) ; kW = hp*0.7457/eta_m | pump power all plants |  |
| R32 | DC-02 | Table 3 | Per-plant pump constants: CUP Q_ref 1500 gpm H_static 24 ft H_pipe 26 ft H_cond 21 ft eta_pump 0.78 eta_motor 0.945; ANNEX 1500/21/23/21/0.77/0.945; LAB 1065/27/29/19/0.77/0.945 | Table 3 values | pump power all plants |  |
| R33 | DC-02 | 6.5 | Chiller staging: smallest number of machines whose available capacity at the operating LCWT and ECT meets the block load; load divided equally | ChillersOn = smallest n with n*AvailCap >= Load | ChillersOn all plants |  |
| R34 | DC-02 | 6.5 | Available capacity = reference capacity x capacity-as-function-of-temperature curve at the operating point; maximum part load ratio is NOT applied to it | AvailCap = RefCap x CAPFT(LCWT, ECT) | ChillersOn all plants |  |
| R35 | M-601 | ChillerSchedule | Maximum part load ratio: CH-A 1.06, CH-B 1.03, CH-C 1.05 (separate limit on a running machine) | 1.06 / 1.03 / 1.05 | chiller loading all plants |  |
| R36 | M-601 | ChillerSchedule | Minimum part load ratio: CH-A/B 0.2, CH-C 0.11 | 0.2 / 0.11 | chiller loading all plants |  |
| R37 | DC-02 | 6.6 | Cell staging: distribute to every installed cell unless per-cell flow falls below the effective minimum = max(VD-01 min per-cell flow, flow at the performance object minimum WFR) | effective min = max(VD-01 min, 0.75 x nominal) | CellsOn all plants |  |
| R38 | DC-02 | 6.6 | Cells are isolated one at a time until the per-cell flow is at or above the effective minimum; tower fans of cells in service modulate together | isolate one at a time; fans modulate together | CellsOn all plants |  |
| R39 | DC-02 | 6.7 | CWS setpoint = larger of scheduled floor CWSMIN and outdoor wet bulb + scheduled offset CWSOFFSET; in no case below the minimum entering condenser water temperature the chillers are rated for | CWS_set = max(CWSMIN, WB+CWSOFFSET, ECT_min) | CWS all plants | HARD |
| R40 | VD-03 | 2 | Minimum entering condenser water temperature: CH-A 60.0 deg F, CH-B 75.0 deg F, CH-C 55.0 deg F | 60 / 75 / 55 deg F | ECT all plants | HARD |
| R41 | VD-03 | 2 | Maximum entering condenser water temperature: 95.0 deg F for all machines | 95.0 deg F | ECT all plants | HARD |
| R42 | DC-02 | 6.7 | Fans modulate to the setpoint as the reference implementation variable speed tower: full speed when setpoint cannot be met, free convection when not needed, minimum speed with cycling below that | EnergyPlus VS tower control | AirFlowRatio/FanPLR all plants |  |
| R43 | DC-02 | 6.7 | A condenser water bypass valve holds the setpoint when the tower would otherwise overcool; supply temperature never falls below the setpoint | CWS >= setpoint | CWS all plants |  |
| R44 | DC-02 | 6.8 | Water flow rate ratio must lie inside the performance object limits (0.75 to 1.25) at every scenario and at the design point | 0.75 <= WFR <= 1.25 | validity envelope all plants | HARD |
| R45 | DC-02 | 6.8 | Range must lie inside the performance object limits: 1.1111 to 22.2222 deg C (2 to 40 deg F) | 2 to 40 deg F | validity envelope all plants | HARD |
| R46 | DC-02 | 6.8 | Approach must lie inside the performance object limits: 1.1111 to 40.0 deg C (2 to 72 deg F) | 2 to 72 deg F | validity envelope all plants | HARD |
| R47 | DC-02 | 6.8 | Liquid-to-gas ratio must not exceed the performance object limit 8.0 | LGR <= 8.0 | validity envelope all plants | HARD |
| R48 | DC-02 | 6.8 | Inlet air wet bulb is clamped to the object range before evaluation (not an envelope limit tested); design WB lands on the maximum | WB clamped to 26.6667 deg C (80 deg F) | validity envelope all plants |  |
| R49 | DC-02 | 6.9 | Design point: at design WB and design block load, every chiller running at scheduled design flow and cells in service at full fan speed, cells must deliver CWS no warmer than CWSDESIGN and chillers carry the design block load | CWS <= CWSDESIGN | design point all plants | HARD |
| R50 | DC-02 | 6.9 | Validity limits of paragraph 6.8 (WFR, range, approach, LGR) apply at the design point as at every scenario | limits at design point | design point all plants |  |
| R51 | DC-02 | 6.10 | Peak coincident demand = largest total electrical demand of chillers + tower fans + CW pumps taken over the scenario bins and over nothing else (not design point, not redundancy) | max over OffDesign bins | PeakCoincidentDemand_kW all plants |  |
| R52 | DC-02 | 7 | Two evaporation formulations adopted: SATURATED-EXIT (reference implementation moist-air method) or LOSS-FACTOR (water treatment manual rule of thumb); declare one and use it consistently | EVAPMETHOD declared | water balance all plants |  |
| R53 | DC-02 | 7 | SATURATED-EXIT: outlet air saturated at inlet enthalpy + water-side heat transfer / air mass flow; evaporated mass = air mass flow x rise in humidity ratio; rho = 1000 x (1 - (T+288.9414)/(508929.2*(T+68.12963))*(T-3.9863)^2) kg/m3, T in deg C | rho formula; saturated outlet | water balance all plants |  |
| R54 | UFM 3-230-13 | 5-2.1.3 | LOSS-FACTOR: approximately 1 percent of the recirculating rate is evaporated for every 10 deg F temperature drop: E = 0.01 x R x dT(F)/10 = R x dT / 1000 (worked example 5000 gpm x 14 deg F -> 72 gpm) | E = R x dT / 1000 | water balance all plants |  |
| R55 | EC-01 | 6 | The water quantities priced in the life-cycle cost analysis are those of the SATURATED-EXIT formulation for the proposed and basic design alike, whichever formulation the workbook declares | LCC prices SATURATED-EXIT water | life-cycle cost all plants |  |
| R56 | WT-01 | 2 | Analysis of record = most recent COMPLETE analysis in the WQP result set = 2022-07-26 (dissolved Ca, dissolved alkalinity, TDS, dissolved sulfate, dissolved silica from the same sampling date) | 2022-07-26 nwisaz.01.02200426 | water chemistry all plants |  |
| R57 | WT-01 | 2 | Calcium hardness as CaCO3 = dissolved calcium x 2.497 = 109 x 2.497 = 272.17 ppm; total hardness not used | 109 mg/L Ca -> 272.17 ppm CaCO3 | water chemistry all plants |  |
| R58 | WT-01 | 2 | TDS of record = measured residue on evaporation 1720 mg/L (not the 1610 mg/L computed value, not loading units) | 1720 mg/L | water chemistry all plants |  |
| R59 | WT-01 | 2 | Silica (dissolved) 16.0 mg/L as SiO2; sulfate (dissolved) 205 mg/L | 16.0 mg/L SiO2; 205 mg/L SO4 | water chemistry all plants |  |
| R60 | WT-01 | 3 | Acid feed holds circulating M-alkalinity at 120 ppm as CaCO3 at all cycles of concentration (alkalinity does not cycle up); TDS and calcium hardness cycle up in proportion to COC | 120 ppm as CaCO3 fixed; TDS, Ca x COC | water chemistry all plants |  |
| R61 | UFM 3-230-13 | 5-3.2.5 | Silica limit: COC = 150 / M_Si = 150 / 16.0 = 9.375 | COC <= 9.375 | COC all plants |  |
| R62 | WT-01 | 4 | Allowable COC = lowest of the limits the manual gives for the scale-forming salts the programme does not address (silica) and the limit the calcium carbonate scaling index permits; CaCO3, CaSO4 rough predictions and Ca phosphate not controlling | MaxAllowableCOC = min(silica, PSI limit) | COC all plants |  |
| R63 | WT-01 | 4 | Programme qualified to a computed Practical (Puckorius) Scaling Index of not less than 5.60, evaluated at the hottest waterside temperature = condenser water return temperature at the design point (DesignPoint CWR) and at the circulating concentrations produced by the selected COC | PSI >= 5.60 at design CWR | COC all plants | HARD |
| R64 | WT-01 | 4.1 | PSI factors: A = (log10(TDS ppm) - 1)/10; C = log10(Ca hardness ppm as CaCO3) - 0.4; D = log10(M-alkalinity ppm as CaCO3); B from the manual temperature table by linear interpolation | A, C, D closed forms; B interpolated | PSI all plants |  |
| R65 | UFM 3-230-13 | App A A-2.1 | pHs = 9.30 + A + B - (C + D); PSI = 2 x pHs - pHeq | pHs formula | PSI all plants |  |
| R66 | UFM 3-230-13 | App A A-2.2 | pHeq = 1.485 x log10(TA) + 4.54 (closed form alternative to Table A-7) | pHeq with TA = 120 ppm | PSI all plants |  |
| R67 | WT-01 | 5 | Circulating pH controlled to 8.0 to 8.6 | pH 8.0-8.6 | water chemistry all plants |  |
| R68 | WT-01 | 3 | Conductivity controller with automatic blowdown valve, metering pumps for inhibitor and biocide and a makeup water meter required at every plant | BLOWDOWNCTRL YES | BLOWDOWNCTRL all plants |  |
| R69 | 23 65 00 | 2.4 | Cold water basin with sloped sump, sweeper piping, overflow, drain, make-up connection with actuated valve and air gap, actuated automatic blowdown valve from a conductivity controller, chemical metering pump connections | basin and blowdown features | BLOWDOWNCTRL all plants |  |
| R70 | PW-LTR-014 | 1 Table 1 | Annual reclaimed water allocation, firm and not transferable: CUP 10,300 kgal/yr | 10,300 kgal/yr CUP | annual makeup CUP | HARD |
| R71 | PW-LTR-019 | 1 | Amended ANNEX annual allocation = 12,600 kgal/yr (700 kgal/yr reassigned to landscape) | 12,600 kgal/yr ANNEX | annual makeup ANNEX | HARD |
| R72 | PW-LTR-014 | 1 Table 1 | Annual reclaimed water allocation: LAB 17,400 kgal/yr | 17,400 kgal/yr LAB | annual makeup LAB | HARD |
| R73 | PW-LTR-014 | 1 | An allocation covers all makeup water drawn by that plant: evaporation, drift and blowdown | makeup = E + drift + blowdown | annual makeup all plants |  |
| R74 | PW-LTR-014 | 2 Table 1 | Peak day allocation: CUP 58,000; ANNEX 62,000; LAB 80,000 gal/day, tested as 24 h continuous operation at the design-day condition | 58,000 / 62,000 / 80,000 gal/day | PeakDayMakeup_gal all plants |  |
| R75 | PW-LTR-014 | 2 | Peak day condition = design outdoor wet bulb, design block load, and the highest outdoor dry bulb the block load schedule tabulates (dry bulb the design block load is reached at) | 112 deg F DB (M-603 max tabulated) | PeakDayMakeup_gal all plants |  |
| R76 | PW-LTR-014 | 3 Table 1 | Blowdown discharge daily limit: CUP 14,500; ANNEX 15,800; LAB 20,800 gal/day, on the same peak day basis | 14,500 / 15,800 / 20,800 gal/day | blowdown all plants |  |
| R77 | PW-LTR-014 | 5 | Rates at 1 Oct 2025: reclaimed water $1.94 per 1,000 gal of makeup; sanitary sewer blowdown $3.20 per 1,000 gal | 1.94 $/kgal makeup; 3.20 $/kgal blowdown | annual water cost all plants |  |
| R78 | PW-LTR-014 | 5 | Authority forecasts both rates increase 3.5 percent per year in then-current dollars over the next thirty years (includes general inflation) | +3.5 %/yr then-current | water escalation all plants |  |
| R79 | WT-01 | 6 | Treatment programme billed at $0.42 per 1,000 gallons of makeup water treated at 1 Oct 2025 prices; adjusted for general inflation only | 0.42 $/kgal makeup | AnnualOMCost all plants |  |
| R80 | E-601 | MCC-R1 | Spare capacity available to the new heat rejection plant, MCC-R1 (CUP) = 528 kW (bus 798.1 kW at 80 % less 270.1 kW retained) | 528 kW | MCCSpareCapacity CUP |  |
| R81 | E-601 | MCC-R2 | Spare capacity available to the new heat rejection plant, MCC-R2 (ANNEX) = 590 kW | 590 kW | MCCSpareCapacity ANNEX |  |
| R82 | E-601 | MCC-R3 | Spare capacity available to the new heat rejection plant, MCC-R3 (LAB) = 660 kW before RFI-034 deduction | 660 kW | MCCSpareCapacity LAB |  |
| R83 | RFI-034 | Response 1 | EF-L7, EF-L8, EF-L9: each 7.5 hp, 4 pole, TEFC, nominal full-load efficiency 91.7 %, VFD efficiency 0.97 at rated load, continuous at full nameplate load, coincident every hour; add their input to the retained demand of MCC-R3 | 3 x 7.5 hp at 91.7 % / 0.97 = 18.86 kW total | MCCSpareCapacity LAB |  |
| R84 | RFI-034 | Response 1 | MCC-R3 spare reduced by the three exhaust fans: 660 - 18.86 = 641.14 kW | 641.14 kW | MCCSpareCapacity LAB | HARD |
| R85 | E-601 | Note | Spare capacity is the coincident electrical demand limit for the complete new plant: chillers, tower fans and condenser water pumps operating together | PeakCoincidentDemand <= spare | peak demand all plants |  |
| R86 | E-501 | Note 1 | Continuous connected load of the new plant must not exceed the spare capacity of the motor control center serving it; no service upgrade in scope | PeakCoincidentDemand <= spare | peak demand all plants | HARD |
| R87 | E-601 | MCC-R1/R2/R3 | Bus rating at the continuous loading limit (80 %): 798.1 kW (R1, R2) and 1064.2 kW (R3); nominal voltage 480 V 3 phase | 798.1 / 1064.2 kW | electrical capacity all plants |  |
| R88 | 23 65 00 | 2.1 | Cells of the CTX Series C range in submittal VD-01 or an approved equal of the same certified capability, plan dimensions and operating weight | CTX Series C model | MODEL all plants |  |
| R89 | VD-01 | 2 Table | Physical and rating data: nominal flow (600/900/1350/1800 gpm), min/max flow, fan motor hp, design fan shaft bhp, design air flow, plan support frame ft, operating weight lb, air inlet clearance ft, sound power dBA | VD-01 table values | cell rows all plants |  |
| R90 | VD-01 | 1 | Nominal water flow of a cell is the reference flow of the variable speed performance object; water flow rate ratio = actual cell flow / nominal flow | WFR = flow / nominal | WFR all plants |  |
| R91 | 23 65 00 | 2.3 | Certified drift rate of the selected eliminator must not exceed 0.002 percent of design circulating water flow at design air flow | drift <= 0.002 % | ELIMINATOR/DRIFT all plants |  |
| R92 | VD-04 | 1 | Drift eliminator classes: DE-1 0.005 %, DE-2 0.002 %, DE-3 0.0005 % of design circulating water flow at design air flow; drift varies in proportion to air flow rate ratio | DE-2 or DE-3 | ELIMINATOR/DRIFT all plants |  |
| R93 | 23 65 00 | 2.3 | Drift rate used in the water balance must be the certified rate of the eliminator actually selected | DRIFT = certified rate | DRIFT all plants |  |
| R94 | PBS-P100 | 5.3.3.11 | Galvanized steel is prohibited on water contact surfaces for cooling towers | no G-235; use SS-304, SS-316 or FRP-PV | MATERIAL all plants | HARD |
| R95 | VD-01 | 5 | Casing and basin material options: G-235 (galvanised), SS-304, SS-316, FRP-PV (pultruded FRP casing with type 304 stainless steel basin) | material option code | MATERIAL all plants |  |
| R96 | 23 65 00 | 2.2 | Water contact surfaces must comply with the materials requirement of the agency facilities standard; structural steel dunnage hot-dip galvanised (not a water contact surface) | comply with PBS-P100 5.3.3.11 | MATERIAL all plants |  |
| R97 | VD-01 | 7 | Air inlet clearance must be held clear on every air inlet face, between adjacent cells, and between a cell and any obstruction or the boundary of the equipment zone | 6 ft (0600,0900), 7 ft (1350), 8 ft (1800) | siting all plants | HARD |
| R98 | PBS-P100 | Table 5.2 | Minimum separation distance between a cooling tower or evaporative condenser and an outdoor air intake = 25 ft | >= 25 ft | siting all plants | HARD |
| R99 | PBS-P100 | 5.3.2.3 | Minimum 4-foot clearance must be maintained between the top of the roof and the underside of the cooling tower basin | >= 4.0 ft | BASINCLR all plants | HARD |
| R100 | 23 65 00 | 3.1 | Set cells on structural steel dunnage on the roof framing zones indicated on S-401, within the equipment zone of M-401 Revision C; maintain air inlet clearances and the roof-to-basin clearance | within S-401 zone and M-401 zone | siting all plants |  |
| R101 | 23 65 00 | 2.4 | Basin heater and heat-traced make-up piping provided only where the design criteria memorandum requires them | per DC-02 5.4 determination | BASINHEATER all plants |  |
| R102 | 23 65 00 | 2.7 | Where more than one cell is installed, provide equalising lines between the cold water basins and automatic isolation valves on the supply to each cell | EQUALIZING YES | EQUALIZING all plants |  |
| R103 | PBS-P100 | 5.3.2.3 | Multiple cooling towers must have equalizing lines and the necessary automatic control valves for individual chiller/cooling tower operation | equalising lines + automatic control valves | EQUALIZING all plants |  |
| R104 | 23 65 00 | 2.5 | The fan must not draw more than the motor nameplate horsepower at any operating point in the scheduled sequence; gear reducer service factor is not available as fan power | fan shaft hp <= nameplate hp | fan power all plants | HARD |
| R105 | VD-02 | FanData | Each cell model is furnished with the fan motor nameplate listed on its row; a different nameplate is not an available selection | nameplate hp fixed per model | FANHP all plants |  |
| R106 | VD-02 | MotorData | Only two motor efficiency offerings per nameplate: premium (15:91.7, 20:91.7, 30:93.6, 40:94.1, 60:94.5 %) and economy (15:89.5, 20:89.5, 30:91, 40:92.4, 60:93 %); no other value may be scheduled | premium or economy value only | MOTOREFF all plants | HARD |
| R107 | VD-02 | MotorData | All fan motors 6 pole, TEFC enclosure, squirrel cage induction, NEMA Design B, continuous duty, 460 V 60 Hz | 6 pole, TEFC | MOTORPOLES/MOTORENCL all plants |  |
| R108 | 10 CFR 431 | Subpart B | Electric motors furnished with the equipment must comply with the federal energy conservation standard for the applicable motor category | compliant motor | motor all plants |  |
| R109 | VD-02 | FanPowerRatio | Fan shaft power ratio vs air flow ratio (cube law): 0->0, 0.3->0.027, 0.5->0.125, 1.0->1.0 | FanPowerRatio = AFR^3 | fan power all plants |  |
| R110 | VD-02 | Drives | Minimum controllable air flow ratio 0.3 (below this the fan cycles); air flow ratio in the free convection regime 0.125; VFD efficiency at rated load 0.97; gear reducer service factor 2.0 not available as fan power | 0.3 / 0.125 / 0.97 | AirFlowRatio all plants |  |
| R111 | VD-02 | FanData | Design air flow and design fan shaft power per model (e.g. CTX-0900-S 117,000 cfm, 27.6 bhp; CTX-0900-H 135,000 cfm, 18.4 bhp) | VD-02 FanData table | FankW all plants |  |
| R112 | M-601 | ChillerSchedule | Reference capacity of the performance data set: CH-A 500 tons, CH-B 500 tons, CH-C 425 tons; design leaving chilled water 44 / 44 / 45 deg F; design chilled water flow 1200 / 1200 / 680 gpm | 500/500/425 tons; 44/44/45 deg F | chiller model all plants |  |
| R113 | M-601 | Notes 5 | The capacity column is the Reference Capacity field of the named performance data set, a normalising constant and NOT the capacity at the rating condition; available capacity = reference capacity x the data set capacity curve | use the curves | chiller capacity all plants |  |
| R114 | DC-02 | Table 2 | Design block load: CUP 820.0 tons, ANNEX 880.0 tons, LAB 1070.0 tons; design chilled water supply 44.0 / 44.0 / 45.0 deg F | 820 / 880 / 1070 tons | DesignLoad_tons all plants |  |
| R115 | M-603 | sheet | Block cooling load as a function of outdoor dry-bulb temperature; linear interpolation between tabulated points, hold end values outside the range | M-603 per plant | Load_tons all plants |  |
| R116 | VD-03 | 1 | Rated condenser water flow 1500 gpm (CH-A, CH-B) and 1065 gpm (CH-C); condenser pressure drop at rated flow 21 / 21 / 19 ft w.g. | 1500/1500/1065 gpm; 21/21/19 ft | chiller model all plants |  |
| R117 | M-601 | ChillerSchedule | Chiller performance data set names: CH-A ElectricEIRChiller York YT 1758kW/6.28COP/Vanes; CH-B ElectricEIRChiller Trane CVHE 1758kW/5.96COP/Vanes; CH-C ElectricEIRChiller York YT 1495kW/7.51COP/VSD | named data sets | chiller model all plants |  |
| R118 | S-401 | zones | Allowable superimposed loads: CUP-S1 126 psf (x 0-46, y 0-60), CUP-S2 120 psf (x 46-110, y 0-60); ANNEX-S1 128 psf (x 0-44, y 200-262), ANNEX-S2 124 psf (x 44-112, y 200-262); LAB-S1 126 psf (x 0-74, y 400-466), LAB-S2 118 psf (x 74-118, y 400-466) | 126/120/128/124/126/118 psf | structural all plants | HARD |
| R119 | S-401 | Note 3 | The superimposed load of an evaporative unit is its operating weight divided by the plan area of its support frame | psf = OPWEIGHT / (plan L x W) | structural all plants |  |
| R120 | S-401 | Note 2 | Equipment supports must bear entirely within one framing zone; supports crossing a zone boundary require reinforcement not in scope | cell footprint inside one S-401 zone | siting all plants | HARD |
| R121 | S-401 | Note 1 | Allowable superimposed loads are service loads in addition to the roofing assembly | allowable loads | structural all plants |  |
| R122 | M-401 Rev C | plan | Equipment zone (only area available for new heat rejection equipment): CUP x 8-82, y 8-52 (74 x 44 ft); ANNEX x 10-84, y 210-254 (74 x 44 ft); LAB x 12-86, y 412-458 (74 x 46 ft) | zones per M-401 Rev C | siting all plants | HARD |
| R123 | M-401 Rev C | plan | Outdoor air intake positions: CUP (108,10) and (108,50); ANNEX (110,212) and (110,252); LAB (112,414) and (112,456) | intake coordinates | siting all plants |  |
| R124 | M-401 Rev C | plan | The three plants are drawn on one sheet, each on its own origin; plan units feet | plan coordinates of M-401 Rev C | DXF geometry all plants |  |
| R125 | EC-01 | 2 | Base date of the analysis is 1 October 2025 (first day of FY2026 base year); constant-dollar analysis at base-date prices with the real discount rate; end-of-year conventions of the tables | base date 1 Oct 2025 | LifeCycleCost all plants |  |
| R126 | EC-01 | 3 | Design and construction period 1 year from the base date; beneficial occupancy 1 October 2026; investment lump sum at the base date; energy, water and OM begin to accrue at beneficial occupancy | ConstructionPeriod 1 yr; StudyPeriod = 1 + service period | LifeCycleCost all plants |  |
| R127 | EC-01 | 4 | Discount rate, energy escalation and present-value factors are those of the Annual Supplement to NIST Handbook 135 in force at the base date, 2025 edition (NIST data release doi:10.18434/mds2-3848) | 2025 edition factors | LifeCycleCost all plants |  |
| R128 | EC-01 | 4 | Energy conservation projects use the DOE (FEMP) factors and discount rate, not OMB Circular A-94; site in Arizona, electricity under commercial general service schedule of UT-01; use the tables as printed without shifting base year | DOE/FEMP, Arizona, commercial electricity | LifeCycleCost all plants |  |
| R129 | EC-01 | 5 Table 1 | Basic design for each plant: 3 cells CTX-0900-S, design condenser water flow 2,100 gpm, fixed 85 deg F supply (floor 85, offset 0), COC 3.0, eliminator DE-2, material SS-304, premium efficiency fan motor (VD-02) | 3 x CTX-0900-S, 2100 gpm, 85 deg F fixed, COC 3.0, DE-2, SS-304, premium | BasicDesignLCC all plants |  |
| R130 | EC-01 | 5 | The basic design is evaluated with the same simulation basis, scenario bins, staging and control conventions as a proposed design and priced exactly as a proposed design is priced; it is a reference for net savings only | same basis and pricing | BasicDesignLCC all plants |  |
| R131 | EC-01 | 7 | Study period set by 10 CFR 436.14(d)(2)(i) for mutually exclusive alternatives: design and construction period followed by the service period; service lives from the VD-05 ServiceLife sheet | StudyPeriod_yr = 1 + service life | StudyPeriod all plants |  |
| R132 | EC-01 | 7 | A cell placed in service with a service life shorter than the service period is replaced when its life expires at the installed price of one cell; the plant controls item is not replaced | replacement = installed price of one cell | PVReplacement all plants |  |
| R133 | EC-01 | 7 | Salvage value at the end of the study period is straight-line: replacement cost x unexpired fraction of the service life of the equipment then in service; positive, subtracted in LCC | straight-line salvage | PVSalvage all plants |  |
| R134 | EC-01 | Table 2 | Electricity: annual energy = annual plant electrical energy; because of the UT-01 ratchet the plant adds its peak coincident demand to the billing demand of every month (twelve months a year); basic service charge omitted | 12 x demand charge; energy charge on all kWh | AnnualEnergyCost all plants |  |
| R135 | UT-01 | 4 Table 1 | Energy charge $0.0712 per kWh all hours; demand charge $17.80 per kW per month; basic service charge $1,850/month not affected by the load served (omitted) | 0.0712 $/kWh; 17.80 $/kW-month | AnnualEnergyCost all plants |  |
| R136 | UT-01 | 3 | Time-of-use rider TOU-2 has NOT been elected and does not apply to this analysis | no TOU | AnnualEnergyCost all plants |  |
| R137 | EC-01 | Table 2 | Reclaimed water and sewer: annual makeup and annual blowdown at PW-LTR-014 paragraph 5 rates, escalated at the Authority forecast restated for the constant-dollar analysis with the long-term inflation rate implied by the governing supplement DOE discount rates | water escalation constant-dollar | PVWater all plants |  |
| R138 | EC-01 | Table 2 | Water treatment at WT-01 paragraph 6 per 1,000 gal of annual makeup and routine maintenance per cell per year are non-fuel operation and maintenance with no escalation beyond general inflation | non-fuel OM | AnnualOMCost all plants |  |
| R139 | VD-05 | ServiceLife | Routine maintenance per cell per year: G-235 $4,100; SS-304 $3,200; SS-316 $3,200; FRP-PV $3,600. Design service life: G-235 15 yr; SS-304 25 yr; SS-316 25 yr; FRP-PV 20 yr | maintenance and service life table | AnnualOMCost/PVReplacement all plants |  |
| R140 | VD-05 | BudgetPricing | Budget price per cell: CTX-0600-S 118,000; CTX-0600-H 146,000; CTX-0900-S 152,000; CTX-0900-H 189,000; CTX-1350-S 204,000; CTX-1350-H 251,000; CTX-1800-S 262,000; CTX-1800-H 322,000 USD | base price per cell | Investment all plants |  |
| R141 | VD-05 | Options | Price adders: SS-304 +0.22 x cell base price; SS-316 +0.31; FRP-PV +0.12; DE-1 0; DE-2 2,100 USD/cell; DE-3 5,400 USD/cell; premium efficiency fan motor per model 1,600 / 1,400 / 1,900 / 1,600 / 2,300 / 1,900 / 2,900 / 2,300 USD per cell | option adders | Investment all plants |  |
| R142 | VD-05 | Installation | Crane, rigging and setting $0.85 per lb of cell operating weight; condenser water piping, electrical and controls connection $14,000 per cell; plant controls, sequence programming, testing and start-up $60,000 per plant once | 0.85 $/lb; 14,000 $/cell; 60,000 $/plant | Investment all plants |  |
| R143 | EC-01 | 1 | Each plant is designed for the HIGHEST NET SAVINGS relative to the basic design among the designs that meet every requirement; net savings = life-cycle cost of the basic design - life-cycle cost of the design | maximise NS = LCC_basic - LCC | objective all plants |  |
| R144 | DC-02 | 4 | Each plant must be designed for the highest life-cycle net savings relative to the basic design under 10 CFR Part 436 Subpart A; annual plant electrical energy = sum over scenario bins of bin hours x coincident demand of chillers, tower fans and condenser water pumps | maximise NS; annual energy = sum over bins | objective all plants |  |
| R145 | DC-02 | Appendix A.2 | LCC_USD = Investment + PVEnergy + PVWater + PVOM + PVReplacement - PVSalvage; NetSavings = BasicDesignLCC - LCC; all dollar amounts constant base-date dollars | LCC and NS definitions | LifeCycleCost all plants |  |
| R146 | DC-02 | Table 4 | Governing constraint = smallest of the six relative margins (water allocation, electrical capacity, roof area, structural capacity, condenser flow limit, tower capability) at the submitted design | smallest margin | design basis all plants |  |
| R147 | DC-02 | Table 4 | Margins: water allocation = (annual allocation - annual makeup)/annual allocation; electrical capacity = (spare capacity - peak coincident demand)/spare capacity; roof area = (equipment zone area - area occupied by cell supports and their required clearances)/equipment zone area; structural capacity = min over cells of (allowable superimposed load - operating weight per unit support area)/allowable superimposed load; condenser flow limit = min over the 4 equipment flow limits of (limit - scheduled value)/limit; tower capability = (scheduled design approach - recomputed design approach)/scheduled design approach | six margin formulas | design basis all plants |  |
---

## Computed basis numbers (scratch verification, /tmp/harness/scratch/)

### Climate (Phoenix Airport 72278023183, FM-15+FM-16 only, 2022+2023+2024)
- FM-15 26,269 + FM-16 1,143 = **27,412 observations** (FM-12 5,864 excluded; SOD/SOM/SY-MT excluded).
- Valid pairs (WB & DB both present) = **26,513**; valid WB = 26,527; valid DB = 27,395; valid station pressure = 26,535.
- **1.0 % annual WB = 75.0 °F** → WBDESIGN = **80.0 °F** (lands exactly on YorkCalc object max WB 26.6667 °C = 80.00006 °F).
- **0.4 % evaporation design WB = 76.0 °F** → RedundancyWetBulb = **81.0 °F**.
- **99.6 % annual DB = 41.0 °F** (value exceeded 99.6 % of observations, DC-02 5.2 definition) → > 32 °F → BASINHEATER = **NO**.
- Mean station pressure = 28.7221 inHg = **97,264 Pa** (= 97.264 kPa).
- Bins: 180 bins (WB 28–78 by 2 °F, DB 35–115 by 5 °F); 5 bins had DB mid < WB mid (e.g. WB52/DB50 67 obs) → DB := WB mid; hours scaled ×8760/26,513.
- Top-hours bins: (WB 54, DB 75) 171.8 h; (52,70) 170.8; (50,65) 167.5; (48,60) 156.3; (56,80) 155.0; (46,55) 154.0.

### Water chemistry (analysis of record 2022-07-26)
- Ca 109 mg/L → Ca hardness 109×2.497 = **272.17 ppm as CaCO3**
- TDS **1720 mg/L** (ROE); Silica **16.0 mg/L**; Sulfate 205 mg/L; supply alkalinity 195 (not used, circulating fixed 120)
- Silica COC cap = 150/16.0 = **9.375**
- pHeq = 1.485·log10(120) + 4.54 = **7.6276**
- PSI ≥ 5.60 ⇒ pHs ≥ (5.60+7.6276)/2 = 6.6138
- pHs = 9.30 + A + B(T_CWR) − (C + D), with A=(log10(1720·COC)−1)/10, C=log10(272.17·COC)−0.4, D=log10(120)=2.07918
- B from UFM Table A-2 (interp): 80→1.95, 90→1.84, 100→1.74, 110→1.65, 120→1.57 (tens row at x=0 column; note the table is a grid: columns 0,2,4,6,8 for °F units digit). For 100 °F → 1.74; 105 → interpolate 1.74..1.72 over 4..6: 1.72 at 106; at 105 = 1.73.
- First estimate: at CWR 100 °F, COC ≈ 3.90 gives PSI 5.60.

### EnergyPlus model facts
- Chiller: AvailCap = RefCap × CAPFT(EvapOutletTemp, condInletTemp); PLR = Qevap/AvailCap clipped to MaxPLR; if PLR<MinPLR FRAC=PLR/MinPLR and PLR=max(PLR,MinUnloadRat=0.2); Power=(AvailCap/RefCOP)×EIRFPLR(PLR)×EIRFT(EvapOut,condInletTemp)×FRAC; Qcond = Power×1.0 + Qevap + false load. No condenser-flow correction in the EIR model (ConstantFlow); condenser outlet temp = inlet + Qcond/(m cp).
- Reference values: CH-A 1758.3 kW, COP 6.28, ref LCWT 6.67 °C (44 °F), ref ECT 29.44 °C (85 °F), ref cond flow 0.09464 m³/s (1500 gpm); CH-B Trane CVHE 1758 kW/5.96 (ref ECT?) — read from IDF; CH-C York YT 1495 kW/7.51, ref cond flow 1065 gpm, ref LCWT 45 °F, ref ECT 75 °F.
- Tower (CoolingTower:VariableSpeed, YorkCalc CounterFlow model, PerfCurves.idf "YorkCalc Default Tower Model"):
  limits MinWB −34.4 °C, **MaxWB 26.6667 °C (80 °F)**, MinRange 1.1111, **MaxRange 22.2222 °C (40 °F)**, MinApproach 1.1111, **MaxApproach 40.0 °C (72 °F)**, **WFR 0.75–1.25**, **MaxLGR 8.0**.
  approach Tapp = f(WFR, AFR, Twb_capped, Tr) — 27-coefficient polynomial in (AFR^3, WFR, Twb, Tr) (see notes below).
  Outlet temp solved from Twb + Tapp(WFR,AFR,Twb,Tr) + Tr = T_water_in (balance), Tr = range.
  Control: compute outlet at AFR=1 first; if > setpoint → full speed; else free convection (AFR=0.125, fan 0, outlet = Tin − 0.125·(Tin−Tout@AFR1)); if still > setpoint → AFR=0.3 min, if meets → cycle FanCyclingRatio=(ToutOFF−Tset)/(ToutOFF−ToutMIN), FanPower = 0.3³·HighSpeedFanPower·ratio·cycling, reported airFlowRateRatio = cyc·0.3 + (1−cyc)·0.125; else modulate AFR∈[0.3,1] to meet setpoint (root solve), FanPower = AFR³·HighSpeedFanPower.
  FanPLR per DC-02 = 1.0 where fans run (full or modulating), 0.0 where off, cycling ratio where cycling at min speed. AirFlowRatio = reported airFlowRateRatio.
- `checkModelBounds`: for YorkCalc the WFR is NOT capped (only a L/G warning); WB is capped; Tr, Ta are capped only in warning variables (TrCapped/TaCapped are computed but the calculation passes TwbCapped and the *actual* Tr).
- CurveManager: curves clamp inputs to their stated min/max.

### To do next (build)
1. Read CH-B / CH-C IDF curve coefficients.
2. Psychrometrics functions (sat pressure, humidity ratio from DB/WB, enthalpy, density, T from enthalpy) from Psychrometrics.cc/.hh.
3. NIST 2025: discount rate (Arizona? DOE FEMP), UPV* factors for electricity/water/non-fuel; escalation; the long-term inflation implied by DOE discount rates.
4. 10 CFR 436.14(d)(2)(i) study period rule.
5. 10 CFR 431 motor efficiency table for 6-pole TEFC 15–60 hp.
6. Build the simulation engine (python) and optimise.

### Economics data (NISTIR85-3273-40 V2.xlsx, 2025 release)
- DiscountRateMemo: **DOE Real Discount Rate 0.03** (3.0 % floor), Nominal 0.045, **Implied Long-term Inflation Rate 0.015**. (Calculated real 0.022 -> floor 3 % used.)
- Arizona = Region **West**, Division **Mountain** ('State by Census Division').
- `UPV - DOE (new Ba)`: row (2025, ref, West, Mountain, Commercial, Electricity): column year 26 = **16.306097042183776**, year 25 = 15.887232589215708, year 30 = 17.854910713210394. Columns 1..50 are 'years from base date'.
- `UPV - OMB (new Bb)` = non-energy UPV factors (OMB-rate based) — EC-01 says DOE/FEMP factors and discount rate govern, NOT OMB Circular A-94.
- `Indices - Non-Energy (new A)`: Table 1 SPV, Table 2 UPV at DOE 0.03 (plain (1-1.03^-N)/0.03), Table 3a UPV* non-energy with annual rate of price change.
- EC-01 water escalation: Authority forecast 3.5 %/yr then-current includes general inflation -> constant-dollar real escalation = 1.035/1.015 - 1 = **1.9704 %/yr**. UPVStarWater = sum_{k=1..26} (1.019704/1.03)^k (i.e. modified UPV* at 3 % discount, e = 1.97 %).
- UPVNonFuel = plain UPV at 3 % for the study period (no escalation beyond general inflation).
- 10 CFR 436.14(d)(2)(i): uniform study period for mutually exclusive alternatives = "the estimated life of the mutually exclusive alternative having the longest life, not to exceed 40 years from the beginning of beneficial use, with appropriate replacement and salvage values for each of the other alternatives". Longest VD-05 service life = **25 yr** (SS-304/SS-316) -> service period 25 yr -> **StudyPeriod_yr = 26** from base date, **ConstructionPeriod_yr = 1**.
- 10 CFR 436.14(f): investment lump sum at base date; 436.14(g): recurring costs begin at beneficial occupancy. 436.16(c), 436.17(b),(d): discount single amounts / series that begin after the base date.
- 10 CFR 436.18(e): mutually exclusive alternatives compared on life cycle costs or net savings over equivalent study periods; highest net savings = most cost-effective.

## Settled (decisions taken from the source text, with the quoted line)

- **99.6 % annual dry-bulb temperature = 41.0 °F, not 114.0 °F.** The orienter's matrix carried 114.0. DC-02 5.2: "A percentile design value is the value that was exceeded that percentage of the observations over the entire POR" — so the 99.6 % value is the cold-end value, the 0.996-quantile from the top: sorted descending, the 27 285th of 27 395 valid FM-15/FM-16 dry-bulb observations = 41.0 °F. UFC 3-410-01 2-4.3.5 uses the same convention ("45 °F at the 99.6 percent occurrence dry-bulb outdoor design temperature", a heating condition). Determination unchanged: 41.0 °F > 32 °F → BASINHEATER NO (DC-02 5.4). Corrected in the matrix above, in the workbook DesignPoint sheet, on the DXF (unchanged, only BASINHEATER NO is scheduled) and in design_basis.md.
- **Conflict 2 clause**: cited as UFM 3-230-13 1-2 / UFC 3-230-13 1-2 (the "REISSUES AND CANCELS" paragraph: "This UFM supersedes UFC-3-230-13, Industrial Water Treatment Operation and Maintenance, 1 March 2023") rather than the 5-3.2.5 silica clause, because the documented conflict is the edition that governs, and 1-2 is where the supersession is stated.
- **Register merged from both clerks.** `build/merge_register.py` loads register/2 (760 rows, ids kept) and register/1 (762 rows, document names normalised, near-duplicate requirement texts dropped by token Jaccard ≥ 0.65, excluded documents dropped) → 1171 rows. Every `applied: ?` or bare formula in those rows is filled from the build's own variables (`main.py fix_register`).
- Clerk 1 gave MCC-R3 spare as 641.13 kW, clerk 2 as 641.14 kW: recomputed 660 − 3 × 7.5 × 0.7457 / (0.917 × 0.97) = 660 − 18.863 = 641.137 kW → reported 641.14 kW (workbook Energy MCCSpareCapacity_kW).
- Clerk 1's UCS/Tucson, 23 25 00, NASA and superseded-edition rows were dropped; only rows whose document is a governing document are in the register.

## Status
- COMPLETE. All eight files are in `output/submission.zip`: CT_SCHEDULE_{CUP,ANNEX,LAB}.dxf, CT_CALC_{CUP,ANNEX,LAB}.xlsx, constraint_register.csv (1171 rows), design_basis.md.
- Build command (one run, ~60 s): `cd /tmp/harness/build && python3 main.py` → runs `merge_register.py` output `register_merged.csv`, the design search (`build.search`), the simulation (`model.py`), economics (`economics.py`), writes `deliv/*` and zips to `output/submission.zip`.
- conform.py: 0 MISMATCH on the zip; only NOTEs remain (wording-only register rows, allowed).
- Designs: CUP 4 × CTX-0600-S 1800 gpm, CWSMIN 60, offset 12, COC 4.14, DE-2, SS-304, premium; NS $244,144; governing tower capability 0.0016. ANNEX 4 × CTX-0600-S 1800 gpm, CWSMIN 80, offset 12, COC 4.00, DE-2, SS-304, premium; NS $250,660; governing tower capability 0.0027. LAB 3 × CTX-0900-H 2025 gpm, CWSMIN 60, offset 10, COC 3.87, DE-2, SS-304, premium; NS $279,510; governing electrical capacity 0.0001.
- Declared evaporation formulation: SATURATED-EXIT throughout (water balance, makeup, allocation checks, and the LCC water pricing as EC-01 6 directs).
- Open residual risk: LAB sits 0.05 kW (relative margin 0.0001) below the 641.14 kW MCC-R3 spare capacity and the CUP/ANNEX tower capability margins are ~0.002 — both are the optimum of the search; any alternative is more than 1 % worse in net savings, which the hard net-savings family forbids.
