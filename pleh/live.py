"""Structured live telemetry for the dashboard.

The evaluator returns its task log only after a trial finishes. During a run,
this wrapper mirrors harness activity into `/tmp/pleh-live.jsonl` in the serve
container. Events carry metadata and clipped output, never file contents.
"""

import asyncio
import contextlib
import datetime as dt
import json
import os
import time

LIVE_FILE = os.environ.get("LIVE_FILE", "/tmp/pleh-live.jsonl")
CLIP = 1200


def clip(text, limit=CLIP):
  text = str(text or "")
  if len(text) <= limit:
    return text
  return text[:limit] + f"...[{len(text) - limit} chars cut]"


class LiveSession:
  """Delegating task session that appends structured events to a JSONL file."""

  def __init__(self, session, path=LIVE_FILE):
    self._session = session
    self._path = path
    self._lock = asyncio.Lock()
    self._seq = 0
    self._started = time.monotonic()
    with contextlib.suppress(OSError):
      with open(path, "w", encoding="utf-8") as f:
        f.write("")

  def __getattr__(self, name):
    return getattr(self._session, name)

  @property
  def final_message(self):
    return self._session.final_message

  @final_message.setter
  def final_message(self, value):
    self._session.final_message = value

  async def emit(self, event, **fields):
    record = {
        "ts": dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds"),
        "elapsed": round(time.monotonic() - self._started, 1),
        "event": event,
        **fields,
    }
    with contextlib.suppress(OSError):
      async with self._lock:
        with open(self._path, "a", encoding="utf-8") as f:
          f.write(json.dumps(record, separators=(",", ":")) + "\n")

  async def log(self, text):
    await self.emit("log", text=clip(text, 2000))
    return await self._session.log(text)

  async def usage(self, model, input_tokens, output_tokens, cached_tokens=0):
    await self.emit(
        "usage", model=model, input=input_tokens, output=output_tokens, cached=cached_tokens)
    return await self._session.usage(model, input_tokens, output_tokens, cached_tokens)

  async def exec(self, command, timeout_sec=120):
    self._seq += 1
    op = self._seq
    await self.emit("exec_start", op=op, command=clip(command, 600), timeout_sec=timeout_sec)
    try:
      result = await self._session.exec(command, timeout_sec=timeout_sec)
    except Exception as exc:
      await self.emit("exec_end", op=op, error=f"{type(exc).__name__}: {clip(exc, 300)}")
      raise
    await self.emit(
        "exec_end", op=op, exit_code=result.get("exit_code"), timed_out=bool(result.get("timed_out")),
        output=clip(result.get("output", ""), 1200))
    return result

  async def read_file(self, path):
    self._seq += 1
    op = self._seq
    await self.emit("read_start", op=op, path=path)
    try:
      data = await self._session.read_file(path)
    except Exception as exc:
      await self.emit("read_end", op=op, path=path, error=f"{type(exc).__name__}: {clip(exc, 300)}")
      raise
    await self.emit("read_end", op=op, path=path, bytes=len(data))
    return data

  async def write_file(self, path, content):
    size = len(content.encode("utf-8")) if isinstance(content, str) else len(content)
    self._seq += 1
    op = self._seq
    await self.emit("write_start", op=op, path=path, bytes=size)
    try:
      result = await self._session.write_file(path, content)
    except Exception as exc:
      await self.emit("write_end", op=op, path=path, error=f"{type(exc).__name__}: {clip(exc, 300)}")
      raise
    await self.emit("write_end", op=op, path=path, bytes=size)
    return result
