"""Lists the normative statements in the task's documents: sentences that require, limit or forbid something, each
with its document, page and nearest clause number. A requirement list or register built from it misses less.

Usage: python3 normative.py <file or folder> ... > /tmp/harness/normative.txt
Reads .txt and .md as text and .pdf with pdftotext (or pypdf). Runs in the task container. Prints a count per
document, then <document> | p<page> | <clause> | <sentence>, one per line, short documents first. Project documents
often state requirements without 'shall' (a protocol that "fixes the model"): this list is a floor, not the whole.
"""

import os
import re
import shutil
import subprocess
import sys

WORDS = re.compile(
    r"\b(shall|must|required?|requires|not (?:be )?(?:exceed|less|more|greater|permitted|allowed)|shall not|"
    r"maximum|minimum|at least|at most|no more than|no less than|limit(?:ed|s)?|prohibited|not permitted|"
    r"governs?|supersed\w*|in lieu of|mandatory|comply|compliance)\b|[≤≥]|<=|>=", re.I)
CLAUSE = re.compile(r"^\s*((?:§\s*)?\d+(?:\.\d+){1,4}[a-z]?|[A-Z]\.\d+(?:\.\d+)*|(?:Section|Clause|Article|Item|"
                    r"Note|Table)\s+[\w.\-]+)\b")
PAGE = re.compile(r"^-{2,}\s*page\s+(\d+)\s*-{2,}$", re.I)


def pdf_pages(path):
  if shutil.which("pdftotext"):
    out = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, errors="replace")
    if out.returncode == 0:
      return out.stdout.split("\f")
  import pypdf
  return [p.extract_text() or "" for p in pypdf.PdfReader(path).pages]


def pages(path):
  if path.lower().endswith(".pdf"):
    return pdf_pages(path)
  with open(path, encoding="utf-8", errors="replace") as f:
    text = f.read()
  parts, page, buf = [], 1, []
  for line in text.splitlines():  # read_file's '--- page N ---' markers, kept in saved extracts
    m = PAGE.match(line.strip())
    if m:
      parts.append((page, "\n".join(buf)))
      page, buf = int(m.group(1)), []
    else:
      buf.append(line)
  parts.append((page, "\n".join(buf)))
  return parts


def statements(path):
  """(page, clause, sentence) of every normative sentence in one document."""
  found = []
  chunks = pages(path)
  if chunks and isinstance(chunks[0], str):
    chunks = list(enumerate(chunks, 1))
  clause = ""
  for page, text in chunks:
    for para in re.split(r"\n\s*\n", text):
      first = para.strip().splitlines()[0] if para.strip() else ""
      if m := CLAUSE.match(first):
        clause = m.group(1)
      flat = re.sub(r"\s+", " ", para).strip()
      for sentence in re.split(r"(?<=[.;:])\s+(?=[A-Z(§\d])", flat):
        if 12 <= len(sentence) <= 600 and WORDS.search(sentence):
          found.append((page, clause, sentence))
  return found


def files(args):
  for a in args:
    if os.path.isdir(a):
      for d, dirs, names in os.walk(a):
        dirs[:] = [x for x in dirs if not x.startswith(".")]
        for n in sorted(names):
          if n.lower().endswith((".txt", ".md", ".pdf")):
            yield os.path.join(d, n)
    elif os.path.isfile(a):
      yield a


def main(argv):
  if len(argv) < 2:
    print(__doc__)
    return 2
  per_doc, lines = {}, []
  for path in files(argv[1:]):
    try:
      found = list(dict.fromkeys(statements(path)))
    except Exception as exc:  # one unreadable document must not hide the others
      lines.append(f"{path} | could not read ({type(exc).__name__}: {exc})")
      continue
    per_doc[path] = [f"{path} | p{page} | {clause} | {sentence}" for page, clause, sentence in found]
  # short documents first: project criteria and memos come before long reference standards, which they invoke
  order = sorted(per_doc, key=lambda p: len(per_doc[p]))
  print("# statements per document (short ones first; read a long standard where the project documents invoke it)")
  print("\n".join(f"# {len(per_doc[p]):5d}  {p}" for p in order))
  for p in order:
    if per_doc[p]:
      print("\n".join(per_doc[p]))
  if lines:
    print("\n".join(lines))
  print(f"# {sum(len(v) for v in per_doc.values())} normative statements")
  return 0


if __name__ == "__main__":
  sys.exit(main(sys.argv))
