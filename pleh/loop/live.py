"""The evaluator returns its task log only after a trial finishes."""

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
    # a trace event (pleh/loop/events.py) whole: cut at 2000 characters its JSON would not parse, and an audit's is longer
    await self.emit("log", text=clip(text, 20_000 if str(text).startswith("EVENT ") else 2000))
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

  async def write_file(self, path, content, append=False):
    # telemetry never raises: taskbridge rejects bad content with a TaskError the model sees
    size = len(content.encode("utf-8")) if isinstance(content, str) else (
        len(content) if isinstance(content, (bytes, bytearray)) else None)
    self._seq += 1
    op = self._seq
    await self.emit("write_start", op=op, path=path, bytes=size)
    try:
      result = await self._session.write_file(path, content, append=append)
    except Exception as exc:
      await self.emit("write_end", op=op, path=path, error=f"{type(exc).__name__}: {clip(exc, 300)}")
      raise
    await self.emit("write_end", op=op, path=path, bytes=size)
    return result
