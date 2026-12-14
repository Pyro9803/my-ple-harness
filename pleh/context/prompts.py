"""Role prompts and follow-up messages, read from roles/*.md and followups/*.md. Generic across engineering tasks:
nothing names a task.

A prompt file names the state files as {HOME}, {NOTES}, {HARD_FILE} ... (paths.py) and the near-limit
threshold as {NEAR_LIMIT} (verdict.py), filled in here. Lowercase fields
such as {workdir}, {mcp} and {report} are filled in where the message is sent, with str.format."""

import re
from pathlib import Path

from ..phases.verdict import NEAR_LIMIT
from .paths import BIN, DELIVERABLES, HANDOVER_FILE, HARD_FILE, HOME, NORMATIVE, NOTES

_HERE = Path(__file__).parent
_PATHS = {"HOME": HOME, "NOTES": NOTES, "DELIVERABLES": DELIVERABLES, "HANDOVER_FILE": HANDOVER_FILE,
          "HARD_FILE": HARD_FILE, "BIN": BIN, "NORMATIVE": NORMATIVE, "NEAR_LIMIT": str(NEAR_LIMIT)}


def _read(name):
  """A prompt file without its final newline, with the state-file paths filled in (KeyError on an unknown one)."""
  text = (_HERE / name).read_text(encoding="utf-8").removesuffix("\n")
  return re.sub(r"\{([A-Z_]+)\}", lambda m: _PATHS[m.group(1)], text)


COMMON = _read("roles/common.md")
ORIENT = COMMON + "\n\n" + _read("roles/orient.md")
BUILD = COMMON + "\n\n" + _read("roles/build.md")
VERIFY = COMMON + "\n\n" + _read("roles/verify.md")
REGISTER = COMMON + "\n\n" + _read("roles/register.md")
FORMULAS = COMMON + "\n\n" + _read("roles/formulas.md")
REPORT = COMMON + "\n\n" + _read("roles/report.md")

HARD_LIST = _read("followups/hard_list.md")
AUDIT_GAPS = _read("followups/audit_gaps.md")
FIX = _read("followups/fix.md")
OPTIMIZE = _read("followups/optimize.md")
RESCUE = _read("followups/rescue.md")
WRITE_NOW = _read("followups/write_now.md")
CODE_SO_FAR = _read("followups/code_so_far.md")
RECONCILE = _read("followups/reconcile.md")
FORMULAS_ASK = _read("followups/formulas_ask.md")
CONTINUE = _read("followups/continue.md")
