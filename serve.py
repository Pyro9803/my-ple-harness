"""Entrypoint: serves the PLE harness in pleh/ over the taskbridge protocol."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import taskbridge  # noqa: E402
from pleh.phases.orchestrator import solve  # noqa: E402

if __name__ == "__main__":
  taskbridge.run(solve)
