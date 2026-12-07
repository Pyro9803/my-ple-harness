# Notes (orient ran out of time; this is its last reply)

Time ran out before I could write `notes.md` — here is the full ORIENT result as text (only `/tmp/harness/deliverables.txt` was written; sources are saved under `/tmp/harness/sources/`).

**Deliverable** (written to `/tmp/harness/deliverables.txt`): `/app/files/frontier__DCBim__p6_002/submission/model.ifc` — IFC4 STEP, one `IfcBuilding` per program item with extrusions + `DCD_Layout` pset, `DCD_Networks` JSON pset on `IfcSite`.

**Files read** (all copied to `/tmp/harness/sources/`): `Task.md`, `agent_view.json` (+ `brief_document` extracted separately), `docs/ifc_contract.md`, `docs/example.ifc`, `submission/model.ifc` (stub), `oracle_client.py`. Governing doc = `brief_document` for all numbers; `ifc_contract.md` v1.1 governs serialization (storeys, GFA, semantic gate); Addendum A supersedes §2.2 height (13.8 m vs 45 m) and adds storey/GFA rules.

**Key computed facts**
- Lot 320×280 = 89,600 m²; 15.1 % building-footprint cap = **13,529.6 m²** (basins/berms exempt).
- 3 halls would need 4,500×3 + 1,000 + 500 + 800 = 15,800 > cap ⇒ **conflict**: prose says "two data halls" (DH_P1 ph1 south, DH_P2 ph2 north) while `program` says DH_P2 `count: 2`. 2 halls ⇒ 9,000+1,000+500+800 = **11,300 ≤ 13,529.6 ✓**. Recommendation: model exactly **2 data halls** (prose governs; 3 halls make the 15.1 % cap unsatisfiable).
- GFA: 7,200 m² each ⇒ footprint 4,500 × **2 storeys** = 9,000 ✓; height 9 m (floor-to-floor 4.5, within 3.2–5.5), ≤ 13.8 m. Storeys must be real `IfcBuildingStorey` entities (elev 0 and 4.5) + `GrossFloorAreaM2` within 1 %.
- Noise (Lw − 20log₁₀d − 11, receiver 1.5 m, source z = max(height,2), 10 dB IL if LOS blocked): DH 83.5 dB ⇒ 32.2 m (10.2 m w/IL); CTP 100 dB ⇒ 215 m (68 m w/IL); **GEN 106 dB ⇒ 429 m (135.7 m w/IL)** — site is only 320×280, so GEN **must** be LOS-screened from both R1 (−25,140) and R2 (160,−30) by a berm/building, and energetically summed with all other sources ≤ **42.35 dB**.
- Stormwater: RET area ≥ 11.8 % of (roofs + roadways) ≈ 0.118 × (11,300 + ~1,800) ≈ **1,550 m²**, far above the 100 m² minimum; extrude below grade so max Z = 0.
- Budgets: MV + 0.3·road ≤ **473** total, **≤ 314** for Phase 1; reference cost 454.7; objective = MV + 0.3·road.
- Setbacks: 18 m from every lot line (all buildings); 8 m wetland buffer — WET1 (15–160, 90–180), WET2 (200–320, 55–160); no road crosses either; MV may cross. Upland corridor ≈ x 168–192, y 100–160.
- H-1 (generator yard) ≥ **28 m** from every occupied structure (halls, SUB, CTP); every occupied/hazardous structure within **18 m** of a conforming road; one continuous road from a single south entrance (y = 0) with entrance drawn within 2 m of the frontage; MV drawn within 5 m of served structures; total MV length ≥ greatest straight-line distance served; graph edges `power_feed`/`utility_feed` need `via` = MV network id; no utility beneath a different-phase building footprint; segments ≥ 0.5 m, joins ≤ 2 m.

**Excluded (non-binding)**: §2.1 retail loading berth, §2.4 heritage tree, §4.3 watercourse, §4.5 FEMA Zone A, §6.1 sewer (none within 60 m), §7.2 model homes, Sch. B H-2/H-3, Sch. C open-lot storage/utility cabinets.

**Plan / status**: build the IFC generator script under `/tmp/harness/build/`, place halls south/north, GEN east behind berm + CTP, SUB near POI (320,195), roads through the corridor to the south entrance, MV POI→SUB→halls; no oracle calls will succeed (blind run) so serialization must be verified locally against `docs/example.ifc` conventions. `notes.md` and `hard.txt` were not yet written — HARD list would be: 15.1 % footprint cap, 8 m wetland buffers (no roads/structures), 18 m lot-line setback, 28 m H-1 separation, 18 m road proximity, 13.8 m height, 42.35 dB noise, 11.8 % retention, 473/314 cost caps, phase-tagging and no cross-phase utility under footprints.