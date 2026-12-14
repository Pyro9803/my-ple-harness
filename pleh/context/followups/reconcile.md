While you built, clerks listed the requirements for the register or traceability table, document by document, from the source documents alone. Their files are below and their summaries follow.
{files}
1. Each register/<n>/rows.jsonl is one clerk's list: one finds rows that the other misses. Have the build script load them all, drop exact repeats, and file every row that is right next to your own rows, in the form the task asks for. If the task asks for no such table, use the rows only for step 3.
2. Where a row ends in "applied: ?" or holds a formula without its number, have the script fill in the number your design applied, from its own variables. Spot-check the rows on which a HARD requirement rests. An extra correct row costs nothing unless the task says otherwise; a row from a superseded document, or one for another building or load case, does: drop any from a document that an excluded.md lists for such a reason, your own too.
3. Where a clerk's number differs from yours, or a clerk lists a requirement your design does not check, open the governing source, copy its wording and decide from that text. Do not average, and do not keep yours because it is already built. A formula of yours is overturned only by the quoted line of a supplied file. Write each decision, with the quoted text, under ## Settled in the notes, and correct the value everywhere it is used.
4. Re-run the build and check the files at their final paths. Keep a complete version on disk after each change: this step can be cut short.
Update ## Status in the notes, then reply with a short summary: what differed, what you decided and why.

{replies}
