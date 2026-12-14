"""Known signs that a run is going wrong, logged as `SYMPTOM <code> [<phase>]: <detail>` lines to grep afterwards.

With STOP_ON_SYMPTOMS=1 (dev runs only, never in the entry) a symptom marked stop ends the task at once: this
model cannot get anywhere with this harness, and the rest of the run would only burn time.
"""

import os
from collections import Counter

STOP = os.environ.get("STOP_ON_SYMPTOMS") == "1"
# code: (stop, what it means)
CODES = {
    "no_notes": (False, "orient wrote no notes: later steps have no requirements to work from"),
    "gave_up": (False, "the model says it cannot read, access or produce something"),
    "unreadable_file": (False, "read_file returned mostly undecodable bytes: an image or a format the harness"
                               " does not extract"),
    "tool_error_loop": (False, "the same failing tool result 3 times in a row"),
    "model_error_loop": (False, "the same model call error 3 times in a row"),
    "reply_cut": (False, "a reply hit the output token cap"),
    "context_full": (False, "the prompt filled the context window: a reply was cut short, or a call was refused"
                            " with nothing left to cut (the step then hands over or wraps up)"),
    "notes_clipped": (False, "notes plus handover exceed NOTES_CHARS: their middle (the Requirements) is cut"),
    "bad_deliverables_list": (False, "the deliverables list is missing or has lines that are not absolute paths"),
    "empty_audit": (False, "neither the HARD file nor the notes flag a HARD requirement, so the verifier's HARD checks enforce nothing"),
    "verifier_edited": (False, "the verifier changed a deliverable or a build file (logged only; its verdict stands)"),
    "reporter_edited": (False, "the reporter changed a deliverable; the harness put it back"),
    "nothing_built": (True, "no deliverable on disk after the build steps"),
    "model_broken": (True, "a model call failed for good"),
}


class Stop(Exception):
  """A stop symptom under STOP_ON_SYMPTOMS=1."""


class Symptoms:

  def __init__(self, log, event=None):
    self.log, self.event, self.seen, self.phase = log, event, Counter(), "start"

  async def __call__(self, code, detail=""):
    self.seen[code] += 1
    if self.seen[code] <= 3:  # the summary line counts the rest
      await self.log(f"SYMPTOM {code} [{self.phase}]: {' '.join(detail.split())[:300]}")
    if self.event:
      await self.event("symptom", code=code, detail=" ".join(detail.split())[:300])
    if CODES[code][0] and STOP:
      raise Stop(code)

  def summary(self):
    return ", ".join(f"{c} x{n}" if n > 1 else c for c, n in self.seen.items()) or "none"
