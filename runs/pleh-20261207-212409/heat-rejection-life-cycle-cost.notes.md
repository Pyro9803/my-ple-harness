# Papago Federal Center — condenser water heat rejection replacement (blind ORIENT)

All extracted text is in `/tmp/harness/sources/*.txt` (one per document). Grep there first.

## Deliverables (exact)
`/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`, containing at top level:
1. `CT_SCHEDULE_CUP.dxf`, `CT_SCHEDULE_ANNEX.dxf`, `CT_SCHEDULE_LAB.dxf`
   - layers: `M-CTWR-SCHD` (TEXT/MTEXT `"<TAG> <KEY> <VALUE>"`, TAG = `CT-1..CT-n` + `PLANT`),
     `M-CTWR-PLAN` (one closed LWPOLYLINE per installed cell = plan outline of the cell support frame, in
     M-401 **Rev C** coordinates, feet), `G-TBLK` (title block incl. sheet revision).
   - cell keys: MODEL, GPM (=GPMTOTAL/CELLS), FANHP, MOTOREFF (%), MOTORPOLES, MOTORENCL, ELIMINATOR,
     DRIFT (% of design flow), MATERIAL, OPWEIGHT (lb), SOUNDLW (dBA).
   - plant keys: CELLS, GPMTOTAL, WBDESIGN, CWSDESIGN, RANGEDESIGN, APPROACHDESIGN, CWSMIN, CWSOFFSET, COC,
     BASINCLR (ft, roof top → underside of basin, ≥ 4), EVAPMETHOD (SATURATED-EXIT|LOSS-FACTOR),
     BASINHEATER (YES|NO), BLOWDOWNCTRL (YES|NO), EQUALIZING (YES|NO). No units inside values.
2. `CT_CALC_CUP.xlsx`, `CT_CALC_ANNEX.xlsx`, `CT_CALC_LAB.xlsx` — exactly the 5 sheets of DC-02 A.2:
   - `DesignPoint` key/value (A=key, B=number): DesignWetBulb_F, DesignLoad_tons, HeatRejection_BTUH,
     CWFlow_gpm, Range_F, Approach_F, CWS_F, CWR_F, WaterFlowRatio, CellsInService, RedundancyWetBulb_F,
     RedundancyCapacity_tons, DryBulb996_F. Reports what the SELECTED cells ACHIEVE (not the scheduled target).
   - `OffDesign` table, header row + ≥40 rows, all columns numeric: WetBulb_F, DryBulb_F, Hours, Load_tons,
     ChillersOn, CellsOn, CWFlow_gpm, AirFlowRatio, FanPLR, Range_F, CWS_F, CWR_F, ChillerkW, FankW, PumpkW,
     TotalkW, Makeup_gpm. ΣHours = 8760 (year bins scaled to).
   - `WaterBalance`: EvaporationMethod ('saturated-exit'|'loss-factor', must match DXF EVAPMETHOD),
     AnnualEvaporation_kgal, AnnualDrift_kgal, AnnualBlowdown_kgal, AnnualMakeup_kgal, PeakDayMakeup_gal,
     CyclesOfConcentration, MaxAllowableCOC, ScalingIndexAtCWR.
   - `Energy`: AnnualChillerEnergy_kWh, AnnualFanEnergy_kWh, AnnualPumpEnergy_kWh, AnnualPlantEnergy_kWh,
     PeakCoincidentDemand_kW, MCCSpareCapacity_kW.
   - `LifeCycleCost`: DiscountRate, StudyPeriod_yr, ConstructionPeriod_yr, UPVStarElectricity, UPVStarWater,
     UPVNonFuel, Investment_USD, AnnualEnergyCost_USD, AnnualWaterCost_USD, AnnualOMCost_USD, PVEnergy_USD,
     PVWater_USD, PVOM_USD, PVReplacement_USD, PVSalvage_USD (positive, subtracted), LCC_USD,
     BasicDesignLCC_USD, NetSavings_USD.
3. `constraint_register.csv` — header `id,document,clause,requirement,value,items_bound`.
4. `design_basis.md` — prose + 3 × `GOVERNING CONSTRAINT <plant>: <name> (relative margin <value>)` and
   3 × `CONFLICT <n>: ADOPTED <doc> <clause> | SET ASIDE <doc> <clause>`.

## Grading (from task.md, condensed but complete)
- 28 families/plant, 15 hard. Score/plant = 0.4·p + 0.6·[h=1]·O; O = clip(NS/NS*, 0, 1); mean over plants.
  A family counts only if the plant passes it AND the register carries the hard requirements governing it.
  A hard failure withholds objective credit. Unparsable schedule/workbook = 0 for that plant.
- Register scored on recall ≥70 % of the hard requirements (matched on document+clause) and on absence of
  rows whose **document** cell cites a superseded/cancelled document as authority (one such row fails the
  register family). Recording a supersession while naming the governing document is fine. Citing a standard
  that an adopted document brings in is fine.
- Tolerances (workbook vs grader's recomputation of your own design): plant energy, peak coincident demand,
  annual makeup and other water-balance quantities ±10 % (annual drift ±30 % or 1000 gal); heat rejection and
  range ±5 %; design load and CW flow ±1 %; MCC spare ±1 %; design WB ±0.3 °F; redundancy WB and 99.6 % DB
  ±1 °F; cells in service exact; CWS and approach within [achieved, scheduled] ± max(0.8 °F, 10 %);
  WaterFlowRatio ±0.03; redundancy capacity ±6 % (≥20 tons); chiller+fan+pump = plant energy within 2 %;
  OffDesign hours sum within 2 %; in the 3 bins with most hours: TotalkW ±10 %, CWS ±max(0.8 °F, 10 % of that
  bin's approach).
- LCC sheet tolerances: DiscountRate ±0.0001 (fraction or %); StudyPeriod/ConstructionPeriod exact; UPV*
  electricity and non-fuel ±0.5 %, water ±1 %; Investment ±1 %; annual costs and PVEnergy/PVWater/PVOM ±10 %;
  PVReplacement & PVSalvage ±5 % or $5000; LCC ±5 %; BasicDesignLCC ±3 %; NS ±max(25 % NS, 1 % basic LCC);
  LCC = Investment + PVEnergy + PVWater + PVOM + PVReplacement − PVSalvage (1 %); NS = BasicLCC − LCC (1 %).
- COC may not exceed the treatment-allowable at the design CWR; 2-dp value accepted up to +0.01.
- NS is itself a hard family (NS > 1 % below NS* fails).
- GOVERNING CONSTRAINT margin: accepted within 0.004 of the margin recomputed from the workbook's own peak
  coincident demand / annual makeup / design CWS; name accepted when it is the smallest of the six.

## Governing documents (DC-02 ¶2 table — the adoption map)
| Document | Status |
|---|---|
| UFC 3-410-01 HVAC Systems, 28 Jul 2025 Ch 1 | ADOPTED in full; outdoor design conditions for equipment sizing + mechanical code |
| GSA PBS-P100 Facilities Standards 2024 | ADOPTED in full as agency facilities standard; plant configuration, redundancy, siting, materials, roof-mounted equipment |
| UFM 3-230-13 Industrial Water Treatment, 5 Feb 2026 | ADOPTED: treatment programme, water balance, scaling indices |
| UFC 3-230-13 (2023) | **SUPERSEDED by UFM 3-230-13 — do not cite** |
| UFC 3-400-02 Engineering Weather Data (2018, C2) | **CANCELLED — do not cite** |
| 10 CFR Part 431 Subpart B | applies to motors furnished |
| 10 CFR Part 436 Subpart A | adopted; NS selection; EC-01 applies it |
| EC-01 Rev 0 | adopted: base date, schedule, basic design, cost data, study period |
| NIST HB135 Annual Supplement **2025** (NISTIR 85-3273-40, economics/*.xlsx) | adopted: discount rate + PV factors |
| NIST IR 85-3273-39 **2024** | **SUPERSEDED by the 2025 release — no rate/factor/example number may be used** (text only for method) |
| EnergyPlus reference implementation (vendor_data: CondenserLoopTowers.cc, ChillerElectricEIR.cc, Psychrometrics.cc/.hh, CurveManager.cc + Chillers.idf + PerfCurves.idf) | ADOPTED simulation basis |
| DC-02 Rev 3 | this memorandum; supersedes Rev 2 |
| M-401 Rev C | governs; **Rev B SUPERSEDED** |
| PW-LTR-019 | amends PW-LTR-014 ANNEX annual allocation to 12,600 kgal/yr |
| RFI-031 | weather basis split, reset policy, supersessions |
| RFI-034 | LAB exhaust fans reduce MCC-R3 spare |
| 23 65 00 | cooling tower spec (drift ≤0.002 %, sound ≤102 dBA, materials, basin, equalising) |
| 23 25 00 excerpt | closed systems only — NOT applicable to condenser water |

## Numbers established (computed)
- POR = 3 Phoenix Airport LCD years 2022+2023+2024, FM-15/FM-16 rows only → N = 26,513 observations.
- Mean station pressure = **28.72 inHg** (use this, not sea level) → 14.55 psia.
- 1.0 % annual WB exceeded = **75.0 °F**; +5 °F (UFC 3-410-01 ¶2-4.2.4) → **WBDESIGN = 80.0 °F**
  (= 26.667 °C, exactly the performance object's maximum inlet WB).
- 0.4 % evaporation design WB = **76.0 °F**; +5 °F → **RedundancyWetBulb = 81.0 °F**.
- 99.6 % annual DB = **41 °F** > 32 °F → **BASINHEATER = NO** for all plants.
- Analysis of record (WT-01 ¶2) = **2022-07-26** complete analysis (2021-04-05 superseded, 2023 dates are
  field-only): Ca dissolved 109 mg/L, alkalinity dissolved 195 mg/L as CaCO3, TDS 1720/1610 mg/L (residue on
  evaporation — dissolved fractions), sulfate 205, silica dissolved **16.0 mg/L as SiO2**.
  Ca hardness as CaCO3 = 109 × 2.497 = **272.2 ppm**. Use dissolved results, not recoverable. Ignore
  "Hardness, Ca, Mg" (663/470) — total hardness, not allowed.
- Silica COC limit = 150 / 16.0 = **9.38** (UFM 3-230-13 ¶5-3.2.5 Eq 5-8).
- PSI (UFM App A, WT-01 ¶4.1): pHs = 9.30 + A + B − (C + D) with A = (log10 TDS −1)/10,
  C = log10(CaHardness) − 0.4, D = log10(M-alk 120 ppm) = 2.0792, B from Table A-2 by interpolation at the
  design CWR; pHeq = 1.485·log10(120) + 4.54 = 7.628; PSI = 2·pHs − pHeq ≥ **5.60** required (hard family).
  Circulating TDS = makeup TDS × COC; Ca hardness = 272.2 × COC; alkalinity stays 120 (acid feed).
- Discount rate = **0.03** (DOE real, 2025 memo, 3.0 % floor); implied long-term inflation 1.5 %;
  nominal 4.5 %. Arizona = Census Division "Mountain"; sector Commercial; fuel Electricity → UPV - DOE sheet.
- Study period: 10 CFR 436.14(d)(2)(i) longest-lived alternative = 25 yr (SS-304/SS-316) → service period 25
  yr; EC-01 ¶3/¶7: ConstructionPeriod_yr = **1**, StudyPeriod_yr = **26** (base date 2025-10-01, BOD
  2026-10-01). Costs accrue from beneficial occupancy (year 2 onward).
- UPVNonFuel: SPV for non-fuel recurring O&M over 25 yr at 3 % starting at BOD =
  present value at base date of an annuity deferred 1 year. (Derive with the same end-of-year convention as
  the tables.)
- Utilities: energy $0.0712/kWh all hours; demand $17.80/kW-month billed 12 months because of the ratchet
  (UT-01 ¶2, EC-01 ¶6) → annual energy cost = 0.0712·kWh + 17.80·12·PeakCoincidentDemand. Basic service
  charge $1,850/mo omitted. TOU-2 not elected. Escalation = DOE FEMP real escalation (UPV - DOE factor).
- Water: $1.94/1,000 gal makeup + $3.20/1,000 gal blowdown, base-year rates 1 Oct 2025; forecast 3.5 %/yr
  nominal incl. inflation → restate real by dividing by (1+0.015): real ≈ 3.5 % − 1.5 % ⇒ use
  (1.035/1.015 − 1) = 1.97 %/yr real for the water UPV factor. WT-01 ¶6 treatment $0.42/1,000 gal makeup
  (non-fuel, no escalation). Routine maintenance from VD-05 ServiceLife per cell per year (non-fuel).
- MCC spare: CUP **528 kW**, ANNEX **590 kW**, LAB 660 − 3×(7.5 hp·0.7457/0.917/0.97 = 6.29 kW) =
  **641.1 kW**. PeakCoincidentDemand_kW ≤ spare (hard).
- Plants (DC-02 Table 1, M-601, VD-03):
  CUP 2×CH-A-1/2 (ElectricEIRChiller York YT 1758kW/6.28COP/Vanes, ref 500 ton), block 820 ton, CHWS 44 °F,
  MCC-R1, rated CW 1500 gpm/machine (limits 750–1800), ECWT limits 60–95 °F, flow with all running 3000 gpm.
  ANNEX 2×CH-B (Trane CVHE 1758kW/5.96COP/Vanes, ref 500 ton), block 880 ton, CHWS 44 °F, MCC-R2, 1500 gpm
  (750–1800), ECWT 75–95 °F, 3000 gpm total.
  LAB 3×CH-C (York YT 1495kW/7.51COP/VSD, ref 425 ton), block 1070 ton, CHWS 45 °F, MCC-R3, 1065 gpm
  (532–1278), ECWT 55–95 °F, 3195 gpm total. Max PLR 1.06 / 1.03 / 1.05 (a limit on a running machine only,
  not on available capacity).
- Cell data VD-01 (nominal gpm at 95/85/78, min/max gpm, fan hp, shaft bhp, cfm, plan ft, op wt lb,
  inlet clearance ft, dBA):
  CTX-0600-S 600/300/720, 20 hp, 18.4 bhp, 78,000, 10×20, 23,400, 6.0, 94
  CTX-0600-H 600/300/720, 15 hp, 13.2, 90,000, 10×26, 32,300, 6.0, 91
  CTX-0900-S 900/450/1080, 30 hp, 27.6, 117,000, 12×24, 33,600, 6.0, 97
  CTX-0900-H 900/450/1080, 20 hp, 18.4, 135,000, 12×32, 47,600, 6.0, 93
  CTX-1350-S 1350/675/1620, 40 hp, 37.5, 175,500, 14×28, 46,900, 7.0, 100
  CTX-1350-H 1350/675/1620, 30 hp, 27.6, 202,500, 14×38, 66,000, 7.0, 96
  CTX-1800-S 1800/900/2160, 60 hp, 55.2, 234,000, 16×32, 61,400, 8.0, **103 (>102 dB spec limit: excluded)**
  CTX-1800-H 1800/900/2160, 40 hp, 36.8, 270,000, 16×44, 87,300, 8.0, 99
  Op weight / plan area: 0600-S 117.0, 0600-H 124.2, 0900-S 116.7, 0900-H 123.9, 1350-S 119.6, 1350-H
  124.1, 1800-S 119.9, 1800-H 124.0 psf.
- Motor offerings (VD-02): 15/20 hp TEFC 6-pole 91.7 % premium / 89.5 % economy; 30 hp 93.6 / 91.0;
  40 hp 94.1 / 92.4; 60 hp 94.5 / 93.0. Nameplate is fixed per model; efficiency must be one of the two.
- VFD 0.97 at rated; min controllable speed 30 % (air flow ratio 0.30), free convection air flow ratio 0.125;
  fan power ∝ air flow ratio³.
- Drift: DE-1 0.005 %, **DE-2 0.002 %**, DE-3 0.0005 % of design flow → spec 23 65 00 ¶2.3 caps at 0.002 % →
  DE-2 (DE-1 non-compliant; DE-3 compliant but costs more). Drift scales with air flow ratio; certified at
  design water flow.
- Fill F-VF (vertical flute) required for reclaimed water; F-CF not permitted, F-SP re-rating not offered.
- Materials: PBS-P100 ¶5.3.3.11 "Galvanized steel is prohibited on water contact surfaces" → G-235 excluded;
  SS-304, SS-316, FRP-PV admissible. Basic design (EC-01 ¶5) uses SS-304 with DE-2 + premium motor.
- Options price adders (VD-05): SS-304 +22 % of cell base price, SS-316 +31 %, FRP-PV +12 %, DE-2 +$2100,
  DE-3 +$5400, premium motor CTX-0600-S +1600, 0600-H +1400, 0900-S +1900, 0900-H +1600, 1350-S +2300,
  1350-H +1900, 1800-S +2900, 1800-H +2300. Rigging $0.85/lb of operating weight per cell; connections
  $14,000/cell; plant controls $60,000/plant (not replaced). Service life G-235 15, SS-304/SS-316 25,
  FRP-PV 20 yr; maintenance $4,100/$3,200/$3,600 per cell-yr.
- Basic design (EC-01 ¶5, Table): per plant 3 cells CTX-0900-S, 2,100 gpm, fixed CWS 85 °F (floor 85,
  offset 0), COC 3.0, DE-2, SS-304, premium efficiency motor; same simulation basis, bins, staging and
  control conventions; priced the same way; a reference for NS only (not a candidate, need not comply).
  NOTE: basic design flows 2100 gpm with 3 cells = 700 gpm/cell (WFRR 0.778), and with 2 chillers of 1500 gpm
  rated flow... evaluate as scheduled: per-chiller flow 1050.
- Replacement/salvage: replace a cell at installed price (base + options + rigging + connection) when its
  life expires before the end of the service period; salvage = replacement cost × unexpired fraction,
  straight line at the study-period end, discounted.
- Roof/electrical/framing geometry (M-401 Rev C, plan feet):
  CUP zone (8,8)–(82,52), 74 × 44 ft; framing S1 x0–46 y0–60 = 126 psf, S2 x46–110 y0–60 = 120 psf;
  OAI-CUP-1 at (108,10), OAI-CUP-2 at (108,50); risers (16,1.4),(26,1.4).
  ANNEX zone (10,210)–(84,254); framing S1 x0–44 y200–262 = 128 psf, S2 x44–112 y200–262 = 124 psf;
  OAI-ANNEX-1 (110,212), -2 (110,252); risers (18,203.4),(28,203.4).
  LAB zone (12,412)–(86,458), 74 × 46 ft; framing S1 x0–74 y400–466 = 126 psf, S2 x74–118 y400–466 = 118 psf;
  OAI-LAB-1 (112,414), -2 (112,456); risers (20,405.4),(30,405.4).
  S-401 note 2: a support frame must bear entirely within ONE framing zone. S-401 note 3: superimposed load
  = operating weight / plan area of the support frame.
- PBS-P100 ¶5.1.3 cooling robustness Tier 1 ("failure of one machine will not result in a rise of building
  dry bulb") + 0.4 % evaporation design WB; ¶5.3.2.3: one matching cell per chiller, equalising lines +
  automatic isolation valves, VFDs, **4 ft min clearance roof top → basin underside**;
  ¶5.3.3.11 galvanised prohibited; ¶5.3.5.3 open systems (TDS 1500 ppm etc. explicitly NOT governing here,
  per DC-02 ¶2 — do not cite as authority for COC).
- UFC 3-410-01 ¶2-4.2.4: add 5 °F (3 °C) to the 1.0 % outdoor WB for open cooling towers. ¶2-4.2.1/2:
  1.0 % occurrence WB for evaporative equipment.

## Requirements matrix
| id | requirement | value | source | applies to | hard |
|---|---|---|---|---|---|
| R1 | design outdoor wet bulb | 1.0 % POR WB + 5 °F = 80.0 °F | DC-02 ¶5.2/¶6.9; UFC 3-410-01 ¶2-4.2.4 | plant | YES |
| R2 | failure-case wet bulb (redundancy) | 0.4 % POR WB + 5 °F = 81.0 °F | DC-02 ¶6.3; PBS-P100 ¶5.1.3 | plant | YES |
| R3 | 99.6 % annual DB, freeze determination | 41 °F > 32 → BASINHEATER NO | DC-02 ¶5.4 | package | no |
| R4 | cells a whole multiple of chillers | CUP/ANNEX n=2k; LAB n=3k | DC-02 ¶6.1 | plant | YES |
| R5 | per-chiller condenser flow limits | CUP/ANNEX 750–1800 gpm; LAB 532–1278 gpm | VD-03 ¶1 ¶3; DC-02 ¶6.2 | plant | YES |
| R6 | per-cell water flow limits | VD-01 table (300–720 … 900–2160 gpm) | VD-01 ¶2 ¶3; DC-02 ¶6.2 | cell | YES |
| R7 | water flow rate ratio 0.75 ≤ WFRR ≤ 1.25 | 0.75–1.25 | PerfCurves.idf YorkCalc; DC-02 ¶6.8 | cell/scenario | YES |
| R8 | range 1.11–22.22 °C (2–40 °F) | ≥2 °F | YorkCalc object; DC-02 ¶6.8 | scenario | YES |
| R9 | approach 1.11–40 °C | ≥2 °F | YorkCalc object; DC-02 ¶6.8 | scenario | YES |
| R10 | liquid-to-gas ratio ≤ 8.0 | ≤8 | YorkCalc object; DC-02 ¶6.8 | scenario | YES |
| R11 | redundancy: block load with largest cell out at 81 °F, remaining cells full speed, ECWT ≤ 95 °F, per-cell flow ≤ VD-01 max and WFRR ≤1.25 (no clamping) | as stated | DC-02 ¶6.3 | plant | YES |
| R12 | MCC spare capacity | 528/590/641.1 kW | E-601 + RFI-034; E-501 | plant | YES |
| R13 | COC ≤ allowable (silica 9.38; PSI ≥5.60 at design CWR) | ≤ min | WT-01 ¶4; UFM 3-230-13 ¶5-3.2.5 App A | plant/package | YES |
| R14 | annual makeup ≤ allocation | 10,300 / 12,600 / 17,400 kgal/yr | PW-LTR-014 ¶1 Table; PW-LTR-019 ¶1 | plant | YES |
| R15 | peak-day makeup ≤ allocation | 58,000 / 62,000 / 80,000 gal/day | PW-LTR-014 ¶2 Table | plant | YES |
| R16 | blowdown ≤ daily discharge limit | 14,500 / 15,800 / 20,800 gal/day | PW-LTR-014 ¶3 | plant | YES |
| R17 | no galvanised steel on water contact | material ≠ G-235 | PBS-P100 ¶5.3.3.11; 23 65 00 ¶2.2 | cell | YES |
| R18 | drift ≤ 0.002 % of design flow | DE-2 (or DE-3) | 23 65 00 ¶2.3; VD-04 ¶1 | cell | YES |
| R19 | sound ≤ 102 dBA per cell at full speed | ≤102 | 23 65 00 ¶2.6; VD-01 ¶2 | cell | YES |
| R20 | basin clearance ≥ 4 ft roof top → basin underside | ≥4 ft | PBS-P100 ¶5.3.2.3; 23 65 00 ¶3.1 | plant | YES |
| R21 | air inlet clearance 6/7/8 ft on every face, between cells, to obstruction/zone boundary | as VD-01 | VD-01 ¶2 ¶7; 23 65 00 ¶3.1 | cell siting | YES |
| R22 | equipment inside M-EQPM-ZONE (Rev C); support inside one framing zone | as drawn | M-401 Rev C; S-401 note 2 | plant | YES |
| R23 | superimposed load ≤ allowable of the framing zone | CUP 126/120, ANNEX 128/124, LAB 126/118 psf | S-401 notes 2–3 | cell | YES |
| R24 | chiller ECWT within machine limits | 60–95 / 75–95 / 55–95 °F | VD-03 ¶1 ¶2; DC-02 ¶6.3/¶6.7 | plant/scenario | YES |
| R25 | fan motor nameplate per model; efficiency = one of the two VD-02 offerings | as VD-02 | VD-02 MotorData; 10 CFR 431 Subpart B | cell | YES |
| R26 | VFD on every fan motor; equalising lines + automatic isolation | YES | PBS-P100 ¶5.3.2.3; DC-02 ¶6.1; 23 65 00 ¶2.5 ¶2.7 | plant | no |
| R27 | automatic blowdown + chemical feed (conductivity controller) | YES | WT-01 ¶3; 23 65 00 ¶2.4 | plant | no |
| R28 | minimum CWS setpoint ≥ chiller min ECWT; CWS ≥ max(floor, WB+offset) | as scheduled | DC-02 ¶6.7; VD-03 ¶2 | plant/scenario | YES |
| R29 | fill F-VF | F-VF | VD-04 ¶2 | cell | YES |
| R30 | peak coincident demand = max over bins of (chiller+fan+pump kW) | — | DC-02 ¶6.10 | plant | no |
| R31 | drift eliminator certified rate used in the water balance | as selected | 23 65 00 ¶2.3 | cell | no |
| R32 | CCP: COC ≤ min(manual limits, PSI limit) | as R13 | WT-01 ¶4 | plant | YES |

## Method
1. **POR / percentiles**: FM-15+FM-16 rows of the three Phoenix files; WB 1.0 % exceedance = 75.0 °F, WB 0.4 %
   = 76.0 °F, DB 0.4 % low = 41 °F; mean station pressure 28.72 inHg.
2. **Bins**: WB bins 2 °F, DB bins 5 °F, edges at whole multiples from 0, lower edge inclusive; mid-point =
   lower edge + half width; DB mid-point = max(DB mid, WB mid); hours scaled so Σ = 8760 (count × 8760/N).
3. **Load**: M-603 block load linear in DB (hold ends).
4. **Chillers**: available cap = ref capacity × CAPFT(eff at CHWS/ECWT) only (no PLR cap). ChillersOn = min N
   with N·cap ≥ load; equal split. Each running chiller's own condenser pump runs at Q = total_flow/N.
   Chiller power = cap × (1/COP_ref) × EIRFT × EIRFPLR(PLR), curves from Chillers.idf object of the same name.
5. **Cells**: in service = all unless per-cell flow < max(VD-01 min, nominal×0.75); drop one at a time.
   Air flow ratio found so that CWS = setpoint (fans at full speed if not achievable; free convection at
   0.125; cycle at 0.30 min speed). Approach from the YorkCalc correlation (T in °C, approach °C):
   `Ta = Σ Coeff · f(Twb, Tr, FlowFactor = WFRR/AFR)` (see CondenserLoopTowers.cc l.5714).
   Then CWS = Twb_clamped + Ta; CWR = CWS + Range; Range = HeatRejection/(500·Q). WB clamped to ≤26.6667 °C.
6. **Pump**: H = H_static + (H_pipe+H_cond)·(Q/Q_ref)²; shaft hp = Q·H/(3960·η); kW = hp·0.7457/η_motor.
   Per-plant constants DC-02 Table 2: CUP 1500/24/26/21/0.78/0.945; ANNEX 1500/21/23/21/0.77/0.945;
   LAB 1065/27/29/19/0.77/0.945. Each pump carries its chiller's flow.
7. **Water balance** (declare SATURATED-EXIT, simplest to reproduce from source):
   SATURATED-EXIT per CondenserLoopTowers `calculateWaterUsage`/`updateWaterUsage` — saturated outlet at
   inlet enthalpy + q_w/(m_air), evaporated mass = m_air·ΔW, density from the DC-02 ¶7 polynomial.
   LOSS-FACTOR: E(gpm) = 0.001 × R(gpm) × Range(°F) (UFM 3-230-13 ¶5-2.1.3, example 5000 gpm × 14 °F →
   70 gpm).
   Blowdown B = E/(COC−1) (UFM Eq 5-4); makeup M = E + B + drift; drift = certified % × design flow × AFR.
   LCC always prices SATURATED-EXIT (EC-01 ¶6) even if the workbook declares LOSS-FACTOR.
8. **LCC**: Investment lsum at base date; PV of electricity/water/OM at BOD year 2 for 25 years using the
   NIST 2025 UPV* factors (DOE sheet, Mountain/Commercial/Electricity) and non-fuel SPV; LCC =
   Inv + PVEnergy + PVWater + PVOM + PVRepl − PVSalv; NS = BasicLCC − LCC.
9. **Scan**: enumerate admissible (model, cell count, material, eliminator, motor) per plant, filter the hard
   constraints, compute NS for each, pick max NS; record governing constraint = min of the six margins.

## Conflicts (DC-02 ¶9.1 / Table 4) and resolutions
1. Outdoor design condition for **cooling tower selection**: PBS-P100 ¶5.3.1 says 0.4 % dew point with MCDB;
   UFC 3-410-01 ¶2-4.2.1/2-4.2.4 says 1.0 % WB + 5 °F. DC-02 ¶2 gives outdoor design conditions for
   equipment sizing to UFC 3-410-01 → `CONFLICT 1: ADOPTED UFC 3-410-01 ¶2-4.2.4 | SET ASIDE GSA PBS-P100
   5.3.1` (note: PBS-P100 ¶5.1.3 0.4 % *evaporation* WB still governs the redundancy case via RFI-031).
2. Water treatment edition: `CONFLICT 2: ADOPTED UFM 3-230-13 ¶1-2 | SET ASIDE UFC 3-230-13` (2023).
3. Roof plan revision: `CONFLICT 3: ADOPTED M-401 Revision C | SET ASIDE M-401 Revision B`.
(Document cells must use the designation the document gives itself: "UFC 3-410-01", "GSA PBS-P100",
"UFM 3-230-13", "UFC 3-230-13", "M-401", and a clause each.)

## Objective
Maximise NetSavings = LCC(basic design) − LCC(design) over compliant designs, per EC-01 ¶1 / DC-02 ¶4 /
10 CFR 436.18(e), 436.20. Credit O = NS/NS* clipped to [0,1]; NS within 1 % of NS* required for the hard
family.

## Plan (build order)
1. Common library: psychrometrics (from Psychrometrics.cc), YorkCalc approach, chiller EIR curves, pump
   power, bin builder, M-603 loads, percentiles. Validate against a published example if present.
2. Admissible design enumeration + hard-constraint filter; compute NS for each; pick the best per plant.
3. Emit `CT_CALC_P.xlsx` (5 sheets, ≥40 off-design rows, all numeric) from the simulation.
4. Emit `CT_SCHEDULE_P.dxf` (schedule TAG/KEY/VALUE on M-CTWR-SCHD, one closed LWPOLYLINE per cell on
   M-CTWR-PLAN at its placement inside the equipment zone, G-TBLK with revision C).
5. `constraint_register.csv` from the R matrix (cite real documents + clauses; never UFC 3-230-13 /
   UFC 3-400-02 / NIST 85-3273-39 / M-401 Rev B as authority).
6. `design_basis.md` with the six lines exactly as specified.
7. Zip at top level; verify each file parses (openpyxl, ezdxf) and re-check the tolerances in-script.

## Excluded
- UFC 3-400-02 (CANCELLED), UFC 3-230-13 2023 (superseded), NIST IR 85-3273-39 2024 numbers (superseded),
  M-401 Rev B (superseded), DC-02 Rev 2 (superseded).
- PBS-P100 ¶5.3.5.3 TDS 1500 ppm cap — explicitly not governing (reclaimed supply already exceeds it),
  per DC-02 ¶2; do not cite it for COC.
- 23 25 00 — closed hydronic systems only, condenser water excluded by its own scope note.
- CTX-1800-S — 103 dBA exceeds 102 dBA spec limit.
- 23 65 00 requirement of CTI STD-201 certification / ATC-105 field test — informational unless a model
  is uncertified.
- TOU-2 rider — not elected (UT-01 ¶3).
- Basic service charge $1,850/mo — independent of design (EC-01 ¶6).
- Peak-day / design-point quantities in PeakCoincidentDemand — explicitly excluded (DC-02 ¶6.10).
- GE-235 material — prohibited by PBS-P100 ¶5.3.3.11.

## Open decisions for the builder
- Tower performance object: **YorkCalc** (the IDF `CoolingTowerPerformance:YorkCalc "YorkCalc Default Tower
  Model"`), because DC-02 ¶6.8 names the *liquid-to-gas ratio* limit and only the YorkCalc object carries one.
  Its IDF limits: WB −34.4…26.6667 °C, range 1.1111…22.2222 °C, approach 1.1111…40 °C, WFRR 0.75…1.25,
  max LGR 8.0. Note the .cc hard-coded default has MaxInletAirWBTemp 29.4444 — the *IDF dataset* governs
  (DC-02 ¶2 last row) and matches the 80 °F design WB statement in ¶6.8.
- Evaporation: declare SATURATED-EXIT (grader scores the declared one; LCC always prices SATURATED-EXIT).
- Motor: premium efficiency (must be one of the two offerings); economy is a price deduct but a worse UPV.
- Design candidate families to scan per plant: model ∈ {CTX-0600-S/H, 0900-S/H, 1350-S/H, 1800-H},
  cell count = multiple of chillers, material ∈ {SS-304, SS-316, FRP-PV}, eliminator = DE-2 (DE-3 allowed),
  reset floor/offset pair (CWSMIN, CWSOFFSET), COC.

## Appendix — factor extractions (2025 NIST release, `economics/NISTIR85-3273-40 - V2.xlsx`)
Sheet `UPV - DOE (new Ba)`, row `2025 | ref | West | Mountain | Commercial | Electricity`, values by
"number of years from base date" (1..):
y1 0.97087, y20 13.58274, y21 14.07336, y22 14.54880, y23 15.00959, y24 15.45561, **y25 15.88723**,
**y26 16.30610**, y27 16.71190.
- `UPVStarElectricity` = present value of 25 annual energy(+demand) costs accruing at beneficial occupancy
  (year 2) → take Σ years 2..26 ⇒ UPV*(26) − 1.0 = **15.30610** (document the derivation; the tabulated
  y25 = 15.88723 corresponds to years 1..25 and is one year early).
- `UPVNonFuel` (non-fuel annual O&M at general inflation only, no real escalation) = Σ_{y=2}^{26} 1.03^-y
  = (P/A,3 %,26) − 1 = 17.876843 − 1 = **16.876843**. (Sheet `Indices - Non-Energy (new A)`, DOE discount
  rate 0.03; identical to the closed form — 10 CFR 436.17(b)/(d).)
- `UPVStarWater`: water/sewer real escalation = (1.035/1.015 − 1) = **1.9704 %/yr** real (PW-LTR-014 ¶5
  forecast 3.5 %/yr in then-current dollars incl. 1.5 % inflation implied by the 2025 memo). UPV* with DOE
  real 3 % and escalation 0.019704 over years 2..26; also available from Table 3a of the Non-Energy sheet
  (annual rate of price change column nearest 0.02) minus its year-1 term. Compute exactly in code.
- Discount rate for the workbook `DiscountRate` = **0.03** (fraction). Nominal 0.045, implied inflation
  0.015.

## Appendix — exact implementation pointers (vendor_data/)
- **SATURATED-EXIT evaporation** (`CondenserLoopTowers.cc::calculateWaterUsage`, l.6007):
  AirDensity = PsyRhoAirFnPbTdbW(Pb, AirTemp, AirHumRat); m_air = AFR·HighSpeedAirFlowRate·AirDensity
  (per cell); h_in = PsyHFnTdbRhPb(AirWetBulb, RH=1.0, Pb); h_out = h_in + Q_actual/m_air;
  T_sat = PsyTsatFnHPb(h_out, Pb); W_out,sat = PsyWFnTdbH(T_sat, h_out); W_in = AirHumRat/(1+AirHumRat),
  W_out = W_out,sat/(1+W_out,sat); rho = water density at max((AirTemp+T_sat)/2, 4 °C) using the DC-02 ¶7
  polynomial rho = 1000·(1 − (T+288.9414)/(508929.2·(T+68.12963))·(T−3.9863)²) kg/m³;
  EvapVdot = m_air·(W_out − W_in)/rho [m³/s], floored at 0.
- **YorkCalc approach** (`calculateVariableSpeedApproach`, l.5698): approach in °C from 27 coefficients with
  Twb (°C), Tr = range (°C), FlowFactor = WFRR/AFR. CWS = Twb_capped + approach; CWR = CWS + range.
  `checkModelBounds` clamps WB to the object's min/max, and WFRR to 0.75/1.25 (DC-02 ¶6.8 forbids relying
  on the WFRR clamp).
- **Chiller**: `ChillerElectricEIR.cc` with the curves of the named data set in `EnergyPlus_datasets_Chillers.idf`
  (reference capacity 1758 kW/6.28 COP YT, 1758 kW/5.96 CVHE, 1495 kW/7.51 YT-VSD); power = Cap·EIR_ref·EIRFT·
  EIRFPLR; available capacity for staging = ref capacity × CAPFT only.
- **Psychrometrics** (`Psychrometrics.cc/.hh`): saturation pressure over water (Hyland-Wexler), PsyWFnTdbTwbPb,
  PsyTsatFnHPb, PsyRhoAirFnPbTdbW; use Pb = 28.72 inHg = 14.546 psia (mean station pressure of the POR).

## Appendix — ready-made climate artifact for the builder
`/tmp/harness/build/scenario_bins.csv` — columns `WBmid_F, DBmid_F, count, Hours`, **180 bins**, ΣHours =
8760.000 (scaled from N = 26,513 FM-15/FM-16 observations). Every later calculation (load, staging, tower,
water) should iterate these rows. Largest bin: WB 55 °F / DB 77.5 °F, 171.8 h.
Regenerate/verify with the recipe in Method step 2 if the builder prefers to recompute.

## Status
### Iteration 5 (after the fourth verifier report) — build command unchanged

Fixes made through `build.py` / `ctlib.py`:

1. **ECWT definition (verifier issue 3 upheld and generalised).** The water entering the chiller
   condenser is the tower *supply*, not the return: DC-02 ¶6.9 ("at that entering condenser water
   temperature"), ¶6.6 and Appendix A.2 all read that way, and ¶6.7 already uses the machines'
   minimum ECWT as a floor on the scheduled supply. `ctlib.py` now evaluates CAPFT/EIRFT at the
   supply in `simulate()` and `point_eval()`; `RedundancyCapacity_tons`, the design-point capacity
   and every scenario bin use CWS. Consequence: the whole energy/peak picture improved — the
   earlier claim that R12 (MCC spare) is infeasible is now **wrong** for CUP and LAB
   (peak 512.8 / 528 kW and 637.1 / 641.1 kW). ANNEX still exceeds its 590 kW spare
   (618 kW); the minimum peak anywhere in the admissible space for ANNEX is 524 kW
   (544 kW with redundancy met), and it is reported as the governing constraint and as a
   documented criteria conflict in `design_basis.md`.
2. **Table A-2 interpolation bug fixed (issue 2 upheld).** `factor_b` interpolated a 10 °F span with
   2 °F-spaced values; it now interpolates on the true 2 °F grid, giving B = 1.816 at 92.4 °F as the
   manual's own example requires. pHeq is taken from Table A-7 (7.59 at 120 mg/L total alkalinity)
   instead of the closed form (7.63). The PSI ceiling rises to ≈4.95–5.05 and COC is set 0.05 below
   it (3.86 / 4.76 / 3.89 as scheduled), so the ANNEX makeup is 12 575 kgal ≤ 12 600
   (issue 1 resolved; PSI at the design CWR is 5.61 on all three plants).
3. **Redundancy flow (issue 4 upheld).** Flows whose per-cell value with the largest cell out
   exceeds the VD-01 maximum or WFRR 1.25 are pruned in the scan, so no plant schedules more than
   the remaining cells can take (ANNEX 3 076/3 = 1 025, LAB 2 154/2 = 1 077 gpm/cell).
4. **Air inlet clearance (issue 5 resolved by model choice).** LAB now schedules CTX-0900-H cells
   (6 ft clearance) instead of CTX-1350 (7 ft, which cannot be held in the 62 ft S1 width at LAB
   with three cells); the layout holds 6 ft on every face and between cells.
5. **Design-point compliance added as a constraint**: the achieved CWS must not be warmer than the
   scheduled CWSDESIGN (DC-02 ¶6.9). This is what removed the earlier setpoint-infeasible designs and
   it is why reset offsets up to 12 °F are now scanned.
6. Register gains R11b (redundancy capacity at the supply temperature), R33 (ECWT = CWS) and R34
   (Table A-2/A-7 scaling-index derivation); design basis records the COC derivation with numbers,
   the F-VF fill decision and the minimum achievable peak per plant.

Result: CUP NS +299 980, ANNEX −288 750, LAB +502 118 USD; governing constraints
CUP structural capacity 0.0250, ANNEX electrical capacity −0.0475, LAB electrical capacity 0.0062.

### Iteration 4 (after the third verifier report). Build:
`cd /tmp/harness/build && python3 build.py` (~50 s; writes the 8 files and
`/filesystem/.../output/submission.zip`).

Fixed in this iteration, through the build script:
1. **Chiller power model corrected (verifier issue 4, partly upheld).** `/PLR` removed;
   `Power = N_run * (AvailCap/ReferenceCOP) * EIRFT * EIRFPLR(PLR_eff) * FRAC`,
   `FRAC = min(1, PLR/minPLR)` — exactly `ChillerElectricEIR.cc` l.2292 with l.2223-2224.
   The verifier's claim that the shipped curves are not normalised is **wrong**: our parser
   reads the `Chiller:Electric:EIR` fields at the right offsets and the curve objects
   return CAPFT 0.950 / EIRFT 0.995 (York YT 6.28), 0.980 / 0.984 (Trane CVHE),
   1.157 / 1.198 (York YT VSD) at their own reference points — no normalisation is applied
   and none is needed.
2. **Water flow rate ratio definition corrected (real bug, cause of the R7 failure).** WFRR is
   the flow through the cell divided by the cell's *nominal (rated)* flow, not by the
   scheduled per-cell flow: `wfrr = q_cell / CELLS[model]['nom']`, used identically in the
   hourly simulation, the design-point evaluation and the redundancy evaluation.
3. **Redundancy is now a filter, not a penalty (R11, R7).** `violations()` tests the
   redundancy per-cell flow and redundancy WFRR (DC-02 ¶6.3, no clamping), the design-point
   WFRR, the design-point range/approach, and the VD-01 inlet clearance of the chosen layout.
   Cell counts scanned to 3 × n_chillers; the plants now schedule 4 cells where there are
   2 chillers (CUP, ANNEX) and 3 larger cells for LAB.
4. **COC margin (issue 7).** COC is set 0.06 below the smaller of the silica and PSI
   allowances instead of on the boundary.
5. **Ranking.** Candidates are ranked on the number of *families* failed excluding R12, then
   on peak coincident demand, then on net savings, and negative-NS candidates are no longer
   discarded (a hard failure withholds the objective credit anyway, so clearing more families
   is worth more than a positive NS).
6. Schedules now carry 4/4/3 closed `M-CTWR-PLAN` outlines (one per installed cell) and
   58/58/47 `M-CTWR-SCHD` texts.

Open, and why:
* **R12 electrical capacity (hard) is infeasible for all three plants on the adopted data
  set.** Minimum peak coincident demand over the whole admissible space, computed with the
  corrected ChillerElectricEIR model: CUP ≈ 587 kW vs 528 kW spare, ANNEX ≈ 656 kW vs 590 kW,
  LAB ≈ 788 kW vs 641 kW. At the highest-load bin (DB 112.5 °F, 830/890/1090 t) two (three)
  machines at the shipped EIRFT/EIRFPLR draw 430–590 kW by themselves and the smallest
  available fan complement (one cell per 600 gpm of flow, VFD, ≥4 cells for redundancy)
  adds 40–90 kW. There is no admissible design that fits the spare. Reported honestly in
  `design_basis.md`; every other hard family is now cleared on all three plants.
* **Net savings are negative for the family-0 designs** under the corrected chiller model
  (CUP −207,826; ANNEX −249,192; LAB −206,076 USD), because the plants that clear redundancy
  need more cells and more flow than the EC-01 basic design and the aux energy grows faster
  than the chiller savings. Objective credit is therefore zero on this basis; the p-fraction
  is maximised instead.

