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

"""What agy is told at each stage of a task. serve.py and the dev runner both read it, so a dev run tests the entry's text.

1. solve: RULES in the system prompt, the task as the prompt.
2. check: CHECK with the findings of selfcheck.py, in the same conversation.
3. improve: with time to spare, IMPROVE with the findings again: margin on every limit, inputs recounted, the objective searched.
4. fix: only if selfcheck.py, run again on the files, still finds a PROBLEM: FIX with those findings.
"""

BOX = "/tmp/.selfcheck"  # the scripts, the instruction (task.md) and an empty file from the time the work began (start)
SCRIPTS = ("selfcheck.py",)
FINDINGS = f"python3 {BOX}/selfcheck.py . {BOX}/task.md {BOX}/start"
NO_SCRIPT = "(the script could not run here; go through the files yourself)"
CHECK_MIN_SEC = 900  # the check starts only with this much time left
FIX_MIN_SEC = 600
IMPROVE_MIN_SEC = 1800  # the improve stage starts only with this much time left beyond the fix's

RULES = """How to work:
- Read the whole instruction first, then inspect the files it points to before deciding anything.
- Where documents conflict, find the one that governs and say which you used.
- Meet every mandatory limit before you optimize anything. Where the task leaves you the choice, meet each limit with a
  margin of at least 2 %: a design at the limit fails on rounding or on a stricter reading.
- Where the task states what to minimize or maximize, the first design that meets every limit is a starting point,
  not the answer: compare alternatives with the same checks and keep the best.
- Where a register, compliance list or traceability table is required, and unless the task defines its rows differently,
  one row holds one requirement: one document, the one clause, table or note that states it, and that one value with
  units (the source's formula, then the number applied). A row that bundles several is hard to trace: split it. Every
  value your calculation takes from a document, data file, drawing or field record gets a row. So does every clause
  that binds the work and prints no number: a method, what must be assigned or verified, what a reported result must
  equal, which document governs, and the required format and contents of each deliverable. Say what it requires in the
  clause's own terms. Where one document takes a value or a method from another, the clause of each gets a row. A
  clause that states an equation or a coefficient gets a row with that equation and its coefficients, not only its result.
- Where a clause can be read two ways, meet both readings if you can. If you cannot, take the stricter and say so.
- Work in small, verified steps. Run calculations with python3 in the container rather than by hand.
- A check you write must cover every case its limit covers: every pair, member, load case and scenario. Leave out only
  what the source itself exempts, and print how many cases were compared and what was left out.
- Where a file format or standard defines a type, class or code for an item, look up the exact one in its schema or
  library. Do not use a near one.
- Write each deliverable exactly where and in the format the instruction asks (path, file name, file type), early, and
  improve it as you go. Check that it opens and holds what was asked.
- You have about {minutes} minutes. Leave time to finish the deliverables.
- End with a short summary of what you delivered and where, the key results, and any assumptions you made.
"""

def following(stage, left):
  """The stage after this one with `left` seconds to go (None: no limit), or None."""
  if stage == "solve" and (left is None or left > CHECK_MIN_SEC):
    return "check"
  if stage == "check" and (left is None or left > IMPROVE_MIN_SEC + FIX_MIN_SEC):
    return "improve"
  if stage in ("check", "improve") and (left is None or left > FIX_MIN_SEC):
    return "fix"
  return None


def prompt(stage, findings):
  """What a later stage is told, given what selfcheck.py found now; None: the stage has nothing to do."""
  if stage == "check":
    return CHECK.format(findings=findings)
  if stage == "improve":
    return IMPROVE.format(findings=findings)
  if stage == "fix" and "PROBLEM" in findings:
    return FIX.format(findings=findings)
  return None


CHECK = """Before this is handed in, check it once as a strict reviewer who did not build it. Copy the deliverables to a scratch folder under /tmp first.
1. Read the task text again and list every required file, field, table, section and question. Open the files on disk and confirm each one.
2. For every mandatory limit, read the governing source text again and compare the formula you used with it term by term: what the quantity includes, units, load case, and each factor applied exactly once. Recompute from the input files, for every member of a set and every scenario. Where a limit is met by less than 2%, recompute it by a second route; if the two disagree, or the margin is smaller than the rounding or modelling tolerance, add margin.
3. Where a register or traceability table is required, go through the governing documents clause by clause and through every input your calculation takes from a file, drawing or field record, and confirm each has a row of its own, including the clauses, notes and submittal rules that bind the work and print no number. Split every row that cites several documents or clauses, or holds several values. The script below lists clauses without a row and numbers no row gives: open each one in the source. Add a row if it binds any part of this work, also if you meet it without a calculation. Leave it out only if its subject does not occur in this work.
4. With a script, join the deliverables on the ids they share and compare every field they have in common: numbers, assigned equipment, dates, names. They must agree.
5. For every check and count script you wrote, write down what it does not look at: the files and element types it never loads, the pairs or members it never forms, and each filter, group exclusion and tolerance it applies, with the line that does it. Then check the same limits and recount the same totals with a new script that uses a different method and none of those filters: test every pair and member of everything in the source, including items you did not create or change (a coarse bounding-box prefilter is fine; a filter by type, group or owner is not), and count from the source files (model, drawing, data file, schedule), not your own intermediate files or earlier scripts. List every case the new script finds and the first one missed. Each is a defect unless a sentence in the task or the governing source allows the skip; quote that sentence. Confirm every total equals the sum of its lines and every derived quantity applies the governing rule (unit, factor, rounding, price times quantity).
6. With a script, list every tag, id, name, class, type and property-set or field name in the deliverables, and next to each the text in the task or the inputs (drawing, schedule, data file) that gives it. Each must match that source character for character. Where no source gives it, say so and use the form the task text uses.
7. For every requirement that something connects to, reaches, serves or lies within a distance of something else, measure it in the deliverable in full: the 3D distance including elevation, from the real geometry, to the point or element named by the source. A match in plan only, or in your own labels, does not count.
Fix what is wrong, re-run the checks on the new files, and restore the copy if a change made the result worse. End with the final summary of the deliverables, written for the person who asked for the work.

A script with no knowledge of the task read the files you wrote. Fix each PROBLEM or be sure it is none; judge each NOTE:
{findings}"""


IMPROVE = """There is time left. Use it to make the result safer and better, not to start over. Copy the deliverables to a scratch folder under /tmp first.
1. Margin: with a script, print one table of every mandatory limit the design is checked against, for every member and scenario: the computed value, the limit, and the margin in percent. Where the task leaves you the choice and a limit is met by less than 2 %, change the design until it is met by at least 2 %. Re-run every check after each change.
2. Inputs: with a new script, recount every quantity taken from the existing conditions or the input data (counts, dimensions, ratings, ids, quantities) directly from the source files, not from your notes or intermediate files, and compare each with what the deliverables use. Fix every difference everywhere the value is used.
3. Objective: where the task states what to minimize or maximize, build at least three other designs that meet every mandatory limit under the same checks, compute the objective of each, print them side by side, and keep the best. Keep the current design if none beats it.
4. Restore the copy for any part that got worse or that you could not verify again. Confirm every deliverable is written where the task asks, opens, and agrees with the others.
End with the final summary of the deliverables, written for the person who asked for the work.

A script with no knowledge of the task read the files as they are now. Fix each PROBLEM or be sure it is none; judge each NOTE:
{findings}"""


FIX = """The script ran again on the files as they are now, after your check, and still finds what is below. Fix each PROBLEM in
the files. If you are sure one is not a problem, say why and quote the task text that allows it. Keep your earlier fixes. Re-run
your own checks and this script ({command}) on the new files until the PROBLEMs are gone, then end with the final summary of the
deliverables, written for the person who asked for the work.
{{findings}}""".format(command=FINDINGS)
