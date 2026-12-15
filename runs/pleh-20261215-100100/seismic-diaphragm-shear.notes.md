
## Building B - seismic diaphragm / shear wall delegated design (final state)
- Deliverable: /filesystem/.../output/submission.zip (5 files at archive root).
- SFRS: intermediate precast shear walls (UFC 3-301-01 Table 3-1 row A.6): R=4, Omega0=2.5 (2.0 collectors), Cd=4; SDC D, RC III, Ie=1.25, SDS=0.44, SD1=0.24, Site D.
- Analysis: DAP-2 Rev 1 implemented in /tmp/harness/x (bldg.py Stage A verified vs Appendix A VP-1; stageb.py Stage B membrane FE 392 Q4 elements; driver.py 10 base cases + 4 100/30 combos; final_design.py design; mk_*.py write the 5 files).
- Deck zones (S-201 note 2): Z1 P5, Z2 P5, Z3 P5, Z4 P4, Z5 P4, Z6 P5, Z7 P5, Z8 P4, Z9 P4, Z10 P5, Z11 P5, Z12 P4; max unit shear 1058 plf (Z10); defl 0.861 in -> Cd d/Ie = 2.76 <= 4.0 in.
- Wall lines: JC1 x1, base tie-downs S BA2 / N BA1 / W BA2 / E BA2, WA1 @ 10 ft; chords CH-S/N C2, CH-W/E C1, DR-W C2, others C1, OP C1.
- Cost USD 361,880 vs cap 395,000. Register 96 rows.
- Conflicts: RC II cover vs RC III (SDC-02 s2), GEO-2019-118 Parcel 4B Site C vs GEO-2026-071 Site D, ASCE7-16/RCII USGS json vs ASCE7-22/RCIII, detailed PC-101 vs as-built ERL-2026-08/scan (D-3 15.5, D-4 109.5, L-2 16 ft @154, EY-1 44 ft), wind memo not governing, A-101 Rev1 superseded.
