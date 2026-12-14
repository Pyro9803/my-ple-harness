"""One role's tool-calling loop on the OpenAI Chat Completions API."""

import asyncio
import contextlib
import json
import os
import re
import time

import openai

from .events import Events, clip
from ..context.prompts import HANDOVER_FILE
from .symptoms import Symptoms

MODEL = os.environ.get("MODEL_NAME", "")
MAX_EFFORT_MODELS = ("claude", "glm", "gpt-6", "deepseek-v4")
EFFORT = os.environ.get("REASONING_EFFORT") or (
    "max" if any(m in MODEL.lower() for m in MAX_EFFORT_MODELS) else "high")
MAX_OUTPUT_TOKENS = int(os.environ.get("MAX_OUTPUT_TOKENS", "32000"))
# after a reply that reasoned through the whole output cap and said nothing (13 such replies, 416k of 632k output
# tokens, left a builder with nothing on disk in pleh-20261207-144001); no xhigh: not every provider takes it
LOWER_EFFORT = {"max": "high", "xhigh": "high", "high": "medium", "medium": "low"}
# past this prompt size a step saves its state to the notes and hands over to
# a fresh conversation: cheaper turns, and no context overflow
HANDOVER_TOKENS = int(os.environ.get("HANDOVER_TOKENS", "250000"))
WRAP_UP_SEC = 240  # longest a wrap-up call may take
SAFETY_SEC = 20  # every call ends this long before the task deadline
RETRY_WAITS = (5, 15, 30, 60, 120, 300)  # ~9 min: rides out a per-minute quota storm
MAX_NUDGES = 3
# in the serve container, not the task container: scripts/dashboard.py reads it live with docker exec
USAGE_FILE = os.environ.get("USAGE_FILE", "/tmp/pleh-usage.json")
CUT_KEEP = 1000
MAX_IMAGES = 8  # the newest images stay in the conversation: each is resent with every call
CACHE_MARK = "claude" in MODEL.lower()
CONTEXT_FULL = re.compile(
    r"context.?(length|window)|prompt is too long|maximum prompt length"
    r"|exceed[^.]{0,40}(token|context)", re.I)
# a refusal of the output limit itself ('max_completion_tokens exceeds maximum of 16384 tokens'), not of prompt + output
OUTPUT_LIMIT = re.compile(r"^(?!.*(?:context|prompt|input|messages)).*max_?(?:completion_?|output_?)?tokens", re.I | re.S)
GAVE_UP = re.compile(
    r"\b(?:I|we)\s+(?:cannot|can't|can not|am unable to|are unable to|do not have|don't have|have no)\s+"
    r"(?:\w+\s+){0,2}?(?:access|read|open|proceed|complete|generate|produce|perform|fulfil|fulfill)\b", re.I)
FAILED_TOOL = re.compile(r"error\b|exit code (?!0\b)")

WRAP_UP = {"role": "user", "content": "Time or budget for this step is up. Do not"
           " call tools. Reply now with your answer."}
LOST = ("Your last reply used the whole output limit before it said or did anything, so it was lost. Take a smaller"
        " step: one tool call now; write a long file in parts or generate it with a short script.")
HANDOVER = {"role": "user", "content": "This conversation is getting long. Write"
            " everything the next step needs to carry on (state, decisions, what is"
            f" left to do, the build script path) into {HANDOVER_FILE} now (overwrite"
            " it; leave the notes file as it is), then reply with a short summary."}

# The evaluator sets OPENAI_BASE_URL and OPENAI_API_KEY. Healthy calls took under
# 90 s (p99) in dev runs while stalled ones hung the full 30 minutes with no byte,
# so a call gives up sooner (a max-effort answer gets longer) and run() retries it
# with a log line instead of the SDK retrying silently.
CALL_TIMEOUT_SEC = int(os.environ.get("CALL_TIMEOUT_SEC", "1200" if EFFORT == "max" else "600"))
_client = None


def client():
  global _client
  if _client is None:
    _client = openai.AsyncOpenAI(max_retries=0, timeout=CALL_TIMEOUT_SEC)
  return _client


def write_usage(b):
  """Saves running spend and tokens for the live dashboard (the evaluator stores logs only at the end)."""
  with contextlib.suppress(OSError):
    with open(USAGE_FILE + ".tmp", "w") as f:
      json.dump({"usd": b.spent, "calls": b.calls, **b.tokens}, f)
    os.replace(USAGE_FILE + ".tmp", USAGE_FILE)


def marked(messages):
  """For Claude, mark the system prompt and newest message for prompt caching."""
  if not CACHE_MARK:
    return messages
  out = list(messages)
  for i in {0, len(out) - 1}:
    m, content = out[i], out[i].get("content")
    if isinstance(content, str) and content:  # as in ple/docs/models.md
      out[i] = {**m, "content": [{"type": "text", "text": content,
                                  "cache_control": {"type": "ephemeral"}}]}
  return out


def shorten(messages):
  """Cuts the older half of long tool results; returns whether anything changed."""
  long = [n for n, m in enumerate(messages)
          if m["role"] == "tool" and len(m["content"]) > 2 * CUT_KEEP]
  for n in long[:max(1, len(long) // 2)] if long else []:
    messages[n]["content"] = (messages[n]["content"][:CUT_KEEP]
                              + "\n[... cut to save context; run the tool again if needed]")
  return bool(long)


def prune_images(messages, keep=MAX_IMAGES, note="[image dropped to save context; read_file it again if needed]"):
  """Replaces all but the newest `keep` images with `note`; returns how many it replaced."""
  seen = dropped = 0
  for m in reversed(messages):
    parts = m.get("content")
    for i in reversed(range(len(parts))) if isinstance(parts, list) else ():
      if parts[i].get("type") == "image_url":
        seen += 1
        if seen > keep:
          parts[i], dropped = {"type": "text", "text": note}, dropped + 1
  return dropped


def limit_headers(exc):
  """What a refused call's response says about why: retry-after, rate-limit and request-id headers.

  'Overloaded' with a 429 reads the same for a provider out of capacity and for this key over its own limit; the
  headers tell them apart (pleh-20261208-154220: six 429s in a row while another run shared the proxy)."""
  try:
    headers = exc.response.headers
    return {k.lower(): str(v)[:120] for k, v in headers.items()
            if re.search(r"retry-after|ratelimit|rate-limit|request-id|x-should-retry", k, re.I)}
  except Exception:  # an error with no HTTP response (a dropped connection)
    return {}


class Ctx:
  """What every role shares in one task."""

  def __init__(self, session, budget, toolbox):
    self.session, self.budget, self.toolbox = session, budget, toolbox
    self.event = Events(session, budget)  # the trace: see pleh/loop/events.py
    self.symptom = Symptoms(session.log, self.event)
    self.effort = EFFORT  # lowered for the rest of the task by a reply lost to reasoning
    self.max_out = MAX_OUTPUT_TOKENS  # halved when the provider refuses it by name (400)
    self.out_cap = 0  # the largest output a cut reply reached: the provider's real cap when under max_out


async def run(ctx, messages, until, final=False, handover=False, past_soft_cap=False, spend_until=None,
              checkpoint=None):
  """Runs the loop until the model answers without a tool call.

  `until` is the seconds-left threshold at which this step wraps up. Only a
  step that can resume from the notes (`handover`) is asked to hand over when
  its prompt grows past HANDOVER_TOKENS. `spend_until` (USD) also wraps it up. `checkpoint`
  (left_at, spent_at, check) fires once, when seconds left fall under left_at or spend reaches spent_at:
  the text `await check()` returns, if any, is added as a user message in the same conversation. Returns
  (text, reason) with reason one of 'done', 'wrap_up', 'handover', 'broke'.
  """
  s, b, tools = ctx.session, ctx.budget, ctx.toolbox.functions()
  nudges, head, waits, reason = 0, "", iter(RETRY_WAITS), "done"
  last_err, same_err, last_fail, fails = "", 0, "", 0
  while True:
    if b.money_hard():
      await s.log("money cap reached: step stops")
      return head, "wrap_up"
    left = b.left()
    wrap_up = ((left is not None and left < until) or (b.money_soft() and not past_soft_cap)
               or (spend_until is not None and b.spent >= spend_until))
    if checkpoint and not wrap_up:
      left_at, spent_at, check = checkpoint
      if (left_at is not None and left is not None and left < left_at) or (
          spent_at is not None and b.spent >= spent_at):
        checkpoint = None
        if note := await check():
          messages.append({"role": "user", "content": note})
          await s.log(f"checkpoint: {note[:120]}")
    if wrap_up and messages[-1].get("content") != WRAP_UP["content"]:
      messages.append(dict(WRAP_UP))
      reason = "wrap_up"
    if left is None:
      timeout = None
    elif wrap_up:
      timeout = max(min(WRAP_UP_SEC, left - SAFETY_SEC), 1)
    else:
      timeout = max(left - until, min(WRAP_UP_SEC, left - SAFETY_SEC), 1)  # don't kill a call near a step's end
    prune_images(messages)
    req = dict(model=MODEL, messages=marked(messages), tools=tools,
               tool_choice="none" if wrap_up else "auto",
               max_completion_tokens=ctx.max_out)
    if ctx.effort.lower() not in ("none", "off"):
      req["reasoning_effort"] = ctx.effort
    began = time.monotonic()
    try:
      reply = await asyncio.wait_for(client().chat.completions.create(**req), timeout)
    except asyncio.TimeoutError:
      await ctx.event("call_failed", seconds=round(time.monotonic() - began, 1), error="timed out", wrap_up=wrap_up)
      if wrap_up:
        return head, reason
      await s.log(f"model call timed out after {timeout:.0f} s; again")
      continue
    except openai.APIError as exc:
      status = getattr(exc, "status_code", None)
      await ctx.event("call_failed", seconds=round(time.monotonic() - began, 1), status=status,
                      error=str(exc)[:300], wrap_up=wrap_up, headers=limit_headers(exc))
      if status in (400, 413, 422) and CONTEXT_FULL.search(str(exc)) and not OUTPUT_LIMIT.search(str(exc)):
        if shorten(messages):
          await s.log("context full: cut old tool results")
          continue
        await ctx.symptom("context_full", "nothing left to cut")
        # a fresh conversation from the notes helps only once this one has grown past them, else it loops
        out = "handover" if handover and any(m["role"] == "tool" for m in messages) else "wrap_up"
        await s.log(f"step ends ({out}): context full, nothing left to cut")
        await ctx.event("step_end", reason=out, why="context full")
        return head, out
      # a provider that refuses a parameter by name 400s every call the same way: retry without it, do not break
      # (interrogate-20261212 F4: 'invalid parameter: reasoning_effort' killed each phase at its first call)
      if status in (400, 422) and re.search(r"reasoning[._ -]?effort", str(exc), re.I) and (
          ctx.effort.lower() not in ("none", "off")):
        await s.log(f"model refused reasoning_effort={ctx.effort}; dropping it: {str(exc)[:200]}")
        ctx.effort = "none"
        continue
      if status in (400, 422) and re.search(r"max_?(?:completion_?|output_?)?tokens", str(exc), re.I) and ctx.max_out > 4000:
        ctx.max_out //= 2
        await s.log(f"model refused the output limit; retrying with max_completion_tokens={ctx.max_out}")
        continue
      if status == 400 and prune_images(messages, 0, "[image not shown: this model takes no images]"):
        ctx.toolbox.images = False
        await s.log(f"model refused images; text only from now on: {str(exc)[:200]}")
        continue
      err = str(exc)[:200]
      same_err, last_err = (same_err + 1 if err == last_err else 1), err
      if same_err == 3:
        await ctx.symptom("model_error_loop", err)
      wait = next(waits, None)
      if wait is None or not (status is None or status in (408, 409, 429) or status >= 500):
        await s.log(f"model call failed for good: {str(exc)[:300]}")
        await ctx.symptom("model_broken", err)
        return head, "broke"
      if left is not None:
        wait = max(min(wait, left - SAFETY_SEC), 1)
      await s.log(f"model call failed ({str(exc)[:200]}); again in {wait:.0f} s")
      await asyncio.sleep(wait)
      continue
    prompt_tokens = 0
    if reply.usage:
      details = getattr(reply.usage, "prompt_tokens_details", None)
      cached = getattr(details, "cached_tokens", 0) or 0
      prompt_tokens = reply.usage.prompt_tokens
      b.add(prompt_tokens, reply.usage.completion_tokens, cached)
      write_usage(b)
      await s.usage(MODEL, prompt_tokens, reply.usage.completion_tokens, cached)
      if b.calls % 10 == 0:  # live spend for scripts/dashboard.py
        await s.log(f"cost: {b.summary()}")
    if not reply.choices:  # a well-formed HTTP reply with no choice crashed the run (interrogate-20261212 F2)
      await ctx.event("call_failed", seconds=round(time.monotonic() - began, 1), error="reply has no choices",
                      wrap_up=wrap_up)
      wait = next(waits, None)
      if wait is None:
        await ctx.symptom("model_broken", "reply has no choices")
        return head, "broke"
      if left is not None:
        wait = max(min(wait, left - SAFETY_SEC), 1)
      await s.log(f"reply has no choices; again in {wait:.0f} s")
      await asyncio.sleep(wait)
      continue
    waits, last_err = iter(RETRY_WAITS), ""
    message = reply.choices[0].message
    cut = reply.choices[0].finish_reason == "length"
    out = reply.usage.completion_tokens if reply.usage else ctx.max_out
    # a provider may cap output under max_completion_tokens (deepseek flash cuts at 16k against 32k asked,
    # interrogate-20261212 F1): a cut at the requested cap or at the largest cut seen so far is the cap, not a
    # full context window. The first cut under the requested cap still reads as context full: one shorten, then
    # the repeat at the same size lands in the reply_cut branch
    at_cap = cut and (out >= 0.9 * ctx.max_out or (ctx.out_cap and out >= 0.9 * ctx.out_cap))
    if cut:
      ctx.out_cap = max(ctx.out_cap, out)
    if cut and not at_cap:  # cut well before any known cap: the context window is full
      await ctx.symptom("context_full", f"{prompt_tokens} prompt tokens, cut after {out} output tokens")
      if shorten(messages):  # asking it to continue would only add to the context
        await s.log("context full: cut old tool results")
        continue
    elif cut:
      await ctx.symptom("reply_cut", f"{out} output tokens")
      if not message.content and not message.tool_calls and ctx.effort in LOWER_EFFORT:
        await s.log(f"reasoning effort {ctx.effort} -> {LOWER_EFFORT[ctx.effort]} for the rest of the task")
        ctx.effort = LOWER_EFFORT[ctx.effort]
    text = head + (message.content or "")
    if final and text:
      s.final_message = text
    # sent back as returned: Gemini refuses a tool call without its thought signature
    turn = message.model_dump(exclude_none=True)
    usage = reply.usage
    await ctx.event(
        "call", seconds=round(time.monotonic() - began, 1), prompt_tokens=prompt_tokens,
        output_tokens=usage.completion_tokens if usage else None,
        cached_tokens=(getattr(getattr(usage, "prompt_tokens_details", None), "cached_tokens", 0) or 0) if usage
        else None, finish=reply.choices[0].finish_reason, wrap_up=wrap_up, effort=ctx.effort,
        tools=[c["function"]["name"] for c in turn.get("tool_calls", [])], text=clip(message.content))
    if wrap_up or not message.tool_calls:
      turn.pop("tool_calls", None)
      if message.content:
        messages.append(turn)
      if wrap_up or (message.content and not cut) or nudges == MAX_NUDGES:
        await s.log(f"step ends ({reason}): {' '.join(text.split())[:400] or '(no text)'}")
        await ctx.event("step_end", reason=reason, chars=len(text))
        if m := GAVE_UP.search(text):
          await ctx.symptom("gave_up", text[max(0, m.start() - 80):m.end() + 120])
        return text, reason
      nudges, head = nudges + 1, text
      nudge = "Your reply was cut off; continue where it stopped." if cut else "Continue, and finish with your answer."
      messages.append({"role": "user", "content": LOST if cut and not message.content else nudge})
      continue
    nudges, head = 0, ""
    messages.append(turn)
    for call in turn["tool_calls"]:
      # 'arguments: null' vanishes in model_dump(exclude_none=True) and crashed the run (interrogate-20261212 F2)
      call["function"].setdefault("arguments", "{}")
      await s.log(f"{call['function'].get('name')} {call['function']['arguments'][:200]}")
      content = await ctx.toolbox.run(call["function"])
      messages.append({"role": "tool", "tool_call_id": call["id"], "content": content})
      name = call["function"]["name"]
      if name == "read_file" and content.count("\ufffd") * 20 > len(content):
        await ctx.symptom("unreadable_file", call["function"]["arguments"][:200])
      if FAILED_TOOL.match(content):
        fails, last_fail = (fails + 1 if content == last_fail else 1), content
        if fails == 3:
          await ctx.symptom("tool_error_loop", f"{name}: {content[:200]}")
      else:
        fails, last_fail = 0, ""
    note = []
    if left is not None:
      note.append(f"{max(0, int((b.left() - until) // 60))} minutes left for this step")
    if b.cap:
      note.append(f"${b.spent:.2f} of ${b.cap:.2f} spent")
    if note:
      messages[-1]["content"] += f"\n[{'; '.join(note)}]"
    if shown := ctx.toolbox.shown:  # a user turn, after every tool result: tool messages must follow their call
      messages.append({"role": "user", "content": [
          {"type": "text", "text": "Images read with read_file, in order: " + ", ".join(p for p, _ in shown)}] + [
          {"type": "image_url", "image_url": {"url": url}} for _, url in shown]})
      ctx.toolbox.shown = []
    if handover and prompt_tokens > HANDOVER_TOKENS and reason != "handover":
      messages.append(dict(HANDOVER))
      reason = "handover"
