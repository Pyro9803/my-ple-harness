"""Where the roles keep their shared state in the task container: one conversation hands over to the next only
through these files."""

HOME = "/tmp/harness"
NOTES = f"{HOME}/notes.md"
DELIVERABLES = f"{HOME}/deliverables.txt"
HANDOVER_FILE = f"{HOME}/handover.md"
HARD_FILE = f"{HOME}/hard.txt"
BIN = f"{HOME}/bin"  # the harness's own helper scripts, copied into the task container at the start
NORMATIVE = f"{HOME}/normative.txt"
