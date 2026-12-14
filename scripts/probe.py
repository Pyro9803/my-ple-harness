#!/usr/bin/env python3
"""Runs one role, alone, in a fresh offline copy of a task's container: minutes and cents instead of a 2 h round.

  uv run --with-requirements requirements.txt python scripts/probe.py --image <task env image> --instruction <file>
      --role <prompt.md> --out <folder> [--n 3] [--seed state.tar.gz] [--minutes 15] [--usd 0.3]

Starts `--n` independent copies at once. Each writes <out>/<i>/{live.jsonl,reply.md,harness.tgz}. `--seed` is unpacked
at / first (a state saved by scripts/record_round.py). Needs OPENAI_BASE_URL, OPENAI_API_KEY and MODEL_NAME.
"""

import argparse
import asyncio
import json
import os
import shlex
import sys
import time
import uuid

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


async def docker(*args, data=None, timeout=120):
  p = await asyncio.create_subprocess_exec(
      "docker", *args, stdin=asyncio.subprocess.PIPE if data is not None else asyncio.subprocess.DEVNULL,
      stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.STDOUT)
  try:
    out, _ = await asyncio.wait_for(p.communicate(data), timeout)
  except asyncio.TimeoutError:
    p.kill()
    await p.wait()
    return None, b""
  return p.returncode, out


class ContainerSession:
  """The part of taskbridge.Session that a role uses, on a local container."""

  mcp_servers = ()
  final_message = ""

  def __init__(self, name, workdir, instruction, deadline):
    self.name, self.workdir, self.instruction, self.deadline = name, workdir, instruction, deadline

  def time_left(self):
    return self.deadline - time.monotonic()

  async def exec(self, command, timeout_sec=120):
    code, out = await docker("exec", "-w", self.workdir, self.name, "timeout", "-k", "5", str(timeout_sec),
                             "bash", "-c", command, timeout=timeout_sec + 30)
    return {"exit_code": 124 if code is None else code, "output": out.decode("utf-8", "replace"),
            "timed_out": code in (None, 124)}

  async def read_file(self, path):
    import taskbridge
    code, out = await docker("exec", "-w", self.workdir, self.name, "cat", "--", path)
    if code:
      raise taskbridge.TaskError(out.decode("utf-8", "replace")[:300])
    return out

  async def write_file(self, path, content, append=False):
    import taskbridge
    data = content.encode() if isinstance(content, str) else content
    q = shlex.quote(path)
    code, out = await docker("exec", "-i", "-w", self.workdir, self.name, "sh", "-c",
                             f'mkdir -p "$(dirname {q})" && cat {">>" if append else ">"} {q}', data=data)
    if code:
      raise taskbridge.TaskError(out.decode("utf-8", "replace")[:300])
    return len(data)

  async def log(self, text):
    pass

  async def usage(self, *args):
    pass


async def one(i, a, instruction, role):
  from pleh.context import prompts
  from pleh.loop import agent
  from pleh.loop.budget import Budget
  from pleh.loop.live import LiveSession
  from pleh.phases.orchestrator import HELPERS
  from pleh.tools.toolbox import Toolbox

  out, name = os.path.join(a.out, str(i)), f"pleh-probe-{uuid.uuid4().hex[:10]}"
  os.makedirs(out, exist_ok=True)
  code, msg = await docker("run", "-d", "--rm", "--network", "none", "--name", name, "--entrypoint", "sleep",
                           a.image, str(int(a.minutes * 60 + 900)))
  if code:
    raise SystemExit(msg.decode())
  try:
    if a.seed:
      with open(a.seed, "rb") as f:
        await docker("exec", "-i", name, "tar", "-xzf", "-", "-P", "-C", "/", data=f.read())
    s = LiveSession(ContainerSession(name, a.workdir, instruction, time.monotonic() + a.minutes * 60),
                    os.path.join(out, "live.jsonl"))
    for helper in os.listdir(HELPERS):
      if helper.endswith(".py"):
        with open(os.path.join(HELPERS, helper), encoding="utf-8") as f:
          await s.write_file(f"{prompts.BIN}/{helper}", f.read())
    budget = Budget(agent.MODEL, s.deadline, a.usd, local=False)
    ctx = agent.Ctx(s, budget, Toolbox(s))
    msgs = [{"role": "system", "content": role.format(workdir=a.workdir, mcp="")},
            {"role": "user", "content": instruction}]
    text, reason = await agent.run(ctx, msgs, 60)
    with open(os.path.join(out, "reply.md"), "w", encoding="utf-8") as f:
      f.write(text)
    _, data = await docker("exec", name, "tar", "-czf", "-", "-P", prompts.HOME)
    with open(os.path.join(out, "harness.tgz"), "wb") as f:
      f.write(data)
    print(json.dumps({"probe": i, "reason": reason, "usd": round(budget.spent, 3), "calls": budget.calls,
                      "minutes": round((time.monotonic() - budget.start) / 60, 1)}), flush=True)
  finally:
    await docker("rm", "-f", name)


async def main():
  p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
  for flag in ("--image", "--instruction", "--role", "--out"):
    p.add_argument(flag, required=True)
  p.add_argument("--workdir", default="/workspace")
  p.add_argument("--seed")
  p.add_argument("--n", type=int, default=3)
  p.add_argument("--minutes", type=float, default=15)
  p.add_argument("--usd", type=float, default=0.3)
  a = p.parse_args()
  from pleh.context import prompts
  with open(a.instruction, encoding="utf-8") as f:
    instruction = f.read()
  with open(a.role, encoding="utf-8") as f:
    role = prompts.COMMON + "\n\n" + f.read().replace("{HOME}", prompts.HOME)
  for r in await asyncio.gather(*(one(i, a, instruction, role) for i in range(1, a.n + 1)), return_exceptions=True):
    if isinstance(r, BaseException):
      print(f"probe failed: {type(r).__name__}: {r}", flush=True)


if __name__ == "__main__":
  asyncio.run(main())
