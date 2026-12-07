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


_ROW = re.compile(r"^\W*R(\d+)\s*\|")
_RID = re.compile(r"\bR(\d+)\b")
_HEADING = re.compile(r"^(#+)\s*(.*)")
_REQUIREMENTS = re.compile(r"(?:[\d.]+\s*)?Requirements\b", re.I)


def hard_ids(notes):
  """Ids of the requirements the notes' Requirements section (any heading level, maybe numbered) flags HARD.

  The section runs to the next heading of the same or a higher level, so its subheadings stay in it."""
  ids, level = set(), None
  for line in (notes or "").splitlines():
    h = _HEADING.match(line.strip())
    if h and (level is None or len(h.group(1)) <= level):
      level = len(h.group(1)) if _REQUIREMENTS.match(h.group(2)) else None
    elif level and re.search(r"\bHARD\b", line) and (m := _RID.search(line)):
      ids.add(m.group(1))
  return ids


def _over(use):
  """Whether a utilization cell shows a broken limit: a number above 1 (100%), or 'not met'."""
  use = use.lower()
  if "not met" in use:
    return True
  m = re.search(r"\d+(?:\.\d+)?", use)
  return bool(m) and float(m.group()) / (100 if "%" in use else 1) > 1.0


def hard_issues(report, notes):
  """Reads the verifier's ## HARD checks lines.

  Returns (gaps, broken, scripts): holes in the audit, HARD limits broken or missing from the register, and the
  verifier's own script paths (the caller checks them on disk).
  """
  rows, inside = {}, False
  for line in (report or "").splitlines():
    if line.lstrip().startswith("#"):  # only lines under a ## HARD checks heading: other tables also start with R<n>
      inside = bool(re.match(r"^\s*#+\s*HARD checks", line, re.I))
    m = inside and _ROW.match(line.strip())
    if m:  # a later line for the same id (a completed audit) replaces the earlier one
      rows[m.group(1)] = [c.strip() for c in line.strip().strip("|").split("|")]
  gaps = [f"R{n}: no line in ## HARD checks" for n in sorted(hard_ids(notes) - set(rows), key=int)]
  broken, scripts = [], []
  for n, cells in sorted(rows.items(), key=lambda r: int(r[0])):
    if len(cells) < 7:
      gaps.append(f"R{n}: {len(cells)} of the 7 fields")
      continue
    _, quantity, value, limit, use, registered, script = cells[:7]
    if _over(use):
      broken.append(f"R{n} {quantity}: {value} against the limit {limit} (utilization {use})")
    if re.match(r"(?:no|not)\b", registered, re.I):  # 'none' and 'n/a' are not a missing row
      broken.append(f"R{n} {quantity}: missing from the register")
    if script.startswith("/"):
      scripts.append(script.split()[0].rstrip(",;"))
    elif re.search(r"\d", use):
      gaps.append(f"R{n}: no script of your own for a computed value")
  return gaps, broken, scripts
