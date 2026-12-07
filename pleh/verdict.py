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
_HEADING = re.compile(r"^(#+)\s+(.*)")
_REQUIREMENTS = re.compile(r"(?:[\d.]+\s*)?Requirements\b", re.I)


_HARD = re.compile(r"(?<![\w-])(?<!\bnot )hard(?![\w-])", re.I)  # not 'non-hard', 'not hard', 'hard-drawn'
_LIST_ID = re.compile(r"^\W*R(\d+)\b", re.M)


def _says_hard(text):
  return bool(_HARD.search(text)) and not re.search(r"\bsoft\b", text, re.I)


def hard_ids(notes, hard_list=""):
  """Ids of the HARD requirements: the R<n> lines of `hard_list` (the HARD file) when it has any, else the ones the
  notes' Requirements section (any heading level, maybe numbered) flags HARD.

  The section runs to the next heading of the same or a higher level, so its subheadings stay in it. A line without
  an R id continues the last R item above it; a subheading or a label line ('Hard ones:') that says hard flags every
  R item under it, until the next heading of its level or higher (a label: the next heading or label)."""
  if listed := set(_LIST_ID.findall(hard_list or "")):
    return listed
  ids, level, hard_level, label, last = set(), None, None, False, None
  for line in (notes or "").splitlines():
    text = line.strip()
    h = _HEADING.match(text)
    if h and (level is None or len(h.group(1)) <= level):
      level = len(h.group(1)) if _REQUIREMENTS.match(h.group(2)) else None
      hard_level, label, last = None, False, None
    elif not level:
      continue
    elif h:
      if hard_level and len(h.group(1)) <= hard_level:
        hard_level = None
      if _says_hard(h.group(2)):
        hard_level = hard_level or len(h.group(1))
      label, last = False, None
    elif m := _RID.search(text):
      last = m.group(1)
      if hard_level or label:  # under a hard label every id on the line counts ('R1, R2, R3: chord forces')
        ids.update(_RID.findall(text))
      elif _says_hard(text):
        ids.add(last)
    elif text.rstrip("*_ ").endswith(":") or (len(text) > 4 and text.startswith("**") and text.endswith("**")):
      label, last = _says_hard(text), None
      if re.search(r"\bsoft\b|\bnon-hard\b", text, re.I):  # 'Soft ones:' also ends a hard subheading's list
        hard_level = None
    elif last and _says_hard(text):
      ids.add(last)
  return ids


def _over(use):
  """Whether a utilization cell shows a broken limit: a number above 1 (100%), or 'not met'."""
  use = use.lower()
  if "not met" in use:
    return True
  m = re.search(r"\d+(?:\.\d+)?", use)
  return bool(m) and float(m.group()) / (100 if "%" in use else 1) > 1.0


def hard_issues(report, notes, hard_list=""):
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
  gaps = [f"R{n}: no line in ## HARD checks" for n in sorted(hard_ids(notes, hard_list) - set(rows), key=int)]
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
