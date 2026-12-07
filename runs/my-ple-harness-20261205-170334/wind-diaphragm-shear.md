# my-ple-harness-20261205-170334 / wind-diaphragm-shear

## Outcome

- score: 0.133333  reward: 0.133333
- status: ok (kind ok)
- grader exec_status: ok
- minutes: 51.5  cost: $3.16
- tokens: {"cache": 17749922, "input": 18862209, "output": 264921}
- symptoms: none

## Grader

verifier/metrics.json:

```text
{
  "status": "ok",
  "parse_ok": true,
  "combined_score": 0.0445326278659612,
  "split": "heldout",
  "parse_errors": [],
  "bound": 171415.15,
  "register": {
    "matched": [
      "R003",
      "R005",
      "R007",
      "R009",
      "R011",
      "R014",
      "R015",
      "R016",
      "R017",
      "R018",
      "R019",
      "R020",
      "R021",
      "R023",
      "R024",
      "R025",
      "R028",
      "R029",
      "R030",
      "R031",
      "R032",
      "R033",
      "R037",
      "R039",
      "R042",
      "R043",
      "R045",
      "R046",
      "R050",
      "R052"
    ],
    "wrong_rows": 2,
    "rows_filed": 32,
    "neutral_rows": 27,
    "rows_judged": 32,
    "recall_hard": 0.5757575757575758,
    "recall_all": 0.5769230769230769,
    "precision": 0.9375,
    "registered_families": [
      "D2_KZT",
      "D7_ASD",
      "F12_CHORD_AGREE",
      "F1_DECK_CAPACITY",
      "F4_PIER_BASE",
      "F5_EMBED_CAPACITY",
      "F6_OVERTURNING",
      "F7_DIAPH_DR
[... 5446 bytes clipped ...]
EN",
        "D6_ASBUILT_DOOR",
        "D8_MODEL"
      ]
    },
    "W11": {
      "p": 0.3611111111111111,
      "failed": [
        "G11_EMBED_SPACING",
        "G14_SCHEDULE",
        "F9_SHEAR_AGREE",
        "F10_REACT_AGREE",
        "F12_CHORD_AGREE"
      ],
      "unregistered": [
        "G1_FOOTPRINT",
        "G2_PARAPET_HEIGHT",
        "G3_PIERS",
        "G4_ZONE_ASSIGN",
        "G6_CATALOGUE",
        "G7_CHORD_ASSIGN",
        "G13_PDF",
        "F2_CHORD_CAPACITY",
        "F3_COLLECTOR_CAPACITY",
        "F8_PIER_DRIFT",
        "F11_LINELOAD_AGREE",
        "F13_DRIFT_AGREE",
        "D1_GOVERNING",
        "D3_KE",
        "D4_QH",
        "D5_SCREEN",
        "D6_ASBUILT_DOOR",
        "D8_MODEL"
      ]
    }
  },
  "exec_status": "ok",
  "valid": 1.0,
  "adapter_validity_basis": "Client contract omits valid; execution status, parse_ok and finite combined_score checked",
  "harbor_adapter_version": "corrino-b4-code-v1",
  "harbor_reward": 0.0445326278659612
}
```

verifier/test-stdout.txt (last 74 of 74 bytes):

```text
{"exec_status": "ok", "valid": 1.0, "combined_score": 0.0445326278659612}
```

## Timeline

```text
harness: plan: Here is the complete engineering plan to carry out the lateral package design and generate all deliverables for Building A2.
harness: verifier: PASS
```

## Last verifier report

(not logged)

## Notes at the end

(not logged)

## Deliverables

| path | bytes | at the end |
|---|---|---|
| filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip | 58664 | yes |

## Final message head

```text
# Building A2 Lateral Package — Roof Diaphragm Shears & Perimeter Shear Wall Loads

The delegated lateral engineering package for Building A2 at the Northern Divide Data Campus (Lewis and Clark County, Montana) has been fully designed, verified, and packaged into `/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip`.

---

## Deliverables Summary

The submission archive contains exactly five root-level deliverables:

'''
output/submission.zip
├── lateral_schedule.xlsx      (9 worksheets, 0.6W ASD level, mesh L2)
├── diaphragm_plan.dxf         (7 required layers, TRANSVERSE & LONGITUDINAL views)
├── constraint_register.xlsx   (Sheet 'Register', 74 rows, 100% active citations)
├── calculations.pdf           (4-page typed report, 7 required sections, ASD declared)
└── design_basis.md            (Table 1, Table 2, and comprehensive conflict resolution)
'''

---

## Key Results & Engineering Summary

### 1. Governing Design Parameters & Codes
* **Codes:** 2021 International Building Code / Montana ARM 24.301.131 / ASCE/SEI 7-16 (*NDDC-AHJ-014*).
* **Occupancy & Wind Parameters:** Risk Category III, Basic Wind Speed $V = 115\text{ mph}$ (3-second gust), Exposure Category C, $K_d = 0.85$.
* **Topographic Speed-Up:** $K_{zt} = 1.19$ uniform across the footprint for all wind azimuths (*TS-2026-02* escarpment study).
* **Ground Elevation Factor:** $K_e = \exp(-0.0000362 \times 3940.0) = 0.8671$ at finished floor benchmark EL $3940.0\text{ ft}$ NAVD 88 (*ALTA-2025-77*).
* **Velocity Pressures:** $q_h = 28.75\text{ psf}$ at mean roof deck bearing ($28.00\text{ ft}$); $q_p = 29.37\text{ psf}$ at typical parapet top ($31.00\text{ ft}$); $q_p = 30.31\text{ psf}$ at north mechanical screen wall top ($36.00\text{ ft}$).
* **Load Combinations:** Allowable Stress Design (ASD) $0.6W$ for all diaphragm unit shears, wall line loads, wall reactions, chord forces, and deflections (*EOR Criteria Rev 2* Clause 3.3). Panel overturning stability combination $0.6D + 0.6W$ (*EOR Criteria Rev 2* Clause 5.8).

### 2. Precast Wall Panels & Cantilever Piers
* **As-Built Model Extraction:** 63 perimeter precast panels spanning vertically between grade beams and roof deck ($f'_c = 5000\text{ psi}$, $E_c = 4030\text{ ksi}$, $G = 1612\text{ ksi}$).
* **Active Cantilever Piers:** 11 panels contain openings. Panel S14 field-cut door opening S14-O1 ($194.5\text{ ft}$ to $202.5\text{ ft}$) leaves a $2.5\text{ ft}$ west leg ($k = 5.70\text{ kip/in}$) and a $1.5\text{ ft}$ east strip; the $1.5\text{ ft}$ leg ($< 2.0\text{ ft}$) is neglected per Criteria Clause 5.4. Total active piers = **73 piers**.

### 3. DIAPH-MT 1.0 Finite Element Diaphragm Analysis
* **Implementation & VE-1 Verification:** Smeared framing properties (joists $EA_y = 13,920\text{ kip/ft}$ typical, $17,400\text{ kip/ft}$ in Zone Z22; girders $EA_x = 2,900\text{ kip/ft}$) and 2-node bar elements ($E_s = 29,000\text{ ksi}$) with pier springs. Perfectl
[... 3152 bytes clipped]
```

## Sources

- /home/minh/dev/ple/runs/my-ple-harness-20261205-170334/attempt1/jobs/dev/wind-diaphragm-shear__5ncNtme/agent/my-ple-harness.txt
- /home/minh/dev/ple/runs/my-ple-harness-20261205-170334/attempt1/jobs/dev/wind-diaphragm-shear__5ncNtme/agent/trajectory.json
- /home/minh/dev/ple/runs/my-ple-harness-20261205-170334/attempt1/jobs/dev/wind-diaphragm-shear__5ncNtme/verifier/metrics.json
- /home/minh/dev/ple/runs/my-ple-harness-20261205-170334/attempt1/jobs/dev/wind-diaphragm-shear__5ncNtme/verifier/test-stdout.txt
- /home/minh/dev/ple/runs/my-ple-harness-20261205-170334/attempt1/jobs/dev/wind-diaphragm-shear__5ncNtme/deliverables/final_message.md
- /home/minh/dev/ple/runs/my-ple-harness-20261205-170334/attempt1/jobs/dev/wind-diaphragm-shear__5ncNtme/deliverables/capture.json
- /home/minh/dev/ple/runs/my-ple-harness-20261205-170334/attempt1/jobs/dev/wind-diaphragm-shear__5ncNtme/result.json
