"""Time and money accounting for one task. Pure logic, no I/O."""

import os
import time
from urllib.parse import urlparse

# USD per 1M tokens: (uncached input, cached input, output incl. thinking).
# Vertex AI rates (gemini-3.8-flash uses introductory rate through 2026-12-31).
PRICES = {
    "gemini-3.8-flash": (0.75, 0.075, 3.75),
    "gemini-3.1-pro": (1.25, 0.3125, 10.00),
    "gemini-4-hydrogen": (1.50, 0.075, 7.50),
    "gemini-2.5-flash-lite": (0.10, 0.01, 0.40),
    "gemma-4-26b": (0.15, 0.015, 0.60),
    "gpt-oss-120b": (0.09, 0.09, 0.36),
    "deepseek-v4.1-flash": (0.15, 0.003, 0.60),
    "glm-5.3": (1.40, 0.26, 4.40),  # OpenCode Go list price
    "hy4-flash": (0.07, 0.003, 0.281),
}
# unknown model: assume a pro-tier price. Locality, not the name, makes a model free (`local=`).
FALLBACK_PRICE = (1.25, 0.3125, 10.00)
LOCAL_HOSTS = frozenset({"localhost", "127.0.0.1", "::1", "host.docker.internal"})


def is_local_url(url):
  """True for a local model server URL or host:port (excluding the paid :4000 proxy)."""
  if not url:
    return False
  raw = str(url).strip()
  parsed = urlparse(raw if "://" in raw else f"http://{raw}")
  host = (parsed.hostname or "").lower()
  if not host:
    return False
  if not (host in LOCAL_HOSTS or host.startswith(("172.17.", "192.168.", "10."))):
    return False
  return parsed.port != 4000


def has_listed_price(model):
  """A model with a PRICES entry is a paid API, even when reached through a local proxy URL."""
  name = (model or "").lower().split("/", 1)[-1]
  return any(name.startswith(key) for key in PRICES)


def is_unmetered_local_model(local=None, model=None):
  if local is not None:
    return bool(local)
  if has_listed_price(model):
    return False
  if os.environ.get("MODEL_METERED") == "1":
    return False
  return is_local_url(os.environ.get("OPENAI_BASE_URL", ""))


def free_run(model_base_url, env, model=None):
  """Whether a finished dev run's model was free: served on this machine, no PRICES entry, not MODEL_METERED=1."""
  return ((env or {}).get("MODEL_METERED") != "1"
          and not has_listed_price(model)
          and is_local_url(model_base_url or ""))


def price_of(model, local=False):
  if local:
    return (0.0, 0.0, 0.0)
  name = model.lower().split("/", 1)[-1]
  for key, price in PRICES.items():
    if name.startswith(key):
      return price
  return FALLBACK_PRICE


def cost_usd(model, prompt_tokens, completion_tokens, cached_tokens, local=False):
  p_in, p_cache, p_out = price_of(model, local=local)
  uncached = max(prompt_tokens - cached_tokens, 0)
  return (uncached * p_in + cached_tokens * p_cache + completion_tokens * p_out) / 1e6


class Budget:
  """Tracks spend against an optional USD cap and time against the deadline.

  `deadline` is a `time.monotonic()` value or None (no time limit). `cap_usd`
  of None or <= 0 means no money cap (the contest setting).
  """

  # past this share of the cap, the harness stops working and only finishes
  SOFT_CAP = 0.85

  def __init__(self, model, deadline, cap_usd=None, clock=time.monotonic, local=None):
    self.model, self.deadline, self.clock = model, deadline, clock
    self.cap = cap_usd if cap_usd and cap_usd > 0 else None
    self.local = is_unmetered_local_model(local, model)
    self.start = clock()
    self.total = None if deadline is None else deadline - self.start
    self.spent = 0.0
    self.calls = 0
    self.tokens = {"input": 0, "cached": 0, "output": 0}

  def add(self, prompt_tokens, completion_tokens, cached_tokens):
    self.calls += 1
    self.tokens["input"] += prompt_tokens
    self.tokens["cached"] += cached_tokens
    self.tokens["output"] += completion_tokens
    self.spent += cost_usd(self.model, prompt_tokens, completion_tokens, cached_tokens, local=self.local)

  def left(self):
    """Seconds left, or None without a deadline."""
    return None if self.deadline is None else self.deadline - self.clock()

  def share_left(self):
    """Fraction of total time left (1.0 without a deadline)."""
    return 1.0 if self.total is None else max(self.left(), 0.0) / self.total

  def at(self, share):
    """Seconds-left threshold at which `share` of the total time remains."""
    return 0.0 if self.total is None else self.total * share

  def money_soft(self):
    return self.cap is not None and self.spent >= self.cap * self.SOFT_CAP

  def money_hard(self):
    return self.cap is not None and self.spent >= self.cap

  def summary(self):
    t = self.tokens
    cap = f" of ${self.cap:.2f}" if self.cap else ""
    return (f"spent ${self.spent:.3f}{cap}; tokens in {t['input']:,}"
            f" (cached {t['cached']:,}), out {t['output']:,};"
            f" {self.clock() - self.start:.0f} s elapsed")
