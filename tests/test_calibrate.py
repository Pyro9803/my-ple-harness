import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))

import calibrate  # noqa: E402

LOG = """harness: phase verify 1: spent $0.1
harness: hard checks: 2 broken or unregistered, 1 audit gaps
harness: round 1: verifier FAIL; spent $0.2
harness: === round 1 verifier report (1/1) ===
## Issues
(The harness found these; any PASS above counts as FAIL.)
HARD: R14 base shear: 2.33 against the limit 1.40 (utilization 1.66)
Audit incomplete: R20: no script of your own for a computed value
harness: phase fix 1: spent $0.2
HARD: a line in a builder's step is not the audit's
harness: phase verify 2: spent $0.3
harness: hard checks: 0 broken or unregistered, 0 audit gaps
harness: round 2: verifier PASS; spent $0.4
harness: snapshot: OK
harness: phase optimize 2: spent $0.4
harness: phase verify 3: spent $0.5
harness: round 3: verifier FAIL; spent $0.6
harness: phase final check: spent $0.7
harness: hard checks: 3 broken or unregistered, 0 audit gaps
harness: final check: verifier FAIL
"""


def test_the_audit_of_the_version_handed_in_is_the_restored_snapshot():
  every, handed_in = calibrate.audits(LOG + "harness: restored best snapshot: OK\n")
  assert [(a["label"], a["verdict"], a["broken"], a["gaps"]) for a in every] == [
      ("round 1", "FAIL", 2, 1), ("round 2", "PASS", 0, 0), ("round 3", "FAIL", None, None),  # round 3: cut short
      ("final check", "FAIL", 3, 0)]
  assert len(every[0]["found"]) == 2 and every[0]["found"][0].startswith("HARD: R14")
  assert handed_in is every[1]
  # nothing restored: the last audit is of the version handed in
  assert calibrate.audits(LOG)[1]["label"] == "final check"


def test_a_pass_the_grader_found_infeasible_is_a_false_pass():
  audit = {"verdict": "PASS"}
  assert calibrate.outcome(audit, {"feasible": False}) == "false PASS"
  assert calibrate.outcome(audit, {"feasible": True}) == "agree: PASS"
  assert calibrate.outcome({"verdict": "FAIL"}, {"feasible": True}) == "false FAIL"
  assert calibrate.outcome(audit, {"feasible": None}) == "no hard gate reported"
