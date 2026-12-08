"""Trace events: what the harness did, as one `EVENT {json}` line each in the run's log.

The log is the only thing the evaluator keeps of a run (the live file stays in the serve container and the scratch
files in the task container), so the events ride in it. `scripts/trace_events.py` reads them back into events.jsonl.
Every event carries `event`, `seq`, `t` (seconds since the task started) and `phase`.
"""

import contextlib
import json

PREFIX = "EVENT "
MAX_CHARS = 19_000  # under taskbridge's 20k cut, which would break the JSON
TEXT = 800


def clip(text, limit=TEXT):
  text = str(text or "")
  return text if len(text) <= limit else text[:limit] + f"...[{len(text) - limit} chars cut]"


class Events:

  def __init__(self, session, budget):
    self.session, self.budget, self.phase, self.seq = session, budget, "start", 0

  async def __call__(self, name, **fields):
    """Logs one event. Never raises: a trace must not end a task."""
    with contextlib.suppress(Exception):
      self.seq += 1
      head = {"event": name, "seq": self.seq, "t": round(self.budget.clock() - self.budget.start, 1),
              "phase": self.phase}
      line = json.dumps({**head, **fields}, separators=(",", ":"), default=str)
      if len(line) > MAX_CHARS:
        line = json.dumps({**head, "cut": f"{len(line)} characters, fields dropped: {', '.join(fields)}"})
      await self.session.log(PREFIX + line)
