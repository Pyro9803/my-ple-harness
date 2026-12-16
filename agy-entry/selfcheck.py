"""Mechanical check of the files a run wrote, with no knowledge of any task. Runs in the task container.

Usage: python3 selfcheck.py <task folder> <instruction file> <start marker file>
Every file newer than the marker, outside system folders, counts as written by the run; archives are opened too.
The run's limit ledger (LEDGER, next to the marker) must give a verdict for every limit its register states.
Prints one line per finding. PROBLEM: the file is broken, missing, stale or unlike the template the task supplied.
NOTE: needs a judgement.
"""

import csv
import ast
import hashlib
import html
import io
import json
import os
import re
import subprocess
import sys
import zipfile

KINDS = (".xlsx", ".json", ".dxf", ".md", ".csv")
SYSTEM = {f"/{d}" for d in ("proc", "sys", "dev", "usr", "lib", "lib64", "bin", "sbin", "etc", "var", "opt", "tmp", "run",
                            "boot", "root", "srv", "snap")}  # when the task folder is / itself


def norm(name):
  """A file name without its folder, extension, template marker and punctuation: the key templates match on."""
  stem = os.path.splitext(os.path.basename(name))[0].lower()
  return re.sub(r"[^a-z0-9]", "", re.sub(r"template|tmpl", "", stem))


def templates(root):
  found = []
  for d, dirs, files in os.walk(root):
    dirs[:] = [x for x in dirs if not x.startswith(".") and x not in ("node_modules", "__pycache__")
               and os.path.join(d, x) not in SYSTEM]
    for f in files:
      path = os.path.join(d, f)
      if "template" in path.lower() and f.lower().endswith(KINDS) and norm(f):
        found.append(path)
  return found


def written(root, marker):
  """Files newer than the marker, in the task folder and in other folders that are not the system's."""
  since, found = os.stat(marker).st_mtime, []
  for top in {os.path.abspath(root), "/"}:
    for d, dirs, files in os.walk(top):
      dirs[:] = [x for x in dirs if not x.startswith(".") and x not in ("node_modules", "__pycache__")
                 and (os.path.join(d, x) not in SYSTEM or os.path.join(d, x) == os.path.abspath(root))]
      for f in files:
        path = os.path.join(d, f)
        try:
          if not f.startswith(".") and os.stat(path).st_mtime > since and os.path.getsize(path) < 50_000_000:
            found.append(path)
        except OSError:
          pass
  return sorted(set(found))


def deliverables(paths):
  """{(extension, key): (label, bytes)} of the files and of the members of archives, plus finding lines."""
  out, notes = {}, []
  for path in sorted(paths, key=lambda p: p.lower().endswith(".zip")):  # an archive's member wins over the loose file
    if path.lower().endswith(".zip"):
      try:
        z = zipfile.ZipFile(path)
        bad = z.testzip()
      except (zipfile.BadZipFile, OSError) as exc:
        notes.append(f"PROBLEM {path}: not a readable archive ({exc})")
        continue
      if bad:
        notes.append(f"PROBLEM {path}: member {bad} is damaged")
        continue
      with z:
        names = [n for n in z.namelist() if not n.endswith("/")]
        tops = {n.split("/")[0] for n in names}
        if len(tops) == 1 and all("/" in n for n in names):
          notes.append(f"NOTE {path}: every member sits in one folder {tops.pop()}/; check whether the task wants "
                       "the files at the archive root")
        for n in names:
          data, key = z.read(n), (os.path.splitext(n)[1].lower(), norm(n))
          loose = out.get(key)
          if loose and ":" not in loose[0] and os.path.basename(loose[0]) == os.path.basename(n) \
              and hashlib.sha256(loose[1]).digest() != hashlib.sha256(data).digest():
            notes.append(f"PROBLEM {path}: member {n} differs from {loose[0]}; one of the two is stale")
          out[key] = (f"{path}:{n}", data)
    else:
      with open(path, "rb") as f:
        out[(os.path.splitext(path)[1].lower(), norm(path))] = (path, f.read())
  return out, notes


def header_rows(data):
  import openpyxl
  wb = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=False)
  rows = {}
  for ws in wb.worksheets:
    first = []
    for row in ws.iter_rows(values_only=True):
      cells = ["" if v is None else str(v).strip() for v in row]
      if any(cells):
        while cells and not cells[-1]:
          cells.pop()
        first = cells
        break
    rows[ws.title] = first
  return rows


PLACEHOLDER = re.compile(r"^<.*>$|\{.*\}|\.\.\.|^\*$")  # '<case id>', '{wall}', '...': any key goes there


def key_paths(value, prefix=""):
  if isinstance(value, dict):
    keys = set()
    for k, v in value.items():
      if PLACEHOLDER.search(str(k)):
        continue
      keys.add(f"{prefix}{k}")
      keys |= key_paths(v, f"{prefix}{k}.")
    return keys
  if isinstance(value, list) and value and isinstance(value[0], dict):
    return key_paths(value[0], f"{prefix}[].")
  return set()


def layers(data):
  import ezdxf
  return {la.dxf.name for la in ezdxf.read(io.StringIO(data.decode("utf-8", "replace"))).layers}


def headings(data):
  return [re.sub(r"\s+", " ", m.group(1)).strip().lower()
          for m in re.finditer(r"^#{1,6}\s+(.+?)\s*#*\s*$", data.decode("utf-8", "replace"), re.M)]


def has_heading(want, have):
  """A template heading is there when a heading has its section number, or holds its words in order."""
  num = re.match(r"(\d+(?:\.\d+)*)[.)]?\s", want)
  flat = re.sub(r"[^a-z0-9]", "", want)
  return any((num and re.match(rf"{re.escape(num.group(1))}(?![\d.]\d)[.)]?\s", h)) or flat in re.sub(r"[^a-z0-9]", "", h)
             for h in have)


def compare(ext, tpl, got):
  """Mismatch descriptions of a deliverable against its template, by file kind."""
  if ext == ".xlsx":
    want, have = header_rows(tpl), header_rows(got)
    issues = [f"sheet {s!r} is missing" for s in want if s not in have]
    issues += [f"sheet {s!r} header row is {have[s]} instead of {h}" for s, h in want.items()
               if s in have and h and have[s][:len(h)] != h]
    return issues
  if ext == ".json":
    return [f"key {k} is missing" for k in sorted(key_paths(json.loads(tpl)) - key_paths(json.loads(got)))]
  if ext == ".dxf":
    return [f"layer {la!r} is missing" for la in sorted(layers(tpl) - layers(got))]
  if ext == ".md":
    have = headings(got)
    return [f"heading {h!r} is missing" for h in headings(tpl) if not has_heading(h, have)]
  if ext == ".csv":
    want = next(csv.reader(io.StringIO(tpl.decode("utf-8", "replace"))), [])
    have = next(csv.reader(io.StringIO(got.decode("utf-8", "replace"))), [])
    return [] if [c.strip() for c in have] == [c.strip() for c in want] else [f"header is {have} instead of {want}"]
  return []


def tables(ext, data):
  """The rows of a deliverable's tables as lists of text, one list per sheet."""
  if ext == ".csv":
    return [list(csv.reader(io.StringIO(data.decode("utf-8-sig", "replace"))))]
  if ext == ".xlsx":
    import openpyxl
    wb = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
    return [[["" if v is None else str(v).strip() for v in row] for row in ws.iter_rows(values_only=True)]
            for ws in wb.worksheets]
  return []


QUANTITY = re.compile(r"\d[\d.,]*\s*[A-Za-z°%$]+(?:[/·][A-Za-z0-9²³]+)*")  # '7.0 mg/l': its slash is no formula
FORMULA = re.compile(r"[^\W\d][\w'’]*\s*[*/^×·²³]\s*[\w(]|[\d)]\s*[*×·/^]\s*\(?\s*[^\W\d]|(?:sqrt|max|min)\s*\(|√", re.I)


def unapplied(value):
  """Whether a register value is a formula, or a blank left for one, without the number the design applied."""
  value = re.sub(r"\bn/a\b", "none", value, flags=re.I)  # no division
  stated, *number = re.split(r"\bapplied\b", value, flags=re.I)
  if number:
    return not re.search(r"\d", number[-1])
  if ";" in value:  # 'y = max(a*b, c); z <= 9': the number of one part says nothing about the other
    return any(unapplied(part) for part in value.split(";"))
  text = QUANTITY.sub("1", value)
  if not re.search(r"[=≤≥<>]|\b(?:max|min|sqrt)\s*\(", text) or not FORMULA.search(text):
    return False
  # 'y = a/(b/c) = 0.77' and 'y = 1 + x/50: 7.7 for B' give a number that no operator or variable follows
  return not re.search(r"[=≤≥<>≈:]\s*[-+$]?\d[\d.,]*(?=\s*(?:$|[;,)(]|\d|[a-z]{2}))", text)


def register_rows(rows):
  """The (document, clause, value) cells of a requirement register, or [] for any other table."""
  for i, row in enumerate(rows[:10]):
    head = [c.lower() for c in row]
    find = lambda *words: next((j for j, c in enumerate(head) if any(w in c for w in words)), None)  # noqa: E731
    document, clause, value = find("document", "source"), find("clause", "section"), find("value", "limit")
    if None not in (document, clause, value) and len({document, clause, value}) == 3:
      return [(r[document], r[clause], r[value]) for r in rows[i + 1:] if len(r) > max(document, clause, value) and r[value]]
  return []


SOURCES = (".md", ".txt", ".xml", ".pdf", ".docx")
OLD = re.compile(r"supersed|archive|obsolete|withdrawn|template", re.I)
BINDS = re.compile(r"\b(?:shall|must|required?|prohibited|permitted|allowed|at least|minimum|maximum|govern\w*|not\s+(?:to\s+)?(?:be\s+)?"
                   r"(?:exceed|greater|less|more|used)|no (?:more|less|fewer) than|is (?:taken|based|designed|to be)|are to)\b|=|[≤≥]", re.I)
NUMBERED = re.compile(r"^\s*(?:#+\s*|\*\*)?(?i:clause |section |article |§\s*)?((?:[A-Z]-\d{1,3}|\d{1,3})(?:[.-]\d{1,3})*)[.)]?(?:\*\*)?\s+(?=[^\w\s]*[A-Z])")
PARAGRAPH = re.compile(r"(?:^|(?<=[.:;—-]\s)|(?<=\)\s))\((\d{1,2}|[a-z]{1,4}|[A-Z])\)\s*(?=\S)", re.M)
ROMAN = "i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi xvii xviii xix xx".split()


def source_text(path):
  ext = os.path.splitext(path)[1].lower()
  if ext == ".pdf":
    return subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, timeout=60, check=True).stdout.decode("utf-8", "replace")
  if ext == ".docx":
    with zipfile.ZipFile(path) as z:
      return html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</w:p>", "\n", z.read("word/document.xml").decode("utf-8", "replace"))))
  with open(path, encoding="utf-8", errors="replace") as f:
    text = f.read()
  return html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</(?:P|HEAD|p|head)>", "\n", text))) if ext == ".xml" else text


def follows(new, last):
  """Whether a clause number can come next after another: its first child, or a later sibling of it or of a parent."""
  if not last:
    return new[-1] in ("0", "1")
  if len(new) > len(last):
    return new[:len(last)] == last and len(new) == len(last) + 1 and new[-1] in ("0", "1")
  if new[:-1] != last[:len(new) - 1]:
    return False
  a, b = last[len(new) - 1], new[-1]
  return 0 < int(b) - int(a) <= 3 if a.isdigit() and b.isdigit() else a.isalpha() and b.isalpha() and ord(b[0]) - ord(a[0]) == 1


def numbered_clauses(text):
  """{'9.8.7': its own text}. A line that starts with a number out of sequence is table or body text."""
  out, last, key = {}, (), None
  for line in text.splitlines():
    m = NUMBERED.match(line)
    parts = tuple(re.split(r"[.-]", m.group(1))) if m else ()
    if parts and (follows(parts, last) or (last and parts in (("1",), ("1", "1")))):  # the body starts again after the contents
      last, key = parts, m.group(1).upper()
      line = line[m.end():]
      if key in out and len(out[key]) > 400:
        key = None
        continue
      out[key] = ""
    if key:
      out[key] += line.strip() + " "
  return out


def paragraph_clauses(text):
  """{'1900.10(a)(2)': its own text} of a code that marks its paragraphs (a) (1) (i) (A)."""
  out = {}
  sections = list(re.finditer(r"^[#*\s]*(?:§|\d+ CFR)\s*(\d+\.\d+)\b(?:\W+[A-Z].*|\W*)$", text, re.M))
  spans = [(m.group(1), m.end(), n.start() if n else len(text)) for m, n in zip(sections, sections[1:] + [None])]
  for section, start, end in spans or [("", 0, len(text))]:
    body, path, marks = text[start:end], [], []
    for m in PARAGRAPH.finditer(body):
      token = m.group(1)
      for depth in range(len(path), -1, -1):  # a first child, else the next sibling of the nearest level
        order = (ALPHABET, [str(i) for i in range(1, 60)], ROMAN, [a.upper() for a in ALPHABET])[min(depth, 3)]
        at = order.index(path[depth]) if depth < len(path) else None
        if depth < 4 and token in (order[:1] if at is None else order[at + 1:at + 3]):  # a print may have lost one mark
          path = path[:depth] + [token]
          marks.append((section + "".join(f"({x})" for x in path), m.start(), m.end()))
          break
    for (key, _, a), nxt in zip(marks, marks[1:] + [("", len(body), 0)]):
      out.setdefault(key, " ".join(body[a:nxt[1]].split()))
  return out


ALPHABET = [chr(c) for c in range(ord("a"), ord("z") + 1)]


def words_of(name):
  return set(re.findall(r"[a-z]+|\d+", re.sub(r"(?<=[a-z])(?=[A-Z])", " ", name).lower())) - {"md", "pdf", "txt", "xml", "docx", "the", "of"}


def source_of(document, files):
  """The source file a register's document name means, or None when no file or more than one fits best."""
  want = words_of(document)
  scored = sorted(((len(want & words_of(os.path.basename(f))) / len(want), f) for f in files), reverse=True) if want else []
  best = [f for score, f in scored if score == scored[0][0] and score >= 0.6
          and any(w.isdigit() for w in want & words_of(os.path.basename(f)))]
  return best[0] if len(best) == 1 else None


def cited(clause):
  """The clause ids one register cell names: '9.1 - 9.3', 'Clause 9.8.7 / Table 9-9', '1900.10(a)(2)'."""
  clause = re.sub(r"\b(?:cl|sec|para?|no)\.\s*(?=\d)", " ", clause, flags=re.I)
  ids = {m.group(0).upper() for m in re.finditer(r"(?<![\w.-])(?:[A-Za-z]-)?\d+(?:[.-]\d+)*(?![\w])", re.sub(r"\btable\s+\S+", "", clause, flags=re.I))}
  for a, b in re.findall(r"(\d+(?:[.-]\d+)+)\s*(?:-|–|to|through)\s*(\d+(?:[.-]\d+)+)", clause):
    head, x = re.match(r"(.*[.-])(\d+)$", a).groups()
    tail, y = re.match(r"(.*[.-])(\d+)$", b).groups()
    ids |= {f"{head}{i}" for i in range(int(x), int(y) + 1)} if head == tail else set()
  return ids, {"".join(m.group(0).split()) for m in re.finditer(r"(?:\(\w{1,4}\)\s*)+", clause)}


def numbers(text):
  text = re.sub(r"(?:§+|\bCFR|\b(?:clauses?|sections?|tables?|parts?|items?|notes?|and|or|to))\s*\d+(?:[.-]\d+)+(?:\(\w+\))*", " ", text, flags=re.I)
  return {float(n.replace(",", "")) for n in re.findall(r"(?<![\w.])(?<!\w-)\d[\d,]*(?:\.\d+)?(?![\d-]|\.\d)", text) if n.strip(",")}


def unrecorded(root, register, own):
  """Finding lines: binding clauses, of the documents a register itself cites, that it has no row for."""
  files = []
  for d, dirs, names in os.walk(root):
    dirs[:] = [x for x in dirs if not OLD.search(x) and not x.startswith(".") and os.path.join(d, x) not in SYSTEM]
    files += [os.path.join(d, n) for n in names if n.lower().endswith(SOURCES) and not OLD.search(n) and os.path.join(d, n) not in own]
  rows = {}
  for document, clause, value in register:
    if path := source_of(document, files):
      rows.setdefault(path, []).append((clause, value))
  lines = []
  for path, mine in sorted(rows.items(), key=lambda kv: -len(kv[1])):
    if len(mine) < 2:
      continue
    try:
      text = source_text(path)
    except Exception:  # no reader for this file here
      continue
    by_number, by_paragraph = numbered_clauses(text), paragraph_clauses(text)
    legal = len(by_paragraph) > len(by_number)
    clauses = by_paragraph if legal else by_number
    done = {}
    for clause, value in mine:
      ids, paragraphs = cited(clause)
      for key in clauses:
        section, _, tail = key.partition("(")
        if (f"({tail}" in paragraphs and (section in ids or not any("." in i for i in ids))) if legal else key in ids:
          done.setdefault(key, []).append(f"{clause} {value}")
    if not done:
      continue
    parent = lambda k: re.sub(r"(?:[.-]\w+|\(\w+\))$", "", k)  # noqa: E731
    open_ = [k for k, t in clauses.items() if k not in done and len(t) > 15 and BINDS.search(t)]
    groups = []
    if len(open_) > 40:  # a long code: in full next to the clauses the work relies on, the rest by group
      near = {parent(k) for k in done} | set(done)
      far = [k for k in open_ if parent(k) not in near and k not in near]
      open_ = [k for k in open_ if k not in far]
      for k in far:
        top = parent(k) if parent(k) in clauses else k
        if top not in groups:
          groups.append(top)
    if open_ or groups:
      lines.append(f"NOTE {os.path.basename(path)}: the register cites {len(done)} of its clauses and has no row for these, which read as"
                   " binding: " + " | ".join(f"{k} {clauses[k][:50].strip()}" for k in open_[:80])
                   + (f" | and under {some(groups, 30)}" if groups else ""))
    given = numbers(" ".join(v for _, v in mine))
    short = {k: sorted(n for n in numbers(clauses[k]) if n not in given and n != int(n)) for k in done}
    if short := {k: v for k, v in short.items() if v}:
      lines.append(f"NOTE {os.path.basename(path)}: cited clauses that print numbers no row of this document gives: "
                   + " | ".join(f"{k}: {', '.join(f'{n:g}' for n in v[:6])}" for k, v in list(short.items())[:40]))
  return lines


def bundled(value):
  """Whether a value cell holds several requirements: '<= 7 colours, <= 9 sizes'."""
  value = re.split(r"\bapplied\b", value, flags=re.I)[-1]  # 'y = a / b; applied 7.7 mm' is one
  return len([p for p in re.split(r"[;,](?!\d{3}\b)|\band\b", value) if re.search(r"(?:^|[\s<>=≤≥:$±(+-])\d", p)]) > 1


def register_issues(have, root):
  lines = []
  for (ext, _), (label, data) in have.items():
    try:
      full = [r for t in tables(ext, data) for r in register_rows(t)]
    except Exception:  # compare() reports an unreadable file
      continue
    rows = [r[1:] for r in full]
    try:
      lines += unrecorded(root, full, {name for name, _ in have.values()})
    except Exception as exc:  # the other findings must still reach the model
      lines.append(f"NOTE the source documents could not be compared with {label} ({type(exc).__name__})")
    if several := [f"{clause}: {value}"[:80] for clause, value in rows if bundled(value)]:
      lines.append(f"NOTE {label}: {len(several)} of {len(rows)} register rows seem to hold more than one value; give each"
                   " requirement its own row: " + " | ".join(several[:40]))
    if open_rows := [f"{clause}: {value}"[:110] for clause, value in rows if unapplied(value)]:
      lines.append(f"PROBLEM {label}: {len(open_rows)} of {len(rows)} register rows hold a formula or a blank without"
                   " the number applied: " + " | ".join(open_rows[:40]))
    if words := [f"{clause}: {value}"[:80] for clause, value in rows if not re.search(r"\d", value)]:
      lines.append(f"NOTE {label}: {len(words)} of {len(rows)} register rows give words and no number; right where"
                   " the clause prints none, wrong where it states or leads to one: " + " | ".join(words[:40]))
    if len(rows) >= 10 and len(words) < len(rows) / 4:
      lines.append(f"NOTE {label}: {len(rows) - len(words)} of {len(rows)} register rows hold a number. Binding clauses that"
                   " print none (methods, assignments, verification, precedence, format and contents) need rows too")
  return lines


LEDGER = "limits.csv"
MET = re.compile(r"^\s*(?:pass\w*|ok|met|compliant|complies|n/?a|not applicable)\b", re.I)


def key(clause):
  return re.sub(r"\s+", "", clause).lower()


def ledger_issues(path, have):
  """What the run's limit ledger leaves open: no ledger, register limits without a line, lines not met."""
  registered = {}
  for ext, data in [(ext, data) for (ext, _), (_, data) in have.items()]:
    try:
      for _, clause, value in (r for t in tables(ext, data) for r in register_rows(t)):
        if re.search(r"\d", value) and clause.strip():
          registered.setdefault(key(clause), clause.strip())
    except Exception:  # compare() reports an unreadable file
      continue
  if not os.path.exists(path):
    return [f"PROBLEM no limit ledger at {path}: write it with a script that reads the deliverables as written and gives"
            " one line per mandatory limit (clause, requirement, limit, elements checked, worst delivered value, margin,"
            " verdict PASS, FAIL or N/A)"]
  with open(path, encoding="utf-8", errors="replace", newline="") as f:
    rows = [r for r in csv.reader(f) if any(c.strip() for c in r)]
  head = [c.lower() for c in rows[0]] if rows else []
  find = lambda *words: next((j for j, c in enumerate(head) if any(w in c for w in words)), None)  # noqa: E731
  clause, verdict = find("clause", "section"), find("verdict", "status", "result")
  if clause is None or verdict is None:
    return [f"PROBLEM {path}: the header needs a clause column and a verdict column"]
  lines, seen, open_lines = [], set(), []
  for r in rows[1:]:
    c, v = (r[clause] if clause < len(r) else ""), (r[verdict] if verdict < len(r) else "")
    seen.add(key(c))
    if not MET.match(v):
      open_lines.append(f"{c.strip()}: {v.strip() or 'no verdict'}"[:100])
  if open_lines:
    lines.append(f"PROBLEM {path}: {len(open_lines)} of {len(rows) - 1} limits are not met or not checked; change the"
                 " design until each passes, then rerun the ledger script: " + " | ".join(open_lines[:40]))
  if unchecked := [v for k, v in registered.items() if k not in seen]:
    lines.append(f"PROBLEM {path}: {len(unchecked)} of {len(registered)} register limits have no ledger line; a limit you"
                 " registered binds the design, so compute the delivered value for each: " + " | ".join(u[:60] for u in unchecked[:40]))
  return lines


UNDONE = re.compile(r"\b(?:TBD|TODO|FIXME|XXX+|lorem ipsum|to be (?:determined|completed|confirmed later)|fill (?:me )?in)\b|<(?:your|insert)[^>]*>", re.I)
ERRORS = ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!")
VERDICT = re.compile(r"(?:^|_)(?:pass|passes|passed|ok|compliant|complies|satisfied|feasible|converged|status|result|check)(?:$|_)", re.I)


def leaves(value, path=""):
  if isinstance(value, dict):
    for k, v in value.items():
      yield from leaves(v, f"{path}.{k}" if path else str(k))
  elif isinstance(value, list):
    if not value:
      yield path, value
    for i, v in enumerate(value):
      yield from leaves(v, f"{path}[{i}]")
  else:
    yield path, value


def surface_points(v, f, step, inset):
  """Points spread over each triangle's inside at about step apart, each moved inset into the solid."""
  import numpy as np
  t = v[f]
  n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
  size = np.linalg.norm(n, axis=1)
  t, n = t[size > 1e-12], n[size > 1e-12] / size[size > 1e-12, None]
  edge = np.max(np.linalg.norm(t - np.roll(t, 1, axis=1), axis=2), axis=1)
  out = []
  for level in np.unique(np.clip(np.ceil(edge / step), 1, 40).astype(int)):
    pick = np.ceil(np.clip(edge / step, 1, 40)).astype(int) == level
    ij = np.array([(i, j) for i in range(level) for j in range(level - i)], float)
    u, w = (ij[:, 0] + 1 / 3) / level, (ij[:, 1] + 1 / 3) / level  # the centres of the small upright triangles
    tri = t[pick]
    pts = tri[:, None, 0] + u[None, :, None] * (tri[:, None, 1] - tri[:, None, 0]) + w[None, :, None] * (tri[:, None, 2] - tri[:, None, 0])
    out.append((pts - inset * n[pick][:, None, :]).reshape(-1, 3))
  return np.concatenate(out) if out else np.zeros((0, 3))


def inside(points, v, f):
  """Which points lie inside the closed mesh (v, f): a ray from each crosses its surface an odd number of times."""
  import numpy as np
  if not len(points):
    return np.zeros(0, bool)
  d = np.array([0.5773, 0.5774, 0.5776])
  a, e1, e2 = v[f[:, 0]], v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]
  h = np.cross(d, e2)
  det = np.einsum("ij,ij->i", e1, h)
  ok = np.abs(det) > 1e-14
  a, e1, e2, h, inv = a[ok], e1[ok], e2[ok], h[ok], 1 / det[ok]
  hits, chunk = np.zeros(len(points), int), max(1, 400_000 // max(1, len(a)))
  for k in range(0, len(points), chunk):
    s = points[k:k + chunk, None, :] - a[None]
    u = np.einsum("pij,ij->pi", s, h) * inv
    q = np.cross(s, e1[None])
    w = (q @ d) * inv
    r = np.einsum("pij,ij->pi", q, e2) * inv
    hits[k:k + len(s)] = ((u >= 0) & (w >= 0) & (u + w <= 1) & (r > 0)).sum(axis=1)
  return hits % 2 == 1


def clashes(data, step=0.03, inset=0.002):
  """(name, name, points, centre) of every two physical elements of an IFC model whose solids overlap: points spread over
  one's surface, moved inset (m) inward, that lie inside the other. Every pair is tested, with no filter by type, system or
  who placed them; elements that only touch do not count."""
  import ifcopenshell
  import ifcopenshell.geom
  import numpy as np
  model = ifcopenshell.file.from_string(data.decode("utf-8", "replace"))
  settings = ifcopenshell.geom.settings()
  settings.set("use-world-coords", True)
  real = [p for p in model.by_type("IfcProduct") if p.Representation and not p.is_a("IfcSpatialElement")
          and not p.is_a("IfcFeatureElement") and not p.is_a("IfcVirtualElement") and not p.is_a("IfcAnnotation")
          and not p.is_a("IfcGrid") and not p.is_a("IfcPort")]
  if not real:
    return []
  solids = {}
  it = ifcopenshell.geom.iterator(settings, model, os.cpu_count() or 1, include=real)
  if it.initialize():
    while True:
      shape = it.get()
      v = np.array(shape.geometry.verts, float).reshape(-1, 3)
      f = np.array(shape.geometry.faces, int).reshape(-1, 3)
      if len(f):
        t = v[f]
        if np.einsum("ij,ij->i", t[:, 0], np.cross(t[:, 1], t[:, 2])).sum() < 0:  # faces wound inward: turn them
          f = f[:, ::-1]
        solids[shape.id] = (v, f, v.min(axis=0), v.max(axis=0))
      if not it.next():
        break
  keys = sorted(solids, key=lambda k: solids[k][2][0])
  points, found = {}, []
  for i, x in enumerate(keys):
    for y in keys[i + 1:]:
      if solids[y][2][0] >= solids[x][3][0] - inset:
        break
      lo, hi = np.maximum(solids[x][2], solids[y][2]), np.minimum(solids[x][3], solids[y][3])
      if np.any(hi - lo <= inset):
        continue
      within = []
      for p, q in ((x, y), (y, x)):
        if p not in points:
          points[p] = surface_points(solids[p][0], solids[p][1], step, inset)
        near = points[p][np.all((points[p] >= lo) & (points[p] <= hi), axis=1)]
        within.append(near[inside(near, solids[q][0], solids[q][1])])
      hit = np.concatenate(within)
      if len(hit):
        found.append((x, y, len(hit), tuple(np.round(hit.mean(axis=0), 2))))
  name = lambda e: f"{e.is_a()} {e.Name or e.GlobalId}"
  return sorted(((name(model.by_id(a)), name(model.by_id(b)), n, c) for a, b, n, c in found), key=lambda x: -x[2])


def some(items, n=12):
  return ", ".join(map(str, items[:n])) + (f" and {len(items) - n} more" if len(items) > n else "")


def contents(ext, data):
  """Finding texts, (is a problem, text), of one file on its own."""
  found, text = [], ""
  if not data.strip():
    return [(True, "is empty")]
  if ext == ".json":
    strange = []
    value = json.loads(data.decode("utf-8-sig"), parse_constant=lambda c: strange.append(c) or 0)
    if strange:
      found.append((True, f"holds {some(sorted(set(strange)))}, which is not valid JSON"))
    blank, failed, text = [], [], ""
    for path, v in leaves(value):
      if v in (None, "", []) and v is not False and v != 0:
        blank.append(path)
      if isinstance(v, str):
        text += v + "\n"
      if VERDICT.search(path.rpartition(".")[2]) and (v is False or str(v).strip().lower() in ("fail", "failed", "ng", "no", "false")):
        failed.append(path)
    if blank:
      found.append((False, f"has {len(blank)} blank values: {some(blank)}"))
    if failed:
      found.append((False, f"reports a failed check itself: {some(failed)}"))
  elif ext == ".xlsx":
    import openpyxl
    raw = openpyxl.load_workbook(io.BytesIO(data), read_only=True)
    shown = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
    for ws in raw.worksheets:
      stale, errors, filled = [], [], 0
      for r, (a, b) in enumerate(zip(ws.iter_rows(values_only=True), shown[ws.title].iter_rows(values_only=True)), 1):
        for c, (x, y) in enumerate(zip(a, b), 1):
          filled += x is not None
          text += f"{x}\n" if isinstance(x, str) else ""
          where = f"R{r}C{c}"
          if isinstance(x, str) and x.startswith("=") and y is None:
            stale.append(where)
          if str(y) in ERRORS or str(x) in ERRORS:
            errors.append(where)
      if not filled:
        found.append((True, f"sheet {ws.title!r} is empty"))
      if stale:
        found.append((True, f"sheet {ws.title!r} has {len(stale)} formulas with no stored result ({some(stale, 5)}): a reader"
                            " that does not recalculate sees blanks; recalculate it or store the values"))
      if errors:
        found.append((True, f"sheet {ws.title!r} shows errors at {some(errors, 5)}"))
  elif ext == ".dxf":
    layers(data)
  elif ext == ".ifc":
    if hits := clashes(data):
      found.append((True, f"{len(hits)} pairs of elements overlap. Every pair of physical elements was tested, with no filter by "
                          "type, system or who placed them; elements that only touch do not count. Each pair, with how many "
                          "surface sample points of one lie inside the other and their centre (x, y, z): "
                          + "; ".join(f"{a} x {b} ({n} points at {c})" for a, b, n, c in hits)
                          + ". Each is a clash unless the task text allows it; fix the geometry and run this again"))
  elif ext == ".py":
    ast.parse(data.decode("utf-8"))
  elif ext in (".md", ".txt", ".csv", ".html"):
    text = data.decode("utf-8")
  if undone := sorted({m.group(0) for m in UNDONE.finditer(text)}):
    found.append((False, f"still holds placeholder text: {some(undone)}"))
  return found


NAMED = re.compile(r"`([^`\s]*?([\w.-]+\.(?:xlsx|json|dxf|md|csv|py|ifc|zip|pdf|docx|txt|html)))`")


def missing(instruction, have, root):
  """Files the instruction names that are neither written nor among the task's own files."""
  known = {os.path.basename(label.rpartition(":")[2] or label) for label, _ in have.values()}
  for d, dirs, files in os.walk(root):
    dirs[:] = [x for x in dirs if x not in ("node_modules", "__pycache__") and os.path.join(d, x) not in SYSTEM]
    known |= set(files)
  with open(instruction, encoding="utf-8", errors="replace") as f:
    return sorted({m.group(2) for m in NAMED.finditer(f.read())} - known)


def main(argv):
  if len(argv) != 4:
    print(__doc__)
    return 2
  root, instruction, marker = argv[1:]
  have, lines = deliverables(written(root, marker))
  if not have:
    lines.append("PROBLEM: no file was written")
  for (ext, _), (label, data) in have.items():
    try:
      lines += [f"{'PROBLEM' if bad else 'NOTE'} {label}: {text}" for bad, text in contents(ext, data)]
    except Exception as exc:  # an unreadable file is the finding
      lines.append(f"NOTE {label}: could not be read as {ext} ({type(exc).__name__}: {str(exc)[:200]})"
                   if isinstance(exc, ImportError) else
                   f"PROBLEM {label}: could not be read as {ext} ({type(exc).__name__}: {str(exc)[:200]})")
  if names := missing(instruction, have, root):
    lines.append(f"NOTE the task names these files and none exists: {some(names)}")
  lines += register_issues(have, root)
  if have:
    lines += ledger_issues(os.path.join(os.path.dirname(os.path.abspath(marker)), LEDGER), have)
  for tpl in templates(root):
    ext, key = os.path.splitext(tpl)[1].lower(), norm(tpl)
    if (ext, key) not in have:
      continue
    label, got = have[(ext, key)]
    try:
      with open(tpl, "rb") as f:
        issues = compare(ext, f.read(), got)
    except Exception as exc:  # an unreadable file is itself worth reporting
      issues = [f"could not compare ({type(exc).__name__}: {exc})"]
    lines += [f"PROBLEM {label} vs template {tpl}: {i}" for i in issues]
  print("\n".join(x[:9000 if "pairs of elements overlap" in x else 6000 if "no row for these" in x else 1500] for x in lines) or "nothing found")
  return 0


if __name__ == "__main__":
  sys.exit(main(sys.argv))
