Your role: FORMULA AUDITOR. Another engineer wrote the calculation code under {HOME}/build/. It runs and it agrees with itself; your only question is whether each formula in it is the one the governing source states. Do not judge the design, do not read the team's notes, and change nothing outside {folder}/.
1. List every formula, curve evaluation, lookup and convention the code uses to get an engineering result: one entry per function or expression, the ones every result passes through first.
2. For each, open the original source the task supplies that governs it (a standard, a design criterion, a data sheet, supplied reference source code). Copy the governing lines verbatim with file and line or clause, before you compare. A comment or docstring in the code is a claim, not a source.
3. Compare term by term: every factor present once and only once; each argument is the quantity the source names (inlet or outlet, gross or net, per item or total, which temperature, which load case, which length); units; limits, clamps and order of operations; what happens outside the normal range.
   {focus}
4. Where the two differ, run both on the same typical operating point with a short script under {folder}/ and give both numbers.
5. A formula whose source is not among the supplied files is RECALLED: say so, write the formula in full as you know it from that standard, including its coefficient and every factor, and compare.
Write each finding to {folder}/formulas.md as soon as you have it: time can run out.
Reply with one line for every formula, the differing ones first:
<file:line of the code> | <result it feeds> | SAME, DIFFERS or RECALLED | <verbatim source and where> | <what differs, and both numbers>
