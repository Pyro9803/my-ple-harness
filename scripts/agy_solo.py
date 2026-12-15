#!/usr/bin/env python3
"""Runs one task with Google's own Antigravity CLI (`agy`, headless) and no pleh: is a low score the model or the harness?

  python3 scripts/agy_solo.py --image <task env image> --instruction <file> --out <new folder>
      [--model gemini-4-neon-high] [--minutes 120] [--stages solve,check,fix]

The stages and their texts are those of agy-entry (stages.py, selfcheck.py); the files are saved after each stage as
work_<stage>.tar.gz, so one run measures what every stage adds. agy's own system prompt stays, which the entry replaces.

agy runs here, signed in, in an empty folder, with its own tools denied. It works only through the two tools of the MCP
server below (`serve`), which act inside an offline copy of the task's container: it reaches neither the network of the
task, nor this machine's files, the graders among them, and no credential enters the container. Writes <out>/
{stream.jsonl,stderr.txt,tools.jsonl,result.json,work_<stage>.tar.gz,final_<stage>.md,findings_<stage>.txt}. Antigravity's terms allow headless runs and forbid using
it as a raw model API, so do not turn this into a proxy for pleh.
"""

import argparse
import base64
import glob
import json
import os
import shlex
import shutil
import subprocess
import sys
import time
import uuid

ENTRY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "agy-entry")
sys.path.insert(0, ENTRY)
import stages  # noqa: E402

MAX_OUT = 30_000
TOOLS = [
    {"name": "bash", "description": "Run a bash command in the task's Linux container and return its output. Every file"
     " of the task is there. State other than files does not persist between calls.",
     "inputSchema": {"type": "object", "required": ["command"], "properties": {
         "command": {"type": "string"}, "timeout_sec": {"type": "integer", "description": "default 120, at most 900"}}}},
    {"name": "view_image", "description": "Look at a PNG or JPEG file of the task's container (render a PDF page first).",
     "inputSchema": {"type": "object", "required": ["path"], "properties": {"path": {"type": "string"}}}},
]
PROMPT = """You solve the task below alone and to the end, in one go: nobody answers questions. All of its files are in a \
separate Linux container without internet access, which you reach only with the tools of the MCP server `box`: `bash` and \
`view_image`. Your own file, terminal and web tools are switched off; do not try them. Paths in the task are paths in that \
container, whose working folder is {workdir}. 

{rules}

{task}
"""


def call(box, workdir, name, args):
  if name == "view_image":
    path = args["path"]
    r = subprocess.run(["docker", "exec", "-w", workdir, box, "cat", "--", path], capture_output=True, timeout=60)
    kind = "image/png" if r.stdout[:4] == b"\x89PNG" else "image/jpeg" if r.stdout[:2] == b"\xff\xd8" else None
    if r.returncode or not kind:
      raise ValueError(r.stderr.decode("utf-8", "replace")[:300] or "not a PNG or JPEG file")
    return [{"type": "image", "data": base64.b64encode(r.stdout).decode(), "mimeType": kind}]
  limit = max(1, min(int(args.get("timeout_sec") or 120), 900))
  r = subprocess.run(["docker", "exec", "-w", workdir, box, "timeout", "-k", "5", str(limit), "bash", "-c",
                      args["command"]], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                     timeout=limit + 60)
  out = r.stdout.decode("utf-8", "replace")
  if len(out) > MAX_OUT:
    out = f"{out[:MAX_OUT // 2]}\n[... {len(out) - MAX_OUT} characters left out ...]\n{out[-MAX_OUT // 2:]}"
  return [{"type": "text", "text": f"{out}\n[exit code {r.returncode}]"}]


def serve(box, workdir, log):
  """A stdio MCP server: one JSON-RPC message per line."""
  for line in sys.stdin:
    try:
      m = json.loads(line)
    except ValueError:
      continue
    if "id" not in m or "method" not in m:
      continue
    reply = {"jsonrpc": "2.0", "id": m["id"]}
    if m["method"] == "initialize":
      reply["result"] = {"protocolVersion": m["params"].get("protocolVersion", "2025-06-18"),
                         "capabilities": {"tools": {}}, "serverInfo": {"name": "box", "version": "1"}}
    elif m["method"] == "tools/list":
      reply["result"] = {"tools": TOOLS}
    elif m["method"] == "ping":
      reply["result"] = {}
    elif m["method"] == "tools/call":
      start, p = time.time(), m["params"]
      try:
        reply["result"] = {"content": call(box, workdir, p["name"], p.get("arguments") or {})}
      except Exception as e:
        reply["result"] = {"content": [{"type": "text", "text": f"{type(e).__name__}: {e}"}], "isError": True}
      with open(log, "a", encoding="utf-8") as f:
        f.write(json.dumps({"t": round(start), "sec": round(time.time() - start, 1), "tool": p.get("name"),
                            "args": p.get("arguments"), "out": str(reply["result"]["content"][0].get("text"))[:1500]}) + "\n")
    else:
      reply["error"] = {"code": -32601, "message": "unknown method"}
    sys.stdout.write(json.dumps(reply) + "\n")
    sys.stdout.flush()


def gate():
  """A PreToolUse hook: only the box and agy's own bookkeeping run. Permission rules do not cover its web search."""
  name = json.load(sys.stdin)["toolCall"]["name"]
  ok = name in ("call_mcp_tool", "mcp_tool", "finish", "wait", "wait_5_seconds")
  print(json.dumps({"decision": "allow"} if ok else {"decision": "deny", "reason": f"{name} is switched off; use box"}))


def foreign_tools(stream):
  """Tools other than the box that finished anyway, so that a leak shows in the result."""
  found = {}
  with open(stream, encoding="utf-8", errors="replace") as f:
    for line in f:
      try:
        s = json.loads(line).get("step_update") or {}
      except ValueError:
        continue
      if s.get("step_type") == "tool" and s.get("state") == "DONE" and s.get("tool_name") != "call_mcp_tool":
        found[s["tool_name"]] = found.get(s["tool_name"], 0) + 1
  return found


def last_run(stream, offset):
  """(conversation id, error, final text) of the agy run that began at the offset of the stream file."""
  conversation = error = text = None
  with open(stream, encoding="utf-8", errors="replace") as f:
    f.seek(offset)
    for line in f:
      try:
        event = json.loads(line)
      except ValueError:
        continue
      if event.get("event") == "init":
        conversation = event.get("conversation_id")
      elif event.get("event") == "result":
        error, text = event["result"].get("error"), event["result"].get("response")
  return conversation, error, text


def output(box, workdir, command):
  r = subprocess.run(["docker", "exec", "-w", workdir, box, "timeout", "300", "bash", "-c", command], capture_output=True, text=True)
  return r.stdout.strip()[:12_000] if r.returncode == 0 else stages.NO_SCRIPT


def restore(box, run):
  """Puts the files an earlier run's solve stage left into the new box, as old as they were; returns that conversation's id."""
  with open(os.path.join(run, "work_solve.tar.gz"), "rb") as f:
    subprocess.run(["docker", "exec", "-i", box, "tar", "-xzpf", "-", "-C", "/"], stdin=f, check=True)
  # the marker must be older than every restored file; clauses.py of a v6 run goes
  subprocess.run(["docker", "exec", box, "sh", "-c", f"rm -f {stages.BOX}/clauses.py && touch -d @$(($(stat -c %Y {stages.BOX}/start) - 1)) /.agy_start"],
                 check=True)
  return solve_conversation(os.path.join(run, "stream.jsonl"))


def reused(run):
  """Why the solve conversation of `run` is no longer at the end of its solve stage, or None.

  agy cannot branch a conversation: resuming it continues after every turn it already has. A check resumed there,
  on the files the solve left, would see turns those files never received (round 7 read round 6's lost check edits).
  """
  stream = os.path.join(run, "stream.jsonl")
  talk = solve_conversation(stream)
  with open(stream, encoding="utf-8", errors="replace") as f:
    turns = sum(1 for line in f if talk in line and '"init"' in line and json.loads(line).get("event") == "init")
  if turns > 1:
    return f"conversation {talk} has {turns} turns in {run}; a later stage of that run went on in it"
  runs = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(run))))
  for pattern in ("*/*/run/stream.jsonl", "*/*/stream.jsonl"):
    for other in glob.glob(os.path.join(runs, pattern)):
      if os.path.abspath(other) != os.path.abspath(stream):
        with open(other, encoding="utf-8", errors="replace") as f:
          if talk in f.read():
            return f"conversation {talk} was already resumed by {os.path.dirname(other)}"
  return None


def solve_conversation(stream):
  with open(stream, encoding="utf-8", errors="replace") as f:
    return next(json.loads(line)["conversation_id"] for line in f if '"init"' in line and json.loads(line).get("event") == "init")


def save_work(box, path):
  with open(path, "wb") as f:
    f.write(subprocess.run(["docker", "exec", box, "bash", "-c",
                            "cd / && find . -xdev -newer /.agy_start -type f -size -50M -print0 | tar -czf - --null -T -"], capture_output=True).stdout)


def main():
  p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
  for flag in ("--image", "--instruction", "--out"):
    p.add_argument(flag, required=True)
  p.add_argument("--model", default="gemini-4-neon-high")
  p.add_argument("--workdir", default="/workspace")
  p.add_argument("--minutes", type=int, default=120)
  p.add_argument("--stages", default="solve,check,fix", help="the check also needs enough time left")
  p.add_argument("--after-solve", metavar="RUN", help="take the files and the conversation of this finished run's solve stage, and run only the check; refused unless that run stopped after solve and no run resumed it yet")
  a = p.parse_args()
  if a.after_solve and (why := reused(a.after_solve)):
    sys.exit(f"--after-solve refused: {why}. Run solve alone (--stages solve), then the check on that run, once.")
  out, box = os.path.abspath(a.out), f"agy-solo-{uuid.uuid4().hex[:10]}"
  cwd = os.path.join(out, "empty")
  os.makedirs(out)
  if a.after_solve:  # agy reads the tools of a resumed conversation from the folder it began in: lend that folder this run's, then put its own back
    cwd = os.path.join(os.path.abspath(a.after_solve), "empty")
    os.rename(os.path.join(cwd, ".agents"), os.path.join(cwd, ".agents.first"))
  os.makedirs(os.path.join(cwd, ".agents"))
  with open(a.instruction, encoding="utf-8") as f:
    task = f.read()
  intro = PROMPT.format(workdir=a.workdir, rules=stages.RULES.format(minutes=a.minutes), task="{task}")
  with open(os.path.join(cwd, ".agents", "mcp_config.json"), "w", encoding="utf-8") as f:
    json.dump({"mcpServers": {"box": {"command": sys.executable, "timeoutSeconds": 1000, "args": [
        os.path.abspath(__file__), "serve", box, a.workdir, os.path.join(out, "tools.jsonl")]}}}, f)
  with open(os.path.join(cwd, ".agents", "hooks.json"), "w", encoding="utf-8") as f:
    json.dump({"gate": {"PreToolUse": [{"matcher": "*", "hooks": [
        {"command": shlex.join([sys.executable, os.path.abspath(__file__), "gate"])}]}]}}, f)
  settings = {"permissions": {"allow": ["mcp(box/*)"], "deny": [
      f"{t}(*)" for t in ("command", "read_file", "write_file", "read_url", "execute_url", "download_url")]}}
  subprocess.run(["docker", "run", "-d", "--rm", "--network", "none", "--name", box, "--entrypoint", "sleep", a.image,
                  str(a.minutes * 60 + 1800)], check=True, stdout=subprocess.DEVNULL)
  subprocess.run(["docker", "exec", box, "touch", "/.agy_start"], check=True)
  talk, stage, wanted, before = None, "solve", a.stages.split(","), {}
  if a.after_solve:
    talk, stage, wanted, before = restore(box, a.after_solve), "check", ["check"], {"solve": 0}
    save_work(box, os.path.join(out, "work_solve.tar.gz"))  # graded again: it must score what the first run's solve scored
    shutil.copy(os.path.join(a.after_solve, "final_solve.md"), out)
  else:
    subprocess.run(["docker", "exec", box, "mkdir", "-p", stages.BOX], check=True)
    for name, data in (*((n, open(os.path.join(ENTRY, n), "rb").read()) for n in stages.SCRIPTS), ("task.md", task.encode()), ("start", b"")):
      subprocess.run(["docker", "exec", "-i", box, "sh", "-c", f"cat > {stages.BOX}/{name}"], input=data, check=True)
  start, stream, done, error, code = time.time(), os.path.join(out, "stream.jsonl"), before, None, None

  def agy(text, *flags):
    left = a.minutes * 60 - (time.time() - start)
    offset = os.path.getsize(stream) if os.path.exists(stream) else 0
    with open(stream, "ab") as so, open(os.path.join(out, "stderr.txt"), "ab") as se:
      code = subprocess.run([os.path.expanduser("~/.local/bin/agy"), "--model", a.model, *flags,
                             "--settings", json.dumps(settings), "--output-format", "stream-json",
                             "--print-timeout", f"{int(left // 60)}m", "--input-format", "stream-json", "--print="],
                            input=(json.dumps({"event": "user", "message": {"role": "user", "content": text}}) + "\n").encode(),
                            cwd=cwd, stdout=so, stderr=se, timeout=left + 300).returncode
    return code, *last_run(stream, offset)
  try:
    while stage in wanted:
      found = output(box, a.workdir, stages.FINDINGS) if done else ""
      with open(os.path.join(out, f"findings_{stage}.txt"), "w", encoding="utf-8") as f:
        f.write(found)
      if stage != "solve":
        if not (said := stages.prompt(stage, found)):
          break
        code, _, error, text = agy(said, "--conversation", talk)
      else:
        code, talk, error, text = agy(intro.replace("{task}", task), "--new-project")
      if code or error:
        break
      save_work(box, os.path.join(out, f"work_{stage}.tar.gz"))
      with open(os.path.join(out, f"final_{stage}.md"), "w", encoding="utf-8") as f:
        f.write(text or "")
      done[stage] = round((time.time() - start) / 60, 1)
      stage = stages.following(stage, a.minutes * 60 - (time.time() - start))
  except subprocess.TimeoutExpired:
    code = "killed at the time limit"
  finally:
    save_work(box, os.path.join(out, "work_last.tar.gz"))  # also what a stage cut short left
    subprocess.run(["docker", "rm", "-f", box], stdout=subprocess.DEVNULL)
    if a.after_solve:
      shutil.move(os.path.join(cwd, ".agents"), os.path.join(out, "agents_used"))
      os.rename(os.path.join(cwd, ".agents.first"), os.path.join(cwd, ".agents"))
  result = {"model": a.model, "exit": code, "error": str(error)[:300] if error else None, "minutes": round((time.time() - start) / 60, 1),
            "stages_done_at_min": done, "foreign_tools": foreign_tools(stream)}
  with open(os.path.join(out, "result.json"), "w", encoding="utf-8") as f:
    json.dump(result, f)
  print(json.dumps(result), flush=True)


if __name__ == "__main__":
  if sys.argv[1:2] == ["serve"]:
    serve(*sys.argv[2:5])
  elif sys.argv[1:] == ["gate"]:
    gate()
  else:
    main()
