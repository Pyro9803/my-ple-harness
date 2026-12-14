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
2. audit: AUDIT with the list clauses.py wrote, in a new conversation that has not seen the first one.
3. check: CHECK with the findings of selfcheck.py and clauses.py, in the audit's conversation.
"""

BOX = "/tmp/.selfcheck"  # the scripts, the instruction (task.md) and an empty file from the time the work began (start)
SCRIPTS = ("selfcheck.py", "clauses.py")
CLAUSES = "/tmp/clauses.csv"
LIST = f"python3 {BOX}/clauses.py list . {BOX}/task.md {BOX}/start {CLAUSES}"
FINDINGS = f"python3 {BOX}/selfcheck.py . {BOX}/task.md {BOX}/start && if [ -f {CLAUSES} ]; then python3 {BOX}/clauses.py check {CLAUSES}; fi"
NO_SCRIPT = "(the script could not run here; go through the files yourself)"
AUDIT_MIN_SEC = 2400  # a stage starts only with this much time left
CHECK_MIN_SEC = 900

RULES = """How to work:
- Read the whole instruction first, then inspect the files it points to before deciding anything.
- Where documents conflict, find the one that governs and say which you used.
- Meet every mandatory limit before you optimize anything.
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

AUDIT = """An engineer finished the task at the end of this message and the deliverables are on disk. You audit them against every binding sentence of the source documents, and you correct them. Most errors left in such work are of two kinds: a clause nobody applied to the design, and a reported number that no longer matches the final files.

A script listed the binding sentences of the documents in {csv}, one per row, with the columns id, file, line, clause, text, verdict, found, where:
{listing}

1. Copy the deliverables to /tmp/before. Read the task text, then open every deliverable.
2. Fill the list, document by document, the task text and the project's own documents first. For each row read the sentence, decide whether its subject occurs in this work, and write
   - verdict: MET, NOT MET or N/A;
   - found: for MET or NOT MET the value or wording that is in the final files now, next to what the sentence asks; for N/A the reason in a few words;
   - where: the deliverable and the place in it.
   Take "found" from the final files, by a script that reads them where it is a number, never from the engineer's notes or memory. A condition the design only meets if something is so ("where", "if", "unless", "within") needs that condition checked for every member, opening, phase and scenario. A sentence that sends you to another clause or document counts with what that clause says. Write the verdicts in batches with python3, but decide each row by reading it: a verdict given to a whole group by a keyword is worth nothing.
3. A row that stands for a whole document: decide from its contents pages which of its sections govern this work, list them with `python3 {tool} add {csv} '<document>' '<regular expression for the clause number or text>'`, fill the new rows, and give the document's row a verdict with the sections you used.
4. Documents in an image or a drawing have no text to list. Look at their pages and add rows by hand for what they require or state.
5. Recompute every number the deliverables report from the final files and the source data, with a new script that does not import or copy the engineer's. Compare all of them: tables, summaries, drawings, models and the text. Correct what is stale or wrong, everywhere it appears.
6. Correct the design or the document for every NOT MET row. When a correction changes the design, run all limits again, not only the one you corrected, and update every file that shows the result. Then set the row to MET with the new value.
7. Change only what a NOT MET row or a wrong number justifies. Keep the engineer's correct work, its file names and formats, and register rows that are right. Where a sentence can be read two ways and the deliverables meet one reading, keep that reading unless the documents rule it out.
8. `python3 {tool} check {csv}` names the rows still open. Finish only when none is open or NOT MET. Keep the list in /tmp; it is not a deliverable.

The task, as the engineer got it:

{task}"""


def audit(task, listing):
  return AUDIT.format(task=task, listing=listing, csv=CLAUSES, tool=f"{BOX}/clauses.py")


def following(stage, left):
  """The stage after this one with `left` seconds to go (None: no limit), or None."""
  if stage == "solve" and (left is None or left > AUDIT_MIN_SEC):
    return "audit"
  if stage in ("solve", "audit") and (left is None or left > CHECK_MIN_SEC):
    return "check"
  return None


CHECK = """Before this is handed in, check it once as a strict reviewer who did not build it. Copy the deliverables to a scratch folder under /tmp first.
1. Read the task text again and list every required file, field, table, section and question. Open the files on disk and confirm each one.
2. For every mandatory limit, read the governing source text again and compare the formula you used with it term by term: what the quantity includes, units, load case, and each factor applied exactly once. Recompute from the input files, for every member of a set and every scenario. Where a limit is met by less than 2%, recompute it by a second route; if the two disagree, or the margin is smaller than the rounding or modelling tolerance, add margin.
3. Where a register or traceability table is required, go through the governing documents clause by clause and through every input your calculation takes from a file, drawing or field record, and confirm each has a row of its own, including the clauses, notes and submittal rules that bind the work and print no number. Split every row that cites several documents or clauses, or holds several values. The script below lists clauses without a row and numbers no row gives: open each one in the source. Add a row if it binds any part of this work, also if you meet it without a calculation. Leave it out only if its subject does not occur in this work.
4. With a script, join the deliverables on the ids they share and compare every field they have in common: numbers, assigned equipment, dates, names. They must agree.
5. Read each check you wrote for skipped cases (same group, touching parts, a filter, a tolerance) and remove every skip the source does not allow.
Fix what is wrong, re-run the checks on the new files, and restore the copy if a change made the result worse. End with the final summary of the deliverables, written for the person who asked for the work.

A script with no knowledge of the task read the files you wrote. Fix each PROBLEM or be sure it is none; judge each NOTE:
{findings}"""
