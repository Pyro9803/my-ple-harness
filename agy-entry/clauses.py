# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Lists every sentence of a task's documents that binds the work, and says which of them still have no verdict.

  python3 clauses.py list <task folder> <instruction file> <start marker> <csv to write>
  python3 clauses.py add <csv> <document> <regular expression>
  python3 clauses.py check <csv>

It knows no task: it reads the documents the task came with, and nothing decides here whether a sentence applies. The
model fills verdict (MET, NOT MET, N/A), found and where; `check` lists what is still open. The shortest documents are
listed sentence by sentence up to ROOM rows. Each longer one, usually a general standard, gets a single row, and `add`
lists those of its sentences whose clause number or text matches. serve.py puts this file next to selfcheck.py in the
task container, whose document reader it uses.
"""

import collections
import csv
import os
import re
import sys

import selfcheck

FIELDS = ["id", "file", "line", "clause", "text", "verdict", "found", "where"]
KINDS = (*selfcheck.SOURCES, ".sec", ".html", ".xlsx", ".dxf")
BINDS = re.compile(r"\b(?:shall|must|prohibited|not permitted|not allowed|at least|no (?:more|less|fewer|greater|closer) than|"
                   r"(?:may|can|do|does|is|are|to|will) not|cannot|never|not (?:be )?(?:exceed|less|more|greater)|"
                   r"(?:is|are) (?:required|limited|taken|based|to)|minimum|maximum|exactly|only)\b|[≤≥]", re.I)
STRONG = re.compile(r"\b(?:shall|must|prohibited|not permitted|not allowed)\b|[≤≥]", re.I)
MANY = 150  # a file with more hits than this keeps those with a word of command
ROOM = 400
HEAD = re.compile(r"^\W*((?:[A-Z]{1,3}-)?\d{1,4}(?:[.-]\d{1,3})*(?:\(\w{1,4}\))*|\(\w{1,4}\)|[A-Z]\.)[.)]?\s+\S")


def pdf_text(path):
  try:
    return selfcheck.source_text(path)
  except Exception:  # no pdftotext here
    try:
      import fitz
      return "\n".join(p.get_text() for p in fitz.open(path))
    except ImportError:
      import pypdf
      return "\n".join(p.extract_text() or "" for p in pypdf.PdfReader(path).pages)


def text_of(path):
  ext = os.path.splitext(path)[1].lower()
  if ext == ".pdf":
    return pdf_text(path)
  if ext == ".xlsx":
    import openpyxl
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    cells = (str(v).strip() for ws in wb.worksheets for row in ws.iter_rows(values_only=True) for v in row if isinstance(v, str))
    return "\n\n".join(c for c in cells if " " in c)
  if ext == ".dxf":
    with open(path, encoding="utf-8", errors="replace") as f:
      lines = f.read().splitlines()
    return "\n\n".join(re.sub(r"\\P", " ", b.strip()) for a, b in zip(lines[::2], lines[1::2]) if a.strip() in ("1", "3") and " " in b.strip())
  if ext in (".sec", ".html"):
    with open(path, encoding="utf-8", errors="replace") as f:
      return selfcheck.html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</(?:P|TTL|ITM|LST|TXT|li|h\d|td|tr)>", "\n\n", f.read(), flags=re.I)))
  return selfcheck.source_text(path)


def sentences(text):
  """(line number, clause number with its letter, sentence) of every sentence, across wrapped lines."""
  block, number, mark, start = [], "", "", 1
  for n, line in enumerate([*text.splitlines(), ""], 1):
    head = HEAD.match(line)
    if block and (not line.strip() or head or re.match(r"\s*(?:[-*•|#]|\*\*)\s*\S", line)):
      for s in re.split(r"(?<=[a-z)\]%\"'*`][.;])\s+(?=\W*[A-Z(])", " ".join(" ".join(block).split())):
        yield start, mark, s
      block = []
    if line.strip():
      if not block:
        start = n
      if head and re.search(r"\d", head.group(1)):
        number = mark = head.group(1)
      elif head:
        mark = f"{number} {head.group(1)}".strip()
      block.append(line)


def binding(text):
  hits, seen = [], set()
  for n, mark, s in sentences(text):
    if 15 < len(s) and BINDS.search(s) and key(s) not in seen:
      seen.add(key(s))
      hits.append((n, mark, s))
  return [h for h in hits if STRONG.search(h[2])] if len(hits) > MANY else hits


def sources(root, marker):
  """The documents the task came with, in the task folder and the other folders that are not the system's."""
  since, found = os.stat(marker).st_mtime, set()
  for top in {os.path.abspath(root), "/"}:
    for d, dirs, files in os.walk(top):
      dirs[:] = [x for x in dirs if not x.startswith(".") and x not in ("node_modules", "__pycache__") and not selfcheck.OLD.search(x)
                 and (os.path.join(d, x) not in selfcheck.SYSTEM or os.path.join(d, x) == os.path.abspath(root))]
      for f in files:
        path = os.path.join(d, f)
        if f.lower().endswith(KINDS) and not selfcheck.OLD.search(f) and not f.startswith(".") and os.path.isfile(path) \
            and os.stat(path).st_mtime <= since:
          found.add(path)
  return sorted(found)


def key(text):
  return re.sub(r"\W+", "", text.lower())


def save(path, rows):
  with open(path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, FIELDS, restval="", extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)


def load(path):
  csv.field_size_limit(10_000_000)
  with open(path, newline="", encoding="utf-8-sig") as f:
    return list(csv.DictReader(f))


def write_list(root, instruction, marker, out):
  docs, whole, seen, notes = [], [], set(), []
  for path in [instruction, *sources(root, marker)]:
    name = "the task text" if path == instruction else path
    try:
      hits = binding(text_of(path))
    except Exception as exc:  # the model must read that one by itself
      notes.append(f"{name}: not readable here ({type(exc).__name__}); read it yourself and add its rows")
      whole.append({"file": name, "text": "NOT READABLE for the script: open it yourself; which of its requirements apply to this work?"})
      continue
    new = [h for h in hits if key(h[2]) not in seen]
    seen |= {key(h[2]) for h in new}  # the same document in two formats
    if new:
      docs.append((name, new))
    elif not hits and path.lower().endswith(".pdf"):
      notes.append(f"{name}: no text found; look at its pages and add its rows")
      whole.append({"file": name, "text": "NO TEXT in this file: look at its pages; which of its requirements and values apply to this work?"})
  rows = []
  for name, hits in docs[:1] + sorted(docs[1:], key=lambda d: len(d[1])):
    if len(rows) + len(hits) > ROOM and name != "the task text":
      whole.append({"file": name, "text": f"WHOLE DOCUMENT, {len(hits)} binding sentences: which of its clauses apply to this work?"})
      notes.append(f"{name}: one row for {len(hits)} binding sentences")
    else:
      rows += [{"file": name, "line": n, "clause": mark, "text": s[:700]} for n, mark, s in hits]
      notes.append(f"{name}: {len(hits)} rows")
  save(out, [{"id": i, **r} for i, r in enumerate(rows + whole, 1)])
  return [f"{len(rows) + len(whole)} rows in {out}", *notes]


def add(path, document, pattern):
  rows = load(path)
  have, n = {(r["file"], key(r["text"])) for r in rows}, max([int(r["id"]) for r in rows if (r["id"] or "").isdigit()], default=0)
  new = [{"id": n + i, "file": document, "line": at, "clause": mark, "text": s[:700]} for i, (at, mark, s) in enumerate(
      (h for h in binding(text_of(document)) if (document, key(h[2][:700])) not in have and (re.match(pattern, h[1]) or re.search(pattern, h[2], re.I))), 1)]
  save(path, rows + new)
  return [f"{len(new)} rows added", *(f"{r['id']} {r['clause']}: {r['text'][:160]}" for r in new[:60])]


def check(path):
  """Finding lines on a filled list: rows without a verdict, still not met, without evidence, or filled in bulk."""
  rows = load(path)
  kinds = collections.defaultdict(list)
  same = collections.Counter(key(r.get("found") or "") for r in rows)
  for r in rows:
    verdict, found = key(r.get("verdict") or ""), (r.get("found") or "").strip()
    kind = ("not" if verdict == "notmet" else "open" if verdict not in ("met", "na")
            else "bare" if not found or (verdict == "met" and not (r.get("where") or "").strip())
            else "bulk" if same[key(found)] > 10 else "ok")
    kinds[kind].append(f"{r.get('id')} {os.path.basename(r.get('file') or '')} {r.get('clause') or ''}: {(r.get('text') or '')[:90]}")
  say = {"not": "PROBLEM {}: {} of {} rows are NOT MET", "open": "PROBLEM {}: {} of {} rows have no verdict",
         "bare": "PROBLEM {}: {} of {} rows give a verdict without what was found or where",
         "bulk": "NOTE {}: {} of {} rows share their finding with more than ten others, so they were probably not read one by one"}
  return [f"{text.format(path, len(kinds[k]), len(rows))}: " + " | ".join(kinds[k][:30]) for k, text in say.items() if kinds[k]]


def main(argv):
  if argv[1:2] == ["list"] and len(argv) == 6:
    print("\n".join(write_list(*argv[2:])))
  elif argv[1:2] == ["add"] and len(argv) == 5:
    print("\n".join(add(*argv[2:])))
  elif argv[1:2] == ["check"] and len(argv) == 3:
    print("\n".join(check(argv[2])) or "every row has a verdict")
  else:
    print(__doc__)
    return 2
  return 0


if __name__ == "__main__":
  sys.exit(main(sys.argv))
