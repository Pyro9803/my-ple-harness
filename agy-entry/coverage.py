"""Which binding sentences of a task have nothing in the deliverables that addresses them. Knows no task.

Usage: python3 coverage.py <task folder> <instruction file> <deliverable file or folder>... [--json out.json]

It only finds absence, and only as NOTE lines. It never reads a verdict (PASS, MET, OK, complies) and never says a
requirement is met.
A requirement counts as addressed when one unit of a deliverable (a table row, a paragraph, a JSON value, a drawing
text) either cites its document and clause and carries its substance, or holds enough of its distinctive words.
A unit does not count when it is a near copy of any binding sentence, when the wording around the requirement's own
words is the same around more than ten requirements (rows written from one template), or when it holds nothing but
the requirement's own words and a label.
"""

import collections
import io
import json
import math
import os
import re
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import selfcheck  # noqa: E402

STOP = set("""a an the and or nor but if then than that this these those such each every any all some no not none of on in at to for from
by with without within into onto upon over under above below between among per via as is are was were be been being has have had do does
did shall must may can could should would will it its they them their there here where when which who whom whose what how why also only
other more less most least same both either neither so very own made make used use using based including include includes included shown
see where whereas thereof herein section clause table note notes item items part parts page figure document documents""".split())
COPY = 0.8        # a unit whose words are this share of one requirement's words is a copy of it
TEMPLATE = 10     # one wording around more requirements than this is a template
TERMS = 8         # distinctive words kept per requirement
SHOWN_PROBLEMS, SHOWN_NOTES = 30, 40  # instruction sentences, document clauses
STRONG = re.compile(r"\b(?:must|shall|required?|at least|no (?:more|less|fewer) than|not (?:to )?exceed)\b", re.I)
FORMAT = re.compile(r"\b(?:docx|xlsx|csv|json|zip|pdf|python|tool|columns?|sheets?|files?|folders?|workspace|paragraphs?|headings?)\b|`", re.I)  # selfcheck checks form
GRADING = re.compile(r"\b(?:credit\w*|scor(?:e|es|ed|ing)|grad(?:ed|er|ing)|earns?|forfeit\w*|penal\w*)\b", re.I)  # how the work is judged, not what it is


def words(text):
  return re.findall(r"[a-z][a-z0-9]{2,}", text.lower())


def compact(text):
  return re.sub(r"[^a-z0-9.()]", "", text.lower())


_plain_text = selfcheck.source_text


def read_source(path):
  if path.lower().endswith(".pdf"):
    import pypdf
    return "\n".join(page.extract_text() or "" for page in pypdf.PdfReader(path).pages)
  return _plain_text(path)


def sentences(text):
  parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(*`])|\n\s*(?:[-*•]|\d+[.)])\s+|\n\s*\n|\n(?=#)", text)
  return [" ".join(p.split()) for p in parts if len(p.strip()) >= 25]


def doc_key(path):
  """How a deliverable names this document: its id with a digit, else its two longest name words."""
  stem = os.path.splitext(os.path.basename(path))[0]
  ids = [t for t in re.split(r"[_\s]+", stem) if re.search(r"\d", t) and re.search(r"[a-z]|\d{3}|-", t, re.I) and len(t) >= 3]
  if ids:
    return ("id", compact(max(ids, key=len)))
  return ("words", sorted((w for w in words(stem) if w not in STOP), key=len)[-2:])


def requirements(root, instruction):
  reqs = []
  with open(instruction, encoding="utf-8", errors="replace") as f:
    for i, s in enumerate(sentences(f.read()), 1):
      if STRONG.search(s) and not GRADING.search(s) and not FORMAT.search(s):
        reqs.append({"kind": "instruction", "source": os.path.basename(instruction), "clause": f"#{i}", "text": s})
  for d, dirs, files in os.walk(root):
    dirs[:] = sorted(x for x in dirs if not x.startswith(".") and not selfcheck.OLD.search(x) and x != "output")
    for name in sorted(files):
      path = os.path.join(d, name)
      if not name.lower().endswith(selfcheck.SOURCES) or selfcheck.OLD.search(name) or name.lower() in ("task.md", "instruction.md", "readme.md"):
        continue
      try:
        text = read_source(path)
      except Exception:
        continue
      by_number, by_paragraph = selfcheck.numbered_clauses(text), selfcheck.paragraph_clauses(text)
      clauses = by_paragraph if len(by_paragraph) > len(by_number) else by_number
      if len(clauses) < 3:
        clauses = {f"#{i}": s for i, s in enumerate(sentences(text), 1)}
      for key, body in clauses.items():
        body = " ".join(body.split())[:600]
        if len(body) > 15 and selfcheck.BINDS.search(body):
          reqs.append({"kind": "document", "source": os.path.relpath(path, root), "clause": key, "text": body, "key": doc_key(path)})
  df = collections.Counter(w for r in reqs for w in set(words(r["text"])) - STOP)
  per_source = collections.defaultdict(collections.Counter)
  for r in reqs:
    per_source[r["source"]].update(set(words(r["text"])) - STOP)
  count = collections.Counter(r["source"] for r in reqs)
  for r in reqs:
    common = {w for w, n in per_source[r["source"]].items() if count[r["source"]] >= 20 and n > 0.15 * count[r["source"]]}
    mine = [w for w in dict.fromkeys(words(r["text"])) if w not in STOP and w not in common and not w.isdigit()]
    r["terms"] = sorted(mine, key=lambda w: (df[w], w))[:TERMS]
    r["numbers"] = sorted({n for n in selfcheck.numbers(r["text"]) if n != int(n) or n >= 10})
  return reqs


def units(label, data):
  """(where, text) of the smallest pieces of a deliverable that can address one requirement."""
  ext = os.path.splitext(label)[1].lower()
  out = []
  if ext == ".zip":
    with zipfile.ZipFile(io.BytesIO(data)) as z:
      for n in z.namelist():
        if not n.endswith("/"):
          out += units(f"{label}:{n}", z.read(n))
  elif ext in (".csv", ".xlsx"):
    for s, sheet in enumerate(selfcheck.tables(ext, data)):
      for i, row in enumerate(sheet, 1):
        cells = [c for c in row if c]
        if len(cells) >= 2:
          out.append((f"{label}[{s}]:{i}", " | ".join(cells)))
  elif ext in (".md", ".txt", ".html"):
    text = data.decode("utf-8", "replace")
    for i, p in enumerate(re.split(r"\n\s*\n|\n(?=\s*[|#*-])", text), 1):
      if p.strip():
        out.append((f"{label}:{i}", " ".join(p.split())))
  elif ext == ".json":
    try:
      value = json.loads(data.decode("utf-8-sig"))
    except ValueError:
      return out
    for path, v in selfcheck.leaves(value):
      if isinstance(v, (str, int, float)) and not isinstance(v, bool):
        out.append((f"{label}:{path}", f"{path.replace('_', ' ')}: {v}"))
  elif ext == ".docx":
    with zipfile.ZipFile(io.BytesIO(data)) as z:
      xml = z.read("word/document.xml").decode("utf-8", "replace")
    for i, p in enumerate(re.split(r"</w:p>", xml), 1):
      t = re.sub(r"<[^>]+>", "", p).strip()
      if t:
        out.append((f"{label}:{i}", t))
  elif ext == ".dxf":
    text = data.decode("utf-8", "replace")
    for i, m in enumerate(re.finditer(r"\n\s*1\r?\n([^\r\n]{4,})", text), 1):
      out.append((f"{label}:text{i}", m.group(1)))
  return out


def remainder(text, own, names):
  """The wording of a unit once one requirement's own words, document names and numbers are taken out: a template's shape."""
  return " ".join(t for t in re.findall(r"[a-z]+", text.lower()) if t not in own and t not in names and len(t) > 1)


def cites(unit_compact, r):
  kind, key = r.get("key", (None, None))
  if kind == "id" and key not in unit_compact:
    return False
  if kind == "words" and not all(w in unit_compact for w in key):
    return False
  if kind is None:
    return False
  clause = compact(r["clause"])
  return bool(re.search(r"(?<![0-9.])" + re.escape(clause) + r"(?!\.?[0-9])", unit_compact))


def check(reqs, pieces):
  """Set r["evidence"] and r["rejected"] on every requirement; return counts."""
  names = {w for r in reqs for w in re.findall(r"[a-z]+", os.path.basename(r["source"]).lower())}
  owns = [set(words(r["text"])) - STOP for r in reqs]
  info = []
  for where, text in pieces:
    ws = set(words(text)) - STOP
    copied = len(ws) >= 4 and any(len(ws & own) >= COPY * len(ws) for own in owns)
    info.append((where, text, ws, compact(text), selfcheck.numbers(text), copied))
  matches, shapes = [], collections.defaultdict(set)
  for i, r in enumerate(reqs):
    terms, own = set(r["terms"]), owns[i]
    need = 2 if len(terms) <= 4 else 3
    for j, (where, text, ws, comp, nums, copied) in enumerate(info):
      number = bool(nums & set(r["numbers"]))
      by_cite = cites(comp, r) and (len(terms & ws) >= need or number)
      by_content = len(terms) >= 2 and len(terms & ws) >= need
      if by_cite or by_content:
        shape = remainder(text, own | terms, names)
        shapes[shape].add(i)
        matches.append((i, j, by_cite, number, shape, len(ws - own - terms - names)))
  templated = {sh for sh, rs in shapes.items() if len(rs) > TEMPLATE and sh}
  template_units = {j for i, j, by_cite, number, shape, extra in matches if shape in templated}  # filler for one is filler for all
  for r in reqs:
    r["evidence"], r["rejected"] = [], collections.Counter()
  for i, j, by_cite, number, shape, extra in matches:
    r = reqs[i]
    if len(r["evidence"]) >= 3:
      continue
    if info[j][5]:  # a near copy of any binding sentence addresses none
      r["rejected"]["copy"] += 1
    elif j in template_units:  # the same wording around many requirements' words
      r["rejected"]["template"] += 1
    elif extra < 2 and not number:  # nothing but the requirement's own words and a label
      r["rejected"]["bare"] += 1
    else:
      r["evidence"].append({"where": info[j][0], "how": "cite" if by_cite else "content"})
  used = {j for i, j, *_ in matches}
  return {"units": len(pieces), "matched_units": len(used), "templated_shapes": len(templated), "template_units": len(template_units)}


def findings(reqs, instruction_text, pieces=()):
  """Lines for the model. Document clauses rank by the documents the deliverables already use, then by the instruction's words."""
  absent = [r for r in reqs if not r["evidence"]]
  asked = set(words(instruction_text)) - STOP
  said = compact(" ".join(t for _, t in pieces))
  used = {r["source"] for r in reqs if r["kind"] == "document" and (
    r["key"][1] in said if r["key"][0] == "id" else all(w in said for w in r["key"][1]))}
  lines = []
  first = [r for r in absent if r["kind"] == "instruction"]
  if first:
    lines.append(f"NOTE {len(first)} sentences of the instruction that bind the work have nothing in the deliverables that holds their"
                 " substance (no row, paragraph or value). Check each is met and shown where it concerns: "
                 + " | ".join(f"{r['clause']} {r['text'][:160]}" for r in first[:SHOWN_PROBLEMS]))
  rest = sorted((r for r in absent if r["kind"] == "document"), key=lambda r: (r["source"] not in used, -len(set(r["terms"]) & asked)))
  if rest:
    lines.append(f"NOTE {len(rest)} binding clauses of the documents have nothing in the deliverables that addresses them; the"
                 " ones closest to the instruction first. Open each: if it binds this work, apply it and record it where the"
                 " task asks for requirements; if its subject does not occur here, leave it: "
                 + " | ".join(f"{os.path.basename(r['source'])} {r['clause']} {r['text'][:110]}" for r in rest[:SHOWN_NOTES]))
  return lines


def collect(paths):
  pieces = []
  for p in paths:
    files = [p] if os.path.isfile(p) else [os.path.join(d, f) for d, _, fs in os.walk(p) for f in fs]
    for f in sorted(files):
      with open(f, "rb") as h:
        pieces += units(os.path.basename(f), h.read())
  return pieces


def main(argv):
  args, out = argv[1:], None
  if "--json" in args:
    i = args.index("--json")
    out, args = args[i + 1], args[:i] + args[i + 2:]
  if len(args) < 3:
    print(__doc__)
    return 2
  root, instruction, paths = args[0], args[1], args[2:]
  reqs = requirements(root, instruction)
  pieces = collect(paths)
  stats = check(reqs, pieces)
  with open(instruction, encoding="utf-8", errors="replace") as f:
    lines = findings(reqs, f.read(), pieces)
  print("\n".join(lines) or "nothing found")
  if out:
    with open(out, "w") as f:
      json.dump({"stats": stats, "requirements": [{k: (dict(v) if isinstance(v, collections.Counter) else v) for k, v in r.items()} for r in reqs]}, f, indent=1)
  return 0


if __name__ == "__main__":
  sys.exit(main(sys.argv))
