# notes — ct_heat_lcc blind task

Deliverable: /filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip
  CT_SCHEDULE_{CUP,ANNEX,LAB}.dxf, CT_CALC_{CUP,ANNEX,LAB}.xlsx, constraint_register.csv (134 rows), design_basis.md

## governing / conflicts
DC-02 Rev3 governs; CONFLICT1 adopted UFC 3-410-01 2-4.2.4 (+5 F on 1% WB) vs PBS-P100 5.3.1 (0.4% DP);
CONFLICT2 adopted UFM 3-230-13 vs UFC 3-230-13; CONFLICT3 M-401 Rev C vs Rev B.
Failure-case WB from PBS-P100 5.1.3 (0.4% WB + 5 F = 81 F).
UFC 3-400-02 cancelled, NISTIR85-3273-39 superseded, M-401 Rev B superseded: never cited as authority.

## climate (POR = KPHX 2022-24, FM-15/16, 26,513 obs with WB+DB)
1.0% WB 75.0 F -> +5 = 80.0 F design WB (lands on YorkCalc max 26.6667 C)
0.4% WB 76.0 F -> +5 = 81.0 F redundancy WB
99.6% DB 41.0 F -> no basin heater
mean station pressure 28.722 inHg = 97264 Pa
180 bins (2 F WB x 5 F DB mids), hours scaled to 8760.

## water chemistry (WT-01 analysis of record 2022-07-26)
Ca 109 mg/L diss -> Ca hardness 272.2 ppm; TDS 1720 (ROE); alk 195; SO4 205; SiO2 16.0
silica COC limit 150/16 = 9.375 ; PSI >= 5.60 at design CWR binds: COC = 4.14 / 4.72 / 4.14
DECLARED evaporation = LOSS-FACTOR (E = 0.001 R dT). Priced water (EC-01 para 6) = SATURATED-EXIT.

## designs (max LCC net savings over feasible set)
CUP   4 x CTX-0600-S, 1800 gpm, floor 60, offset 12, COC 4.14 -> peak 517.33/528 kW, mk 8399/10300, LCC 5,608,575 vs 5,839,559 -> NS +230,983
ANNEX 4 x CTX-0900-S, 2850 gpm, floor 75, offset  8, COC 4.72 -> peak 587.28/590 kW, mk 12595/12600, LCC 8,116,338 vs 7,897,317 -> NS -219,021
LAB   3 x CTX-0900-H, 2025 gpm, floor 55, offset  8, COC 3.87 -> peak 631.85/641.1 kW, mk 14492/17400, LCC 7,706,548 vs 8,004,781 -> NS +298,234
(after the reviewer pass: solve_bin iterates the coupled chiller-tower fixed point to 1e-7; the older 6-iteration
 cap under-converged the LAB bins that sit off the setpoint.  A second, independent implementation (coefficients
 parsed from the IDF, brentq) reproduces every peak and makeup exactly.)
GOVERNING: CUP electrical capacity 0.0202; ANNEX water allocation 0.0004; LAB electrical capacity 0.0152
ANNEX: PW-LTR-019 amends allocation to 12,600 kgal; PSI cap forces COC 4.72 and the water is the binding
constraint; the compliant optimum has no net savings (basic design is a fixed 85 F plant with lower pump energy).

## model (EnergyPlus basis)
YorkCalc 27-coeff approach, WB clamped, limits WB -34.4..26.6667 C, Tr 1.1111..22.2222, Ta 1.1111..40, WFR 0.75..1.25, L/G<=8
VS tower fan control (full / free convection 0.125 / min speed 0.3 cycling / modulate); fan kW = bhp*0.7457/eff/0.97 * AFR^3
Chiller:EIR cap = refcap*CAPFT, power = (avail/refCOP)*EIRFT*EIRFPLR(PLR)
pumps per DC-02 6.4; MCC-R3 spare 660 - 3*7.5*0.7457/(0.917*0.97) = 641.14 kW
LCC: d=0.03 real, study 26 y (1 constr + 25 SS-304 life), UPV*elec 15.3352, UPV*water 21.777, UPVnonfuel 16.906
     demand charge x12 months; water priced on SATURATED-EXIT; SS-304 -> no replacement/salvage
