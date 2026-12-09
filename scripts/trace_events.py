"""Reads the harness's trace events (`EVENT {json}` log lines, pleh/loop/events.py) back out of the runs.

  python3 scripts/trace_events.py [runs or one run]            # writes agent/events.jsonl next to each trial's log
  python3 scripts/trace_events.py --require <run>              # same, and fails when a trial with a log has no event
  uv run --with duckdb python scripts/trace_events.py --sql "select phase, count(*) from calls group by all" [runs]

Each line of events.jsonl is one event with `run` and `task` added. --sql runs a DuckDB query over every
events.jsonl under the runs: table `events` (all of them, a column per field), and views `calls` (one model call
each: seconds, tokens, tools, text), `phases` (phase_start), `audits` (audit) and `symptoms`.
"""

import glob
import json
import os
import re
import sys

EVENT = re.compile(r"^(?:harness: )?EVENT (\{.*\})\s*$")
VIEWS = {"calls": "call", "phases": "phase_start", "audits": "audit", "symptoms": "symptom"}


def events(log):
  """The events of a harness log, in order; a line that is not valid JSON (cut by the evaluator) is skipped."""
  out = []
  for line in log.splitlines():
    if m := EVENT.match(line):
      try:
        out.append(json.loads(m.group(1)))
      except ValueError:
        continue
  return out


def trials(runs):
  """(trial folder, run id, task) of every trial with a harness log under a runs folder or one run."""
  found = glob.glob(os.path.join(runs, "attempt*", "jobs", "*", "*__*")) or glob.glob(
      os.path.join(runs, "*", "attempt*", "jobs", "*", "*__*"))
  for trial in sorted(found):
    if "-regrade" not in trial and os.path.exists(os.path.join(trial, "agent", "my-ple-harness.txt")):
      yield trial, trial.split(os.sep)[-5], os.path.basename(trial).split("__")[0]


def extract(runs):
  """Writes events.jsonl for every trial: [(trial, number of events)]."""
  counts = []
  for trial, run, task in trials(runs):
    with open(os.path.join(trial, "agent", "my-ple-harness.txt"), encoding="utf-8", errors="replace") as f:
      found = events(f.read())
    with open(os.path.join(trial, "agent", "events.jsonl"), "w", encoding="utf-8") as f:
      f.writelines(json.dumps({"run": run, "task": task, **e}, separators=(",", ":")) + "\n" for e in found)
    counts.append((trial, len(found)))
  return counts


def query(runs, sql):
  import duckdb  # not a harness dependency: uv run --with duckdb
  files = [os.path.join(t, "agent", "events.jsonl") for t, n in extract(runs) if n]
  if not files:
    sys.exit("no trace events under " + runs)
  db = duckdb.connect()
  db.execute("create table events as select * from read_json_auto(?, union_by_name=true, format='newline_delimited')",
             [files])
  for view, name in VIEWS.items():
    db.execute(f"create view {view} as select * from events where event = '{name}'")
  db.sql(sql).show(max_rows=200, max_width=220)


def main(args):
  require, sql = "--require" in args, None
  if "--sql" in args:
    sql = args[args.index("--sql") + 1]
    args = [a for i, a in enumerate(args) if i not in (args.index("--sql"), args.index("--sql") + 1)]
  paths = [a for a in args if not a.startswith("--")]
  runs = paths[0] if paths else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "ple", "runs")
  if sql:
    return query(runs, sql)
  counts = extract(runs)
  for trial, n in counts:
    print(f"{n:6d} events  {trial}")
  empty = [t for t, n in counts if not n]
  if require and (empty or not counts):
    sys.exit("NO TRACE: " + ("no trial log found under " + runs if not counts else
                             "these trials logged no event: " + ", ".join(empty)))


if __name__ == "__main__":
  main(sys.argv[1:])
