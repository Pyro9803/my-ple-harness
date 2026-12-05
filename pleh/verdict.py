"""Parses the verifier's verdict. Anything unclear counts as FAIL."""

import re

_LINE = re.compile(r"^\W*VERDICT\W*:?\W*(PASS|FAIL)\b", re.I)


def parse(text):
  """Returns 'PASS' or 'FAIL' from the last VERDICT line; FAIL when none."""
  for line in reversed((text or "").strip().splitlines()):
    m = _LINE.match(line.strip())
    if m:
      return m.group(1).upper()
  return "FAIL"
