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


# a HARD limit used past this is broken: a grader's re-analysis differs by a few percent (pleh-20261208-145929: zone
# shear at 0.988 and 0.998 audited met, graded 505 > 474 plf; deflection 3.00 in audited met, graded 4.11 > 4.00 in)
HARD_MARGIN = 0.95
_SET = re.compile(r"\b(?:each|every|all)\b", re.I)
_NUM = r"(?<![\w/.,-])(?<!\bvs )(\d+)"  # a whole count: not part of an id, a decimal or 'a vs b'
_WORDS = r"(?:(?!not\b)[a-z][a-z/-]*\s+){0,2}?"  # up to two words between a count and what it counts, not 'not'
_OF = r"\s*(?:of|/|out\s+of)\s*(?:the\s+)?"  # '12 of 17', '12/17', '12 out of the 17'
_UNIT = r"(?!\s*(?:mm|cm|m|ft|in|ea|usd|kva|kw|v|a|%|plf|psf|psi|ksi|kip|kips|lb|lbs|kn|kpa|mpa)\b)"
# a member count: 'k of N', 'k/N', 'N checked, k hold', 'N checked; all ...', 'N checked ... 0 mismatches' (not an id
# range such as E-231/232, and not 'N checked' alone)
_MEMBERS = re.compile(r"(?<![\w/-])\d+\s*(?:of|/)\s*\d+(?![\w/-])|\b\d+\s+(?:[\w/-]+\s+){0,2}?checked\b(?:[,;]?\s+(?:\d+\s+hold|all)\b"
                      r"|.*?\b(?:0|no|none)\s+(?:[\w-]+\s+)?(?:mismatch|differ|deficien|broken|fail|exception|violation))",
                      re.I)
# members that hold, out of how many: fewer than all is not met, whatever the utilization cell says (pleh-20261208-
# 190743 verify 3: '12 of 17 marks hold' with utilization 0.63, the share that held, read as inside the limit)
_HOLDS = r"(?:hold|exact|agree)\b(?!-)"
_HOLD = re.compile(_NUM + _OF + r"(\d+)\s+" + _WORDS + _HOLDS
                   + r"|" + _NUM + r"\s+(?:[a-z][a-z/-]*\s*){0,3}?[,;]\s*(\d+)\s+(?:[a-z][a-z/-]*\s+)?" + _HOLDS,
                   re.I)  # '25 pairs, 23 (pairs) hold'; not '18 bays, 5 exit doors exact'
_NOT_HOLD = re.compile(_NUM + _OF + r"\d+\s+(?:[a-z][a-z/-]*\s+){0,3}?not\s+" + _HOLDS, re.I)  # '5 of 17 do not hold'
# a member the verifier did not check may be broken (pleh-20261208-190743: '13 of 17 confirmed, 4 could not be
# resolved' passed as met, and that round was restored as best)
_NOT_CHECKED = (r"(?:unresolved|unchecked|unconfirmed|unverified|spot[ -](?:check|match)\w*"
                r"|partial\s+(?:re-?)?(?:count|check|census)\w*"
                r"|not\s+(?:been\s+)?(?:independently\s+)?(?:re-?)?(?:resolved|verified|verifiable|checked|deriv\w*|confirmed"
                r"|demonstrated)|not\s+(?:re-?)?counted\s+by\s+me"  # '2 D1 not counted' is the deliverable's miss
                r"|could\s+not\s+(?:be\s+)?(?:independently\s+)?(?:re-?)?(?:resolved?|verif(?:y|ied)|check(?:ed)?"
                r"|confirm(?:ed)?|deriv\w*))\b")
_UNCHECKED = re.compile(r"\b" + _NOT_CHECKED, re.I)
_NONE_BEFORE = re.compile(r"\b(?:0|no|none)(?:" + _OF + r"\d+)?\s+" + _WORDS + r"$", re.I)  # '0 unresolved', 'none unresolved'
_SOME_OF = re.compile(_NUM + _OF + r"\d+" + _UNIT + r"\s+" + _WORDS + r"$", re.I)  # not '5/8 in gypsum'  # '10 of 17 marks' unchecked
_SOME = re.compile(_NUM + _UNIT + r"\s+" + _WORDS + r"$", re.I)  # '4 marks' unchecked; not '300 mm separation'
_DONE = re.compile(_NUM + _OF + r"(\d+)\s+" + _WORDS
                   + r"(?:confirmed|matched|re-?derived|checked|verified|resolved|counted)\b", re.I)
_LEFT = re.compile(r"^R\d+: .*: (\d+) unchecked members?: check them$")


def weight(issue):
  """How many issues one broken or gap line counts for in a round's rank: each unchecked member is one, since it may
  be broken (pleh-20261208-190743: verify 6 left 10 of 17 counts unchecked, said PASS, ranked best with 3 lines and
  was restored over a later round that had fixed two real defects)."""
  m = _LEFT.match(issue)
  return int(m.group(1)) if m else 1


def _unchecked(text, broken=False):
  """How many members a value or utilization cell leaves unchecked, 0 for none: 'k of N <unchecked>', else the
  largest N - k of 'k of N matched/confirmed/...' (on a line not already broken: '12 of 17 matched; 5 differ' left
  none unchecked), else a count next to the unchecked words, else 1 if there are any ('none unresolved' is none)."""
  said = [m for m in _UNCHECKED.finditer(text) if not _NONE_BEFORE.search(text[:m.start()])]
  # '2 of 3 spot checks pass' counts what was spot-checked, not what was left
  counted = [m for m in said if not re.match(r"spot|partial", m.group(), re.I)]
  for m in counted:
    if c := _SOME_OF.search(text[:m.start()]):
      return int(c.group(1))
  if not broken and (left := max((int(n) - int(k) for k, n in _DONE.findall(text)), default=0)):
    return left
  for m in counted:
    if c := _SOME.search(text[:m.start()]):
      return int(c.group(1))
  return 1 if said else 0


def _use(cell):
  """The utilization a cell shows: True when it says the limit is broken, the number it starts with, None for met
  or no utilization, and '?' for a cell that starts with neither.

  Digits inside prose ('met (25 of 25)', 'met for F1') are not a utilization (pleh-20261208-190743: eight such lines
  read as broken)."""
  cell = cell.lower().strip(" *_`")
  if re.search(r"\bnot met\b", re.sub(r"\b(?:0|no|none)(?:" + _OF + r"\d+)?\s+" + _WORDS + r"not met", "", cell)) or re.match(
      r"(?:broken|exceed|fail|over\b)", cell):
    return True
  if m := re.match(r"(\d+)" + _OF + r"(\d+)\s+((?:[a-z][a-z/-]*\s+){0,3}?)(broken|fail(?:s|ed)?|exceed(?:s|ed)?|missing"
                   r"|deficient|incorrect|wrong|questioned|meets?|met|pass(?:es|ed)?|holds?|ok|exact|agrees?|within"
                   r"|satisf\w*|compl\w*)\b(?!-)", cell):  # '2 of 25 broken'; not '8 of 8 hold-downs' or 'metrics'
    k, n = int(m.group(1)), int(m.group(2))
    bad = m.group(4).startswith(("broken", "fail", "exceed", "missing", "deficient", "incorrect", "wrong", "questioned"))
    if re.search(r"\bnot\b", m.group(3)):  # '25 of 25 do not exceed' is met, '2 of 25 do not hold' is not
      bad = not bad
    return (k > 0 or None) if bad else (k < n or None)
  if re.match(r"\d+" + _OF + r"\d+", cell):  # a member count with no word for how they did
    return "?"
  if not cell or re.match(r"(?:met\b|n/?a\b|none\b|[-—–]+$)", cell):
    return None
  m = re.match(r"(?:(?:d/c|dcr|ratio|util\w*|approx\w*|max)\s*[=:]?\s*)?[~≈<>=≤≥ ]*(\d*\.\d+|\d+)(?![\d/])\s*(%)?", cell)
  return float(m.group(1)) / (100 if m.group(2) else 1) if m else "?"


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
      line = re.sub("[‐‑‒–]", "-", line)  # 're‑derived' with a non-breaking hyphen
      rows[m.group(1)] = [c.strip() for c in line.strip().strip("|").split("|")]
  gaps = [f"R{n}: no line in ## HARD checks" for n in sorted(hard_ids(notes, hard_list) - set(rows), key=int)]
  broken, scripts = [], []
  for n, cells in sorted(rows.items(), key=lambda r: int(r[0])):
    if len(cells) < 7:
      gaps.append(f"R{n}: {len(cells)} of the 7 fields")
      continue
    # a '|' inside the value ('max |ext - q*up|') splits it: the last four fields are counted from the right
    quantity, value, (limit, use, registered, script) = cells[1], " | ".join(cells[2:-4]), cells[-4:]
    u = _use(use)
    short = any(int(m[3]) < int(m[2]) if m[2] else int(m[0]) < int(m[1]) for m in _HOLD.findall(value)) or any(
        int(k) for k in _NOT_HOLD.findall(value))
    if u is True or (isinstance(u, float) and u > 1.0) or short:
      broken.append(f"R{n} {quantity}: {value} against the limit {limit} (utilization {use})")
    elif isinstance(u, float) and u > HARD_MARGIN and not (u == 1.0 and re.match(r"\W*exact", limit, re.I)):  # 1.00: exact
      broken.append(f"R{n} {quantity}: {value} against the limit {limit} (utilization {use}, above the"
                    f" {HARD_MARGIN} margin a re-analysis can erase)")
    elif u == "?":
      gaps.append(f"R{n}: utilization '{use}' starts with neither a number nor met / not met")
    if left := _unchecked(value + " ; " + use, bool(broken) and broken[-1].startswith(f"R{n} ")):
      gaps.append(f"R{n}: {quantity}: {left} unchecked member{'s' * (left > 1)}: check them")
    # a total passed a set requirement member by member (pleh-20261208-145929: '10 struts, 169.5 ft' met, while one
    # opening had no strut)
    if _SET.search(quantity) and not _MEMBERS.search(value):
      gaps.append(f"R{n}: {quantity} applies to each member: check every one and give 'k of N' in the value")
    if re.match(r"(?:no|not)\b", registered, re.I):  # 'none' and 'n/a' are not a missing row
      broken.append(f"R{n} {quantity}: missing from the register")
    if script.startswith("/"):
      scripts.append(script.split()[0].rstrip(",;"))
    elif re.search(r"\d", use):
      gaps.append(f"R{n}: no script of your own for a computed value")
  return gaps, broken, scripts


DEFAULT_TOLERANCE_PCT = 5.0  # shortcut: a guess for a task that states no tolerance for a re-analysis
_NUMBER = re.compile(r"\d+(?:\.\d+)?(?:e[+-]?\d+)?", re.I)


def reported_issues(report):
  """Reads the verifier's ## Reported values lines: (gaps, broken).

  A line is <quantity> | <where> | <reported> | <own value> | <difference %> | <tolerance %>. A number the
  deliverables report that differs from the verifier's own by more than the tolerance is broken, like a HARD limit:
  graders failed hard families on reported values the audit had passed (pleh-20261208-012349: collector force 11.3
  reported against 15.9 kip re-derived). Every line is judged; one that restates the same reported value replaces the earlier one. No such heading is a gap, and
  so is a line whose difference starts with neither a number nor match or differs; a heading with no line (nothing reported) is not.
  """
  rows, gaps, level, under, seen = {}, [], 0, [], False
  for line in (report or "").splitlines():
    if m := re.match(r"\s*(#+)\s*(.*)", line):
      if len(m.group(1)) > level > 0:  # a deeper heading (### Scenario S05) stays inside the section
        under = [h for h in under if h[0] < len(m.group(1))] + [(len(m.group(1)), m.group(2).strip().lower())]
      else:
        level = len(m.group(1)) if re.match(r"Reported values", m.group(2), re.I) else 0
        under, seen = [], seen or level > 0
      continue
    cells = [c.strip(" \t*_`") for c in line.strip().strip("|").split("|")]
    if level and len(cells) >= 5:
      # only the same reported value restated (the follow-up reply) replaces a line: one line per scenario with
      # the same quantity and place must not hide another
      rows[(tuple(under), *(c.lower() for c in cells[:3]))] = cells + [""]  # a tolerance left blank
  broken = []
  for quantity, where, reported, own, diff, tolerance in (c[:6] for c in rows.values()):
    low = diff.lower().lstrip("~≈<>=+-± ")
    d, t = re.match(_NUMBER, low.replace(",", "")), _NUMBER.search(tolerance.replace(",", ""))
    if low.startswith("difference") or not re.search(r"[^\s:-]", quantity + where + reported):
      continue  # the header of a table, or its |---| line
    # only how the cell starts counts, as the prompt asks: a number, match, or differs. Guessing at free wording
    # passed "unable to compare within tolerance" and "differs (own value is 0)"
    if d:
      off = float(d.group()) > (float(t.group()) if t else DEFAULT_TOLERANCE_PCT)
    elif re.match(r"(exact(ly)?\s+)?(match|same|identical|equal)", low):
      off = False
    elif re.match(r"differ|mismatch|(does\s+)?not\s+(match|equal|the same|within)|no\s+match|inf|undefined|outside|exceed", low):
      off = True
    else:
      gaps.append(f"{quantity} in {where}: the difference from your own value must start with a number in %, or"
                  f" with match or differs, not '{diff}'")
      continue
    if off:
      broken.append(f"{quantity} in {where}: reported {reported}, recomputed {own} (difference {diff}, tolerance"
                    f" {tolerance or 'not given'})")
  return gaps + ([] if seen else ["no ## Reported values section"]), broken
