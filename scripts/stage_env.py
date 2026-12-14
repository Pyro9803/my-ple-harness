"""Sets KEY=VALUE pairs in the env: block of a staged submission.yaml (scripts/dev3.sh; never the entry's own file).

Usage: stage_env.py <submission.yaml> KEY=VALUE ..."""

import re
import sys


def with_env(text, pairs):
  """`text` with each pair first in its env: block, replacing a line that already sets the key."""
  for key in pairs:
    text = re.sub(rf"^[ \t]+{re.escape(key)}:.*\n?", "", text, flags=re.M)
  lines = "".join(f'  {k}: "{v}"\n' for k, v in pairs.items())
  out, n = re.subn(r"^env:[ \t]*\n", lambda m: m.group() + lines, text, count=1, flags=re.M)
  if not n:
    raise ValueError("no env: block")
  return out


if __name__ == "__main__":
  path, args = sys.argv[1], sys.argv[2:]
  with open(path, encoding="utf-8") as f:
    new = with_env(f.read(), dict(a.split("=", 1) for a in args))
  with open(path, "w", encoding="utf-8") as f:
    f.write(new)
