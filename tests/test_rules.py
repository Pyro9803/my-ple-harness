"""Competition rules, checked on the code instead of stated in CLAUDE.md."""

import ast
import hashlib
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
HARNESS = [*sorted((ROOT / "pleh").rglob("*.py")), *sorted((ROOT / "pleh").rglob("*.md")), ROOT / "serve.py"]
# ../ple/eval/dev_set.yaml: the public dev tasks, which the harness must not branch on
DEV_TASKS = """data-hall-mep-routing fire-test-validation-memo data-hall-mep-routing-offset eor-review-corrections
foundation-strategy landscape-sheet-revision data-center-site-model engineers-estimate-check
footing-settlement-verification solar-supplemental-review solar-witness-test-package frame-extension-method
fire-solve-convergence les-mesh-resolution mv-conveyance-study data-hall-device-takeoff division-26-specifications
heat-rejection-life-cycle-cost cooling-water-flush-plan wind-diaphragm-shear seismic-diaphragm-shear roof-deck-design
fill-compaction-acceptance shoring-design-verification emergency-spillway-check pre-application-capacity-response
permission-to-operate-memo backfeed-energization-reply lv-cable-sizing""".split()
# the kit's protocol library, copied verbatim from ../ple/sample_submissions/taskbridge.py
TASKBRIDGE_SHA256 = "2f15766091ff1be44d58128d690177c7756c75e06650a46f706533e6b31b12a6"
NETWORK = re.compile(r"^(requests|httpx|aiohttp|socket|websockets?|urllib3|http\.client|urllib\.request)(\.|$)")


def test_taskbridge_is_the_kits_copy():
  got = hashlib.sha256((ROOT / "taskbridge.py").read_bytes()).hexdigest()
  assert got == TASKBRIDGE_SHA256, "taskbridge.py is the kit's file: copy a new one from ../ple, never edit it"


def test_the_harness_names_no_dev_task():
  hits = [f"{p.relative_to(ROOT)}: {t}" for p in HARNESS for t in DEV_TASKS if t in p.read_text()]
  assert not hits, f"task-specific code or prompts: {hits}"


def test_the_harness_reaches_the_network_only_through_the_model_client_and_taskbridge():
  bad = []
  for p in (p for p in HARNESS if p.suffix == ".py"):
    for node in ast.walk(ast.parse(p.read_text())):
      names = [a.name for a in node.names] if isinstance(node, ast.Import) else (
          [node.module or ""] if isinstance(node, ast.ImportFrom) else [])
      bad += [f"{p.relative_to(ROOT)}: {n}" for n in names if NETWORK.match(n)]
  assert not bad, f"the only network access is the model endpoint: {bad}"


def test_the_harness_code_holds_no_path_to_graders_or_its_artifacts():
  path = re.compile(r"(^|/)(artifacts|tests|solution|solutions|reference|graders?)(/|$)")
  bad = [f"{p.relative_to(ROOT)}: {node.value!r}" for p in HARNESS if p.suffix == ".py"
         for node in ast.walk(ast.parse(p.read_text()))
         if isinstance(node, ast.Constant) and isinstance(node.value, str) and path.search(node.value)]
  assert not bad, f"the harness never reads graders, reference files or artifacts/: {bad}"


def test_the_rules_catch_what_they_claim():
  assert NETWORK.match("urllib.request") and NETWORK.match("socket") and not NETWORK.match("urllib.parse")
  assert re.search(r"(^|/)(artifacts|tests)(/|$)", "/workspace/tests/test.sh")
