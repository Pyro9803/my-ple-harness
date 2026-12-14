"""Compares the deliverables with the templates the task supplied: sheets and header rows, JSON keys, DXF layers,
Markdown headings, CSV headers, and archives wrapped in one folder. Also lists the rows of a requirement register that
hold a formula but not the number applied.

Usage: python3 conform.py <task folder> <deliverables list file>
Runs in the task container (python3; openpyxl and ezdxf when installed). Prints one line per check:
MISMATCH lines cost credit, OK lines are matched templates, NOTE lines need a judgement.
"""

import csv
import io
import json
import os
import re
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


def deliverables(listing):
  """{(extension, key): (label, bytes)} of the listed files and of the members of listed archives, plus NOTE lines."""
  out, notes = {}, []
  for path in (p.strip() for p in open(listing, encoding="utf-8", errors="replace")):
    if not path.startswith("/") or not os.path.isfile(path):
      continue
    if path.lower().endswith(".zip"):
      with zipfile.ZipFile(path) as z:
        names = [n for n in z.namelist() if not n.endswith("/")]
        tops = {n.split("/")[0] for n in names}
        if len(tops) == 1 and all("/" in n for n in names):
          notes.append(f"NOTE {path}: every member sits in one folder {tops.pop()}/; check whether the task wants "
                       "the files at the archive root")
        for n in names:
          out[(os.path.splitext(n)[1].lower(), norm(n))] = (f"{path}:{n}", z.read(n))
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


QUANTITY = re.compile(r"\d[\d.,]*\s*[A-Za-z°%$]+(?:[/·][A-Za-z0-9²³]+)*")  # '18.0 kip/in': its slash is no formula
FORMULA = re.compile(r"[^\W\d][\w'’]*\s*[*/^×·²³]\s*[\w(]|[\d)]\s*[*×·/^]\s*\(?\s*[^\W\d]|(?:sqrt|max|min)\s*\(|√", re.I)


def unapplied(value):
  """Whether a register value is a formula, or a blank left for one, without the number the design applied."""
  stated, marker, number = value.lower().rpartition("applied:")
  if marker:
    return not re.search(r"\d", number)
  if ";" in value:  # 'F = max(a*b, c); k <= 2': the number of one part says nothing about the other
    return any(unapplied(part) for part in value.split(";"))
  text = QUANTITY.sub("1", value)
  if not re.search(r"[=≤≥<>]|\b(?:max|min|sqrt)\s*\(", text) or not FORMULA.search(text):
    return False
  # 'Cs = SDS/(R/Ie) = 0.1375' and 'ka = 1 + Lf/100: 2.8 for S' give a number that no operator or variable follows
  return not re.search(r"[=≤≥<>≈:]\s*[-+$]?\d[\d.,]*(?=\s*(?:$|[;,)(]|\d|[a-z]{2}))", text)


def register_rows(rows):
  """The (clause, value) cells of a requirement register, or [] for any other table."""
  for i, row in enumerate(rows[:10]):
    head = [c.lower() for c in row]
    find = lambda *words: next((j for j, c in enumerate(head) if any(w in c for w in words)), None)  # noqa: E731
    document, clause, value = find("document", "source"), find("clause", "section"), find("value", "limit")
    if None not in (document, clause, value) and len({document, clause, value}) == 3:
      return [(r[clause], r[value]) for r in rows[i + 1:] if len(r) > max(clause, value) and r[value]]
  return []


def register_issues(have):
  lines = []
  for (ext, _), (label, data) in have.items():
    try:
      rows = [r for t in tables(ext, data) for r in register_rows(t)]
    except Exception:  # compare() reports an unreadable file
      continue
    if open_rows := [f"{clause}: {value}"[:110] for clause, value in rows if unapplied(value)]:
      lines.append(f"MISMATCH {label}: {len(open_rows)} of {len(rows)} register rows hold a formula or a blank without"
                   " the number applied: " + " | ".join(open_rows[:40]))
    if words := [f"{clause}: {value}"[:80] for clause, value in rows if not re.search(r"\d", value)]:
      lines.append(f"NOTE {label}: {len(words)} of {len(rows)} register rows give words and no number; right for a"
                   " prohibition or a choice, wrong where the clause states or leads to a number: " + " | ".join(words[:40]))
  return lines


def main(argv):
  if len(argv) != 3:
    print(__doc__)
    return 2
  have, notes = deliverables(argv[2])
  lines = notes + register_issues(have)
  for tpl in templates(argv[1]):
    ext, key = os.path.splitext(tpl)[1].lower(), norm(tpl)
    if (ext, key) not in have:
      lines.append(f"NOTE {tpl}: no deliverable named like it ({key}{ext}); fine if the task does not ask for one")
      continue
    label, got = have[(ext, key)]
    try:
      with open(tpl, "rb") as f:
        issues = compare(ext, f.read(), got)
    except Exception as exc:  # an unreadable file is itself worth reporting
      issues = [f"could not compare ({type(exc).__name__}: {exc})"]
    lines += [f"MISMATCH {label} vs template {tpl}: {i}" for i in issues] or [f"OK {label} matches {tpl}"]
  print("\n".join(lines) or "no templates found")
  return 0


if __name__ == "__main__":
  sys.exit(main(sys.argv))
