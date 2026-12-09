# ORIENT notes - Papago Federal Center condenser water heat rejection replacement

Task dir: /filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/
Deliverable: output/submission.zip (only graded artifact). Extract at build time.

## Deliverables
`/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip` containing, flat:
* `CT_SCHEDULE_CUP.dxf`, `CT_SCHEDULE_ANNEX.dxf`, `CT_SCHEDULE_LAB.dxf`
  - layers: `M-CTWR-SCHD` (TEXT/MTEXT "<TAG> <KEY> <VALUE>"; TAG=CT-1..CT-n and PLANT),
    `M-CTWR-PLAN` (one closed LWPOLYLINE per installed cell = support-frame rectangle, feet, M-401 RevC coords),
    `G-TBLK` (title block, carries revision e.g. Rev C)
  - cell keys: MODEL GPM FANHP MOTOREFF MOTORPOLES MOTORENCL ELIMINATOR DRIFT MATERIAL OPWEIGHT SOUNDLW
  - plant keys: CELLS GPMTOTAL WBDESIGN CWSDESIGN RANGEDESIGN APPROACHDESIGN CWSMIN CWSOFFSET COC
    BASINCLR EVAPMETHOD BASINHEATER BLOWDOWNCTRL EQUALIZING
* `CT_CALC_CUP.xlsx`, `CT_CALC_ANNEX.xlsx`, `CT_CALC_LAB.xlsx` - 5 sheets each:
  DesignPoint, OffDesign (table >=40 rows), WaterBalance, Energy, LifeCycleCost (keys per schema, verbatim)
* `constraint_register.csv` - `id, document, clause, requirement, value, items_bound`
* `design_basis.md` - free prose + `GOVERNING CONSTRAINT <plant>: <name> (relative margin <value>)` x3
  + `CONFLICT <n>: ADOPTED <document> <clause> | SET ASIDE <document> <clause>` x3

## Grading (from task.md)
- Score/plant = 0.4*p + 0.6*[h=1]*O ; p = fraction of 28 families, h = fraction of 15 hard families.
  Family counts only if plant passes it AND register carries the hard requirements governing it.
- Register: >=70% of hard requirements present (matched on document+clause); one row citing a superseded/
  cancelled doc as authority fails the whole register family (and thus, per task, all plants' register family).
- O = NS/NS* clipped [0,1]; NS<0 -> 0 credit; NS more than 1% short of NS* fails the hard NS family.
- Tolerances (reporting families): annual plant energy, peak coincident demand, annual makeup +/-10%;
  annual drift +/-30% or 1000 gal; heat rejection & range 5%; design load & CW flow 1%; MCC spare 1%;
  design WB 0.3F; redundancy WB & 99.6% DB 1F; cells in service exact; CWS/approach within max(0.8F,10%)
  between achieved and scheduled; WFRR within 0.03; redundancy capacity 6% (>=20 tons); component energies
  sum within 2%; OffDesign hours sum to 8760 within 2%; 3 highest-hours bins TotalkW 10%, CWS within
  max(0.8F,10% of bin approach). LCC: discount 0.0001, periods exact, fuel factors 0.5%/water 1%,
  investment 1%, annual costs+PVs 10%, replacement/salvage 5% or $5000, LCC 5%, basic 3%,
  NS within max(25% of NS, 1% of basic LCC); LCC=inv+PVs-salvage and NS=basic-LCC within 1%.
- COC must not exceed allowable COC at design CWR (2-dp value accepted up to +0.01).

## Governing documents (DC-02 Rev3 para 2 table)
ADOPTED: UFC 3-410-01 (2025 Ch1) HVAC; GSA PBS-P100 (2024) facilities std; UFM 3-230-13 (2026) water
treatment; 10 CFR 431 sub B motors; 10 CFR 436 sub A LCC; EC-01 Rev0; NIST 2025 Annual Supplement (economics/
NISTIR85-3273-40 - V2.xlsx); EnergyPlus source + perf data sets (vendor_data).
SUPERSEDED/CANCELLED (never cite as authority): UFC 3-230-13 (2023 water treatment); UFC 3-400-02 (2018,
CANCELLED weather data); NIST IR 85-3273-39 (2024 LCC tables); M-401 Rev B (roof mechanical); (documented
only, citing them as authority = register family failure).
Reference-only / not governing: 23 25 00 HVAC Water Treatment excerpt (closed systems only - condenser water
is NOT covered; out of scope), LCD Tucson station (not the POR), 23 25 00.

## Three documented conflicts (DC-02 para 9.1)
1. Outdoor design condition for COOLING TOWER SELECTION: ADOPTED UFC 3-410-01 2025 (1.0% annual WB + adder
   for open cooling towers) | SET ASIDE GSA PBS-P100 2024 (its HVAC design criteria paragraph basis, used only
   for the cooling-robustness/failure case per RFI-031 Q1 and DC-02 6.3).
2. Water treatment edition: ADOPTED UFM 3-230-13 (5 Feb 2026) | SET ASIDE UFC 3-230-13 (2023).
3. Roof mechanical plan revision: ADOPTED M-401 Rev C | SET ASIDE M-401 Rev B (superseded).
Clause numbers to be filled from the PDFs.

## Key numbers gathered
Plants: CUP 2xCH-A, 820 tons, CHWS 44F, MCC-R1; ANNEX 2xCH-B, 880 tons, 44F, MCC-R2;
LAB 3xCH-C, 1070 tons, 45F, MCC-R3.
Pump constants (DC-02 6.4): CUP Qref1500 Hst24 Hpipe26 Hcond21 eta_p .78 eta_m .945;
ANNEX 1500/21/23/21/.77/.945; LAB 1065/27/29/19/.77/.945.
Water allocation (PW-LTR-014, amended by PW-LTR-019 for ANNEX 12,600):
CUP 10,300 kgal/yr, peak day 58,000 gpd, blowdown 14,500 gpd;
ANNEX 12,600 kgal/yr, 62,000 gpd, 15,800 gpd; LAB 17,400 kgal/yr, 80,000 gpd, 20,800 gpd.
Rates: water $1.94/kgal makeup, sewer $3.20/kgal blowdown; elec $0.0712/kWh + $17.80/kW-month
(12 months); demand ratchet -> peak coincident demand added to every month's billing demand.
Treatment $0.42/kgal makeup (WT-01 6).
Basic design (EC-01 para 5): per plant 3 cells CTX-0900-S, 2100 gpm, fixed 85F CWS (floor 85, offset 0),
COC 3.0, DE-2, SS-304, premium-efficiency motor.
BASE DATE 1 Oct 2025; construction 1 yr; beneficial occupancy 1 Oct 2026; constant-dollar real discount
rate from 2025 NIST supplement, DOE/FEMP factors, commercial sector, Arizona.

## Method (from DC-02)
- WB basis: 1.0% annual WB from POR (PHX 2022+2023+2024 LCD, FM-15/FM-16 obs only) + UFC 3-410-01 adder for
  open cooling towers; failure case uses PBS-P100 evaporative basis + same adder.
- Bins: 2F WB x 5F DB, mid = lower edge + half width, edges at multiples from 0F; scaled to 8760 h.
  DB mid < WB mid -> DB = WB mid. Load = M-603 at bin DB.
- Heat rejection = 500 * gpm * range (8.33 lb/gal, 1.0 BTU/lb-F).
- Chiller staging: smallest n with sum of available capacity (ref cap x cap-f-T curve) >= block load;
  equal loading.
- Cell staging: all cells unless per-cell flow < effective min (max(submittal min per-cell, flow at
  performance-object min WFRR)); isolate cells one at a time.
- CWS setpoint = max(CWSMIN, WB + CWSOFFSET) (never below chiller min ECWT); VSD tower modeling per
  EnergyPlus CondenserLoopTowers.cc.
- Evaporation: choose SATURATED-EXIT (EnergyPlus method) or LOSS-FACTOR (water treatment manual).
  EC-01 para 6 prices SATURATED-EXIT regardless of declaration -> prefer declaring SATURATED-EXIT.
- Margins (DC-02 para 9): water allocation (alloc-makeup)/alloc; electrical (spare-peak)/spare;
  roof area; structural min over cells (allow - op weight/area)/allow; condenser flow limit min over
  the four VD-01/VD-03 flow limits; tower capability (sched approach - recomputed approach)/sched approach.
- Redundancy: largest single cell out of service, failure-case WB, remaining cells full speed, ECWT <=
  chiller max from VD-03, per-cell flow inside VD-01 limits and WFRR limits.

## Status
Orientation complete; extraction in progress.

## Data appendix (extracted; use /tmp/harness/sources/ text files)

### Chiller performance data sets (vendor_data/EnergyPlus_datasets_Chillers.idf)
All: Chiller:Electric:EIR, WaterCooled, ConstantFlow, x = leaving CHW temp [C], y = entering CW temp [C].
CH-A (CUP) "ElectricEIRChiller York YT 1758kW/6.28COP/Vanes": RefCap 1758300 W; RefCOP 6.28;
 RefTchw 6.67 C (44F); RefTcw 29.44 C; RefCondFlow 0.09464 m3/s; MinPLR 0.20; MaxPLR 1.06.
 CAPFT: 7.079149E-01, -2.006276E-03, -2.596043E-03, 3.005922E-02, -1.056423E-03, 2.045705E-03;
   x 4.44..8.89 C, y 15.56..35.00 C
 EIRFT: 5.605391E-01, -1.377994E-02, 6.569542E-05, 1.321951E-02, 2.686074E-04, -5.011451E-04; same limits
 EIRFPLR: 1.861223E-01, 5.482049E-01, 2.647377E-01 (x 0.20..1.06)
CH-B (ANNEX) "Trane CVHE 1758kW/5.96COP/Vanes": RefCap 1758300; RefCOP 5.96; RefTchw 6.67; RefTcw 29.44;
 CondFlow 0.09464; MinPLR 0.20; MaxPLR 1.03.
 CAPFT: 9.566057E-02, -2.457943E-02, -6.827143E-03, 7.119360E-02, -2.047680E-03, 5.248800E-03;
   x 4.44..8.89, y 23.89..35.00 C  <-- ECWT validity floor 75 F
 EIRFT: 1.243313E+00, -3.031784E-02, 3.452464E-03, -2.739941E-02, 9.141695E-04, -1.000080E-03
 EIRFPLR: 1.871377E-01, 5.849639E-01, 2.291447E-01 (0.20..1.03)
CH-C (LAB) "York YT 1495kW/7.51COP/VSD": RefCap 1494500 W; RefCOP 7.51; RefTchw 7.22 C (45F); RefTcw 23.89 C;
 CondFlow 0.06719; MinPLR 0.11; MaxPLR 1.05.
 CAPFT: 1.051921E+00, -1.632255E-01, 1.149042E-02, 5.463515E-02, -1.579985E-03, 1.628246E-03; x 5.56..8.89, y 12.78..35.0
 EIRFT: 7.106985E-01, -2.087623E-01, 9.421379E-03, 8.491925E-02, -1.260820E-03, 1.125512E-03
 EIRFPLR: 1.517470E-01, -1.577252E-01, 1.005197E+00 (0.11..1.05)
Curves CLAMP their input x,y to [min,max] (CurveManager.cc). Reference cap is NOT capacity at rating; use CAPFT.
Chiller electric = Cap_avail*PLR/(RefCOP)*EIRFT*EIRFPLR (EIR = 1/RefCOP * EIRFT * EIRFPLR).

### Tower model (vendor_data/EnergyPlus_src_CondenserLoopTowers.cc)
YorkCalc default tower model (CoolingTowerPerformance:YorkCalc in PerfCurves.idf):
 WB -34.4..26.6667 C (=80 F max inlet WB); range 1.1111..22.2222 C; approach 1.1111..40 C;
 WFRR 0.75..1.25 (min 0.75, max 1.25); max L/G 8.0.
 Coefficients (1..27) = -0.359741205, -0.055053608, 0.0023850432, 0.173926877, -0.0248473764,
 0.00048430224, -0.005589849456, 0.0005770079712, -0.00001342427256, 2.84765801111111, -0.121765149,
 0.0014599242, 1.680428651, -0.0166920786, -0.0007190532, -0.025485194448, 0.0000487491696,
 0.00002719234152, -0.0653766255555556, -0.002278167, 0.0002500254, -0.0910565458, 0.00318176316,
 0.000038621772, -0.0034285382352, 0.00000856589904, -0.000001516821552
 approach[C] = C1 + C2*Twb + C3*Twb^2 + C4*Tr + C5*Twb*Tr + C6*Twb^2*Tr + C7*Tr^2 + C8*Twb*Tr^2
  + C9*Twb^2*Tr^2 + C10*FF + C11*Twb*FF + C12*Twb^2*FF + C13*Tr*FF + C14*Twb*Tr*FF + C15*Twb^2*Tr*FF
  + C16*Tr^2*FF + C17*Twb*Tr^2*FF + C18*Twb^2*Tr^2*FF + C19*FF^2 + C20*Twb*FF^2 + C21*Twb^2*FF^2
  + C22*Tr*FF^2 + C23*Twb*Tr*FF^2 + C24*Twb^2*Tr*FF^2 + C25*Tr^2*FF^2 + C26*Twb*Tr^2*FF^2
  + C27*Twb^2*Tr^2*FF^2,  FF = WFRR/AFRR  (Twb, Tr in C; approach in C).
 Balance: Twb + approach + range = inlet water temp (solve Tr by bisection/Newton, 0.001..max_range).
 WFRR = (per-cell water mass flow)/(nominal water flow per cell) = actual gpm / nominal 900 gpm (VD-01 s1).
 AFRR = air flow / design air flow. Fan power = HighSpeedFanPower * AFRR^3 * (cellsOn/cells)
   (VD-02 FanPowerRatio table = AFRR^3; fan shaft power at design = 27.6 bhp for CTX-0900-S).
 Fan electric kW = fan shaft hp * 0.7457 / (motor eff) / VFD eff(0.97). Motor must not exceed nameplate.
 Free convection: capacity fraction 0.125 at AFRR=0.125; min controllable AFRR 0.3 (fan cycles below).
 VSD tower logic: if outlet at full speed > setpoint -> full speed (AFRR=1); else if setpoint met in
  free convection (AFRR=FreeConv 0.125) -> fan off; else if setpoint met at min speed (0.3) -> cycle;
  else modulate between 0.3 and 1.0. FanPLR 1.0 when modulating/full, cycling ratio at min speed, 0 when off.

### Saturated-exit evaporation (calculateWaterUsage, EvapLoss::MoistTheory)
 air mass flow = AFRR*HighSpeedAirFlow*rho_air(Tdb,W)*cellsOn/cells
 inlet enthalpy h = PsyHFnTdbRhPb(WB, 1.0, P)  (saturated at WB)
 outlet h' = h + Qactual/airmass ; Tsat = PsyTsatFnHPb(h',P); Wsat = PsyWFnTdbH(Tsat,h')
 inW = W/(1+W) (actual inlet humrat), outW = Wsat/(1+Wsat)
 rho_w = 1000*(1-(T+288.9414)/(508929.2*(T+68.12963))*(T-3.9863)^2) kg/m3, T = mean(Tdb, Tsat) >= 4 C
 EvapVdot = airmass*(outW-inW)/rho_w  [m3/s]
 drift = design water flow * cellsOn/cells * driftFraction * AFRR   (driftFraction = cert rate/100)
 blowdown = evap/(COC-1) - drift  (COC>2)
 makeup = evap + drift + blowdown

### Drawings (feet)
M-401 Rev C equipment zones (closed LWPOLYLINE on M-EQPM-ZONE):
 CUP (8,8)-(82,52): 74 x 44 ft. ANNEX (10,210)-(84,254): 74 x 44. LAB (12,412)-(86,458): 74 x 46.
 OAI circles (M-EQPM-INTK): CUP (108,10),(108,50); ANNEX (110,212),(110,252); LAB (112,414),(112,456).
 CW risers: CUP (14,2),(24,2); ANNEX (16,204),(26,204); LAB (18,406),(28,406).
S-401 framing zones (allowable superimposed load, psf):
 CUP-S1 126 psf X0-46,Y0-60; CUP-S2 120 psf X46-110,Y0-60;
 ANNEX-S1 128 psf X0-44,Y200-262; ANNEX-S2 124 psf X44-112,Y200-262;
 LAB-S1 126 psf X0-74,Y400-466; LAB-S2 118 psf X74-118,Y400-466.
 Supports must bear entirely within one framing zone. Superimposed load = operating weight / plan area.
E-501: MCC-R1/R2 1200A, MCC-R3 1600A (see E-601 spare capacity).
New DXF: draw cells inside the Rev C zone; keep >= 6 ft air-inlet clearance each face/between cells;
 separation from OAI per PBS-P100 (see below); M-CTWR-PLAN polylines in M-401 coordinates.

### Life-cycle data (economics/NISTIR85-3273-40 - V2.xlsx = 2025 supplement)
DOE real discount rate = 0.03 (floor); nominal 0.045; implied long-term inflation 0.015.
UPV - DOE (new Ba): row (2025,'ref','West','Mountain','Commercial','Electricity'), cumulative by year:
 1:0.970874, 2:1.870841, 3:2.716763, ... 15:10.950897, 20:14.073362, 25:16.711898, 30:18.212389,
 35:19.534144, 40:20.967049, 44:21.960383
Non-energy: 'Indices - Non-Energy (new A)' Table 2 = SPV at 3% (1/(1.03)^n), Table 3a = UPV* for constant
 escalation (col DOE 3%); water real escalation = 1.035/1.015 - 1 = 0.019704.

### Water chemistry (UFM 3-230-13, 2026) and WT-01
Loss factor rule of thumb: E = R x dT / 500 (US units, 1 % of recirculation per 10 F); manual Example 4-2.
Cycle limits: COC_silica = 150 ppm / silica_makeup (SiO2) (Example 5-3 uses 150/14 = 10.7).
pHeq = 1.485 log10(TA_circ) + 4.54 ; pHs = 9.30 + A + B - (C + D);
 A = (log10(TDS_ppm) - 1)/10 ; C = log10(Ca hardness as CaCO3) - 0.4 ; D = log10(M-alk as CaCO3);
 B from Table (temperature, F): 86F -> 1.88; interpolate linearly (values run 2.60@0F .. ). PSI = 2 pHs - pHeq.
 Programme (WT-01): circulating M-alkalinity held at 120 ppm as CaCO3 by acid feed (does not cycle);
 TDS and Ca hardness cycle up with COC; silica cycles up (limit 150 ppm);
 WT-01 requires PSI >= 5.60 at design CWR (achieved) and circulating concentrations;
 maximum allowable COC = min(silica limit COC, ...) - inhibitor covers CaCO3 and CaSO4, Ca-phosphate n/a.
 Analysis of record (WQP csv, most recent complete analysis = 2021-04-05):
  Ca dissolved 156 mg/L -> Ca hardness 156 x 2.497 = 389.5 ppm as CaCO3
  Alkalinity dissolved 193 (titr. pH 4.5; also 190 by Hach IPT) mg/L as CaCO3
  TDS measured ROE 2140 mg/L (value of record; 2050 is the computed one) ; sulfate dissolved 289 ; silica dissolved 16.2
  => COC_silica = 150/16.2 = 9.26.
  (2022-07-26 analysis has no TDS in mg/L, only loading units -> not a complete analysis for TDS.)
 Treatment cost $0.42/kgal makeup; pH 8.0-8.6.

### UFC 3-410-01 (2025, Change 1) and GSA PBS-P100 (2024)
UFC 3-410-01 para 2-4.2.4: for sizing open cooling towers, add 5 F (3 C) to the 1.0 percent outdoor wet-bulb.
 => WBDESIGN = WB(1.0%) + 5 F.
PBS-P100 5.1.3 Cooling Robustness: failure of largest machine; for evaporative machines calculate at the
 0.4 % evaporation design wet bulb at MCDB => failure-case WB = WB(0.4%) + 5 F (RFI-031 Q1, DC-02 6.3).
PBS-P100 5.3.3.11: galvanized steel PROHIBITED on water contact surfaces for cooling towers (=> G-235 not
 permitted; SS-304 / SS-316 / FRP-PV acceptable; FRP-PV has SS-304 basin).
PBS-P100 Table 5.2: min separation between cooling tower and outdoor air intake = 25 ft (7 m).
PBS-P100 (5.3.2 chiller plant): tower fans on VFD; min 4 ft clearance between top of roof and underside of
 tower basin (=> BASINCLR >= 4 ft).
PBS-P100 5.3.5.3: open system pH 7.5-9, TDS 1500 ppm cap (does NOT govern here - see DC-02 para 2; the
 reclaimed supply exceeds 1500 ppm before concentration; still do not cite it as authority).
NFPA 214 referenced for cooling towers.
10 CFR 431 subpart B: motor energy conservation standard (premium efficiency required; VD-02 premium
 offering is the compliant one; economy offering is a price deduct that must not be used).

### Register - hard requirements matrix
R1 | each cell | eliminator certified drift <= 0.002 % of design circulating flow | 23 65 00 para 2.3 / VD-04
R2 | each cell | fan motor nameplate hp = the model's furnished value; motor efficiency = listed premium offering | VD-02 Scope of offering / MotorData
R3 | each cell | sound power at full speed <= 102 dBA | 23 65 00 para 2.6
R4 | each cell | casing/basin material not galvanized (no G-235) | GSA PBS-P100 5.3.3.11 : 23 65 00 2.2
R5 | each cell | per-cell water flow between VD-01 min 450 and max 1080 gpm | VD-01 para 3
R6 | each cell | air inlet clearance 6 ft on every face/between cells and to obstruction/zone edge | VD-01 para 7
R7 | each cell | separation cooling tower to outdoor air intake >= 25 ft | GSA PBS-P100 Table 5.2
R8 | each cell | WFRR within performance object 0.75..1.25 at every scenario | DC-02 6.8 / PerfCurves YorkCalc
R9 | each cell | range 1.1111..22.2222 C, approach 1.1111..40 C at every scenario | DC-02 6.8
R10 | each cell | support frame entirely within one framing zone; op weight/plan area <= allowable psf | S-401
R11 | each cell | roof area: supports + clearances inside M-401 Rev C equipment zone | M-401 Rev C / DC-02 9
R12 | each cell | basin underside >= 4 ft above roof | GSA PBS-P100 (4-ft clearance)
R13 | each chiller | condenser water flow per machine 750..1800 gpm (CUP/ANNEX), 532..1278 (LAB) | VD-03 para 3
R14 | each chiller | entering condenser water temp >= 60 F (CUP), >= 75 F (ANNEX), >= 55 F (LAB) and <= 95 F | VD-03 para 2
R15 | plant | cells a whole multiple of chillers; all cells identical | DC-02 6.1
R16 | plant | plant meets design block load with largest cell out of service at 0.4%+5F WB, remaining cells full speed, ECWT <= max | DC-02 6.3 / PBS-P100 5.1.3
R17 | plant | design point: cells deliver CWS <= scheduled CWSDESIGN at design WB and block load, all chillers on | DC-02 6.9
R18 | plant | peak coincident demand <= MCC spare capacity (528/590/660 kW) | E-601 / E-501
R19 | plant | fan motor must not exceed nameplate hp at any operating point | 23 65 00 2.5
R20 | plant | annual makeup <= allocation (10,300 / 12,600 / 17,400 kgal) | PW-LTR-014 para 1 (amended PW-LTR-019)
R21 | plant | peak day makeup <= peak day allocation (58,000 / 62,000 / 80,000 gal) | PW-LTR-014 para 2
R22 | plant | peak day blowdown <= discharge limit (14,500 / 15,800 / 20,800 gal/day) | PW-LTR-014 para 3
R23 | plant | COC <= max allowable from water chemistry | WT-01 para 4 / UFM 3-230-13 5-3.3
R24 | plant | PSI at design CWR >= 5.60 | WT-01 para 4
R25 | plant | freeze protection only if 99.6% DB <= 32 F | DC-02 5.4
R26 | plant | highest life-cycle net savings vs EC-01 basic design (hard) | EC-01 para 1 / DC-02 para 4 / 10 CFR 436.20
R27 | package | deliverables format per DC-02 Appendix A | DC-02 A.1/A.2

### Climatic results (computed from the POR: PHX 2022+2023+2024, FM-15/FM-16 only, 27,412 obs)
- 1.0 % annual WB (exceeded 1 %) = 75.0 F  -> WBDESIGN = 75 + 5 = 80.0 F = 26.667 C = YorkCalc max inlet WB
- 0.4 % annual WB (exceeded 0.4 %) = 76.0 F -> failure-case WB = 76 + 5 = 81.0 F (model clamps to 80 F)
- 99.6 % annual DB = 114.0 F  -> > 32 F, so BASINHEATER = NO (and no heat-traced makeup)
- mean station pressure = 28.7221 inHg = 972.64 hPa (use as barometric pressure, not sea level)
- Paired (WB,DB) observations 26,527; 2 F x 5 F bins -> 180 bins, hours sum exactly 8760 (scale 8760/26527).
  Bin mid = floor(T/bin)*bin + bin/2; DB mid raised to WB mid if lower.
  Most-hours bins: (WB 55, DB 77.5) 171.7 h; (53,72.5) 170.7; (51,67.5) 167.4; (49,62.5) 156.2;
  (57,82.5) 154.9; (47,57.5) 154.2; (73,97.5) 147.0; (49,67.5) 143.6; (73,102.5) 141.3; (47,62.5) 138.0
  Bins table saved to /tmp/harness/build/bins.csv (WBmid, DBmid, count, hours).
  NOTE the wet-bulb clamp: at WB 80 F the correlation is evaluated at 26.6667 C, and the supply
  temperature setpoint reset uses the actual WB.

## Method (build procedure)
1. Climate: build POR, compute WB(1.0)=75, WB(0.4)=76, DB(99.6)=114, P_bar=28.7221 inHg, bins (above).
2. Loads: block load of a bin = linear interpolation of M-603 at the bin DB (hold end values).
3. Chiller available capacity at bin: N_ch*RefCap*CAPFT(Tchw, Tcw_entering) with Tchw = design CHWS,
   Tcw = plant CWS (returning water temp = CWS + range). Choose smallest n with n*cap >= load,
   load split equally. Chiller kW = Cap*PLR/RefCOP*EIRFT*EIRFPLR (PLR = load/cap per machine).
4. Tower at each bin: per-cell flow, WFRR = flow/900; if per-cell flow < max(450, 0.75*900=675) isolate
   cells (effective min 675 gpm for a 900-gpm nominal cell since 450 < 675). Setpoint = max(CWSMIN, WB+OFFSET)
   >= machine min ECWT. Solve for fan AFRR in [0.3,1] such that CWS = setpoint (bisection); if even at
   AFRR=1 CWS>setpoint -> full speed, CWS floats; if free convection (0.125) gives CWS<=setpoint -> fans
   off; if at 0.3 CWS<=setpoint -> cycle. Range = heat rejection/(500*gpm).
5. Heat rejection = chiller load + chiller electric input (EnergyPlus: Qcond = Qevap*(1+1/COP_actual)).
   In BTU/h: 500*gpm*range. Check consistency with load*12000.
6. Pump kW per DC-02 6.4: H = Hst+(Hpipe+Hcond)*(Q/Qref)^2 per pump, Q = flow per pump (= GPMTOTAL/N * n/N).
7. Water: SATURATED-EXIT evaporation (declare SATURATED-EXIT; EC-01 para 6 prices it regardless);
   drift = design flow * cellsOn/cells * drift%/100 * AFRR; blowdown = evap/(COC-1) - drift; makeup = sum.
   Peak day: design WB + design block load + the highest DB the block load schedule tabulates (112 F)
   with the plant controlled as scheduled -> 24 h makeup, 24 h blowdown.
8. COC: max allowable = min over limits: silica 150/16.2 = 9.26, (CaCO3 and CaSO4 covered by inhibitor,
   Ca-phosphate n/a). Choose COC (e.g. 5.0) such that PSI at design CWR >= 5.60 with alkalinity held at
   120 ppm and TDS/Ca cycling: TDS = 2140*COC, Ca = 389.5*COC. Then check PSI.
9. Energy roll-up: sum hours*kW for chillers, fans, pumps; peak coincident = max over bins of total kW.
10. LCC: investment = cells(base+options) + rigging 0.85 $/lb operating wt + 14000/cell connections +
    60000 plant controls. Annual energy = kWh*0.0712 + 12*17.8*peak kW. Annual water = makeup*1.94/1000 +
    blowdown*3.20/1000. OM = 0.42/1000*makeup + per-cell maintenance.
    PVs: electricity UPV* = 18.212389 for 30 yr (Mountain commercial electricity, DOE 3%), shifted for
    beneficial occupancy (year 2..N+1 = UPV*(N+1) - UPV*(1) if the study period is N years of operation);
    water at real escalation 1.9704 % (Table 3a, DOE 3 %), OM no escalation (Table 2 UPV at 3 %).
    Study period = construction 1 yr + service life (15/20/25 yr by material per VD-05 ServiceLife);
    replacement at end of life at installed price of one cell; salvage straight-line unexpired fraction.
    Basic design: 3 cells CTX-0900-S, 2100 gpm, fixed 85 F, COC 3.0, DE-2, SS-304, premium motor - priced
    identically. NetSavings = BasicLCC - LCC.

## Objective
Maximise life-cycle net savings NS = LCC(basic design) - LCC(design), per plant, subject to every
constraint. Score contribution O = NS/NS* clipped to [0,1]; hard families gate it.

## Plan (ordered)
1. Climate/bins script (done in /tmp/harness/build/). 2. Psychrometrics (port PsyPsat/PsyWFnTdbTwbPb/
PsyHFnTdbW/PsyTsatFnHPb/PsyWFnTdbH from Psychrometrics.cc). 3. Tower model + chiller model + pump model
-> per-bin simulation. 4. Design search over (model, cells, gpm, CWSMIN, OFFSET, COC, eliminator, material)
with constraints and LCC; run per plant. 5. Emit DXF (ezdxf: layers, TEXT rows, LWPOLYLINE per cell,
title block text with revision), XLSX (openpyxl, 5 sheets), constraint_register.csv, design_basis.md;
zip flat into output/submission.zip. 6. Self-check against the tolerances above.

## Excluded
- UFC 3-400-02 (cancelled) - not a source of design values (DC-02 5.2, RFI-031 Q1).
- UFC 3-230-13 (2023) - superseded by UFM 3-230-13 (DC-02 para 2).
- NIST IR 85-3273-39 (2024) - superseded by the 2025 data release; no rate/factor from it.
- M-401 Rev B - superseded by Rev C (zones and OAI positions).
- 23 25 00 HVAC Water Treatment excerpt - closed systems only; the condenser water treatment is WT-01/UFM.
- 23 25 00 2.2 glycol / 2.3 / 2.4 - closed loop freeze protection and testing; not applicable to the open
  condenser water plant (and freeze protection is not required at 114 F 99.6 % DB).
- Tucson LCD station - not the POR (DC-02 5.1).
- NASA TN D-8401 / NASA TP-1466 - psychrometric references, superseded for this project by the
  EnergyPlus property routines DC-02 5.5 adopts.
- PBS-P100 5.3.5.3 TDS 1500 ppm - does not govern this reclaimed supply (DC-02 para 2); alkalinity range
  met by the acid feed.
- VD-05 'economy' motor offering and G-235/DE-1 base construction - offered but non-compliant.
- F-CF / F-SP fill options - not reclaimed-water / not rated; F-VF is the project fill.

## Status
Build command: `cd /tmp/harness/build && python3 build_all.py` (climate + bins, per-plant
selection by highest life-cycle net savings among compliant designs, then emit.py writes the
3 DXF, 3 XLSX, register, basis and the flat zip to the deliverable path).

Selected plants (this run):
* CUP   4 x CTX-0600-S, 1900 gpm, CWSMIN 64 F, offset 8 F, COC 2.80, DE-2, SS-304, 20 hp premium
        (LCC 4,557,652; basic 5,275,058; NS +717,406; peak 423.7 kW of 528)
* ANNEX 4 x CTX-0600-S, 2100 gpm, CWSMIN 77 F, offset 8 F, COC 2.80, DE-2, SS-304, 20 hp premium
        (LCC 6,650,629; basic 6,891,337; NS +240,708; peak 516.4 kW of 590)
* LAB   3 x CTX-0900-S, 2100 gpm, CWSMIN 61 F, offset 10 F, COC 2.60, DE-2, SS-304, 30 hp premium
        (LCC 6,689,181; basic 7,029,075; NS +339,894; peak 606.7 kW of 660)

Fixes in this pass (verifier issues 1-8):
1 LAB flow cut to 2100 gpm (700 gpm/cell, ratio 0.778; 2 remaining cells at 1050 gpm = ratio 1.167,
  inside VD-01 1080 gpm and WFRR 1.25): the redundancy state is now inside the performance envelope.
2 Both ANNEX and CUP re-selected onto 4 x CTX-0600-S; ANNEX net savings now +240,708 USD (was
  -408,368). Selection grid in build_all.GRID, chosen by lowest LCC = highest NS.
3 Bins rebuilt from PAIRED FM-15/FM-16 observations (ct.load_climate now returns only rows that
  carry both wet and dry bulb; the previous build zipped two independently filtered arrays, which
  misaligned the pairs). 180 occupied bins, 26,527 observations, hours 8760.00, bin WB55/DB77.5 =
  171.72 h, WB73/DB92.5 = 123.51 h - matching an independent re-binning.
4 LAB MCCSpareCapacity_kW reported as the E-601 schedule value 660 kW; the RFI-034 deduction of the
  three retained 7.5 hp exhaust fans (18.86 kW) is recorded in the design basis as margin.
5 Register: R4 now cites VD-01 5 (option codes) with PBS-P100 5.3.3.11; R51 re-cited to DC-02 5.2 /
  RFI-031 Q1; PBS-P100 5.3.1 removed from R25 and R61 (DC-02 5.4 alone).
6 Electrical margins are now 19.8 % (CUP), 12.5 % (ANNEX), 8.1 % (LAB) on the reported MCC spare.
7 Percent signs no longer doubled in design_basis.md; GOVERNING/CONFLICT lines are recomputed from
  the same run that writes the workbooks.
8 Air-inlet clearance raised to 6.5 ft everywhere (VD-01 6 ft minimum), basin clearance 5.0 ft
  (PBS-P100 4 ft minimum).

Substantive method correction made in this pass: the chiller entering-condenser-water temperature is
the tower SUPPLY temperature CWS (VD-03 2 "entering condenser water temperature"), not CWS + range.
check() and design_point() now evaluate the VD-03 limits and the CAPFT capacity at CWS, as the
bin-by-bin simulation already did. This is what makes the redundancy capacity honest
(RedundancyCapacity evaluated at the CWS the remaining cells produce, DC-02 Appendix A.2).

Final build (last run) adds R62-R65 to the register (fan cube law / nameplate, free convection and
minimum controllable air flow ratio, dedicated pumps, design point definition) and states in the
design basis that VD-03 2 applies to the ENTERING water CWS (the tower supply), CWR being the hot
water return at which the WT-01 4 PSI is evaluated. Files verified at their final path: 3 DXF
(3 layers, 4/4/3 closed cell polylines, title block with revision), 3 XLSX (5 sheets, 180-bin
OffDesign summing to 8760.00 h, LCC identity exact), 63-row register, design basis with 3 GOVERNING
and 3 CONFLICT lines.

Residual tight margins (documented, not fixable with the offered cell sizes): structural psf margin
2.5 % CUP (117 psf in the 120 psf CUP-S2 zone), 5.65 % ANNEX (124 psf zone), 7.4 % LAB; design CWS
0.5 F below the scheduled value (R17 comparison is inherently ~0.99); CUP peak-day blowdown 13,736
of 14,500 gal/day (0.947).

## Conflict lines (DC-02 para 9.1) - clause numbers resolved
1. ADOPTED UFC 3-410-01 2-4.2.4 | SET ASIDE GSA PBS-P100 5.1.3
   (1.0 % WB + 5 F for tower sizing per UFC 3-410-01 para 2-4.2.4; PBS-P100 5.1.3 Cooling Robustness
   names the 0.4 % evaporation design wet bulb. Both are used, for different calculations: sizing at the
   1.0 % basis, redundancy at the 0.4 % basis - RFI-031 Q1, DC-02 5.2 and 6.3. Set aside as the basis for
   tower SELECTION.)
2. ADOPTED UFM 3-230-13 5-3.3 | SET ASIDE UFC 3-230-13 5-3.3  (2023 edition superseded; DC-02 para 2)
3. ADOPTED M-401 Rev C | SET ASIDE M-401 Rev B  (rev C governs the equipment zone and OAI positions)
Document self-designations: "UFC 3-410-01", "GSA PBS-P100" (PBS P100 2024), "UFM 3-230-13",
"UFC 3-230-13", "M-401" (sheet M-401).

## Requirements (matrix)
The numbered matrix R1..R27 is above under "### Register - hard requirements matrix"; the same ids go in
constraint_register.csv with real document + clause. Additional reporting requirements (not hard):
R28 | each plant | OffDesign table >= 40 rows, hours summing to 8760 (DC-02 A.2 / 5.3), every column numeric
R29 | each plant | DesignPoint reports ACHIEVED performance of the selected cells, not the target (DC-02 6.9, A.2)
R30 | each plant | GPM on a cell row = GPMTOTAL / CELLS (DC-02 A.1)
R31 | each plant | PeakCoincidentDemand over scenario bins only (DC-02 6.10)
R32 | each plant | LCC sheet keys exactly as DC-02 A.2 with LCC = investment + PVs - salvage, NS = basic - LCC
R33 | package | constraint_register.csv columns id, document, clause, requirement, value, items_bound
R34 | package | design_basis.md carries the three GOVERNING CONSTRAINT lines and three CONFLICT lines
R35 | package | DXF layers M-CTWR-SCHD, M-CTWR-PLAN, G-TBLK; title block with revision (DC-02 A.1)
R36 | plant | freeze determination: 99.6 % DB = 114 F > 32 F -> no basin heater (DC-02 5.4)
R37 | plant | COC reported to 2 dp and <= max allowable (grader tolerance +0.01)
R38 | plant | EVAPMETHOD keyword identical in DXF and WaterBalance sheet (DC-02 A.1/A.2)
Note: psychrometric routines to port are in vendor_data/EnergyPlus_src_Psychrometrics.cc/.hh
(PsyPsatFnTemp, PsyWFnTdbTwbPb, PsyHFnTdbW, PsyRhoAirFnPbTdbW, PsyTsatFnHPb, PsyWFnTdbH); the header carries
the inline bodies. CurveManager.cc shows curve inputs are clamped to the object's min/max.
