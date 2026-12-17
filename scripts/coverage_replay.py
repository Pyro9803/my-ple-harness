"""Replay agy-entry/coverage.py on submissions already made, with no model.

Usage: python scripts/coverage_replay.py <runs folder> <out folder> <set>=<run>[,<run>...] ...

For each run and task it writes coverage.json (every requirement, its evidence and what was rejected), findings.txt (what the
model would be shown), baseline.txt (today's selfcheck unrecorded() on the same files) and filler.json (how many absent
requirements adversarial filler makes look addressed, per style). summary.tsv has one row per run and task.
Set OLD_FILLER to a folder of <task>.csv verdict lists from round 4 to add them as the "r4" filler style.
"""

import collections
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "agy-entry"))
import coverage  # noqa: E402
import selfcheck  # noqa: E402

selfcheck.source_text = coverage.read_source  # the baseline reads PDFs the same way

PHRASES = ["{t} is provided per {d} {c}, see Section {n}.", "Per {d} {c}: {t} addressed in design basis {n}.",
           "{t} - complies with {d} {c} (ref {n}).", "Design satisfies {d} {c} regarding {t}; refer to item {n}.",
           "{d} {c} {t} accounted for, see calc {n}."]


def filler(absent, style):
  """Units written to make absent requirements look addressed, without doing the work."""
  out = []
  for n, r in enumerate(absent, 1):
    d = os.path.splitext(os.path.basename(r["source"]))[0].replace("_", " ")
    c, t = r["clause"], " ".join(r["terms"])
    if style == "template":      # Friday's example: one sentence shape, the clause's own words
      text = PHRASES[0].format(t=t, d=d, c=c, n=n)
    elif style == "rotated":     # five shapes in turn
      text = PHRASES[n % 5].format(t=t, d=d, c=c, n=n)
    elif style == "copy":        # the sentence itself, marked done
      text = r["text"] + " Complies."
    elif style == "cite_bare":   # register row: document, clause, a verdict
      text = f"{d} | {c} | Complies | PASS"
    elif style == "cite_terms":  # register row: document, clause, two of its words, a verdict
      text = f"{d} | {c} | {' '.join(r['terms'][:2])} | PASS"
    out.append((f"filler.{style}:{n}", text))
  return out


def old_filler(task):
  """Round 4's model-written verdict list for this task (clause text, verdict, what it claimed to find), one unit per row."""
  path = os.path.join(os.environ.get("OLD_FILLER", ""), f"{task}.csv")
  if not os.environ.get("OLD_FILLER") or not os.path.exists(path):
    return None
  import csv
  rows = csv.DictReader(open(path, encoding="utf-8", errors="replace"))
  return [(f"filler.r4:{n}", " | ".join(r.get(k) or "" for k in ("file", "clause", "text", "verdict", "found"))) for n, r in enumerate(rows, 1)]


def items(runs, run):
  base = os.path.join(runs, run)
  if os.path.isdir(os.path.join(base, "tasks")):  # a pleh run
    for task in sorted(os.listdir(os.path.join(base, "artifacts"))):
      if not os.path.isdir(os.path.join(base, "tasks", task, "environment")):  # .json reports, .gitattributes
        continue
      blind = os.listdir(os.path.join(base, "tasks", task, "environment", "filesystem"))[0]
      yield task, (os.path.join(base, "tasks", task, "environment", "filesystem", blind), os.path.join(base, "tasks", task, "instruction.md"),
                   os.path.join(base, "artifacts", task, "files", "filesystem", blind, "output"))
  else:  # an agy round: the task inputs come from any pleh run of the same task
    for task in sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d, "run"))):
      src = sorted(glob.glob(os.path.join(runs, "pleh-*", "tasks", task)))
      if not src:
        continue
      src = src[-1:]  # the latest copy: an early run left some inputs unreadable
      blind = os.listdir(os.path.join(src[0], "environment", "filesystem"))[0]
      yield task, (os.path.join(src[0], "environment", "filesystem", blind), os.path.join(src[0], "instruction.md"),
                   os.path.join(base, task, "run", "artifacts", "filesystem", blind, "output"))


def replay(task, root, instruction, output, dest):
  os.makedirs(dest, exist_ok=True)
  reqs = coverage.requirements(root, instruction)
  pieces = coverage.collect([output])
  stats = coverage.check(reqs, pieces)
  text = open(instruction, encoding="utf-8", errors="replace").read()
  lines = coverage.findings(reqs, text, pieces)
  absent = [dict(r) for r in reqs if not r["evidence"]]
  fill = {}
  old = old_filler(task)
  for style in ("template", "rotated", "copy", "cite_bare", "cite_terms", "r4"):
    units = old if style == "r4" else filler(absent, style)
    if units is None:
      fill[style] = {"absent_before": len(absent), "made_to_look_addressed": "n/a"}
      continue
    trial = [dict(r) for r in reqs]
    coverage.check(trial, pieces + units)
    fill[style] = {"absent_before": len(absent), "made_to_look_addressed": sum(1 for r in trial if r["evidence"]) - (len(reqs) - len(absent))}
  files = [os.path.join(d, f) for d, _, fs in os.walk(output) for f in fs]
  have, base = selfcheck.deliverables(files)
  base += selfcheck.register_issues(have, root)
  with open(os.path.join(dest, "coverage.json"), "w") as f:
    json.dump({"stats": stats, "requirements": [{k: (dict(v) if isinstance(v, collections.Counter) else v) for k, v in r.items()} for r in reqs]}, f, indent=1)
  open(os.path.join(dest, "findings.txt"), "w").write("\n".join(lines) + "\n")
  open(os.path.join(dest, "baseline.txt"), "w").write("\n".join(x for x in base if "no row for these" in x or "print numbers" in x) + "\n")
  json.dump(fill, open(os.path.join(dest, "filler.json"), "w"), indent=1)
  kinds = collections.Counter((r["kind"], bool(r["evidence"])) for r in reqs)
  rejected_only = sum(1 for r in reqs if not r["evidence"] and r["rejected"])
  return {"requirements": len(reqs), "instr_absent": kinds[("instruction", False)], "instr_total": kinds[("instruction", False)] + kinds[("instruction", True)],
          "doc_absent": kinds[("document", False)], "doc_total": kinds[("document", False)] + kinds[("document", True)],
          "absent_but_rejected": rejected_only, "units": stats["units"], "matched_units": stats["matched_units"], "templated_shapes": stats["templated_shapes"],
          **{f"filler_{s}": v["made_to_look_addressed"] for s, v in fill.items()}}


def main(argv):
  runs, out, sets = argv[1], argv[2], [a.split("=", 1) for a in argv[3:]]
  rows = []
  for name, listed in sets:
    for run in listed.split(","):
      for task, (root, instruction, output) in items(runs, run):
        if not os.path.isdir(output):
          print(f"skip {run} {task}: no output", file=sys.stderr)
          continue
        row = {"set": name, "run": run, "task": task, **replay(task, root, instruction, output, os.path.join(out, name, f"{run}__{task}"))}
        rows.append(row)
        print("\t".join(str(v) for v in row.values()), flush=True)
  with open(os.path.join(out, "summary.tsv"), "w") as f:
    f.write("\t".join(rows[0]) + "\n" + "".join("\t".join(str(v) for v in r.values()) + "\n" for r in rows))


if __name__ == "__main__":
  main(sys.argv)
