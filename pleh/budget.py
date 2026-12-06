"""Time and money accounting for one task. Pure logic, no I/O."""

import time

# USD per 1M tokens: (uncached input, cached input, output incl. thinking).
# Vertex AI rates (gemini-3.8-flash uses introductory rate through 2026-12-31).
PRICES = {
    "gemini-3.8-flash": (0.75, 0.075, 3.75),
    "gemini-3.1-pro": (1.25, 0.3125, 10.00),
    "gemini-4-hydrogen": (1.50, 0.075, 7.50),
    "gemini-2.5-flash-lite": (0.10, 0.01, 0.40),
    "gemma-4-26b": (0.15, 0.015, 0.60),
    "gpt-oss-120b": (0.09, 0.09, 0.36),
    "qwen3": (0.0, 0.0, 0.0),  # served on this machine by scripts/local_model.sh
    "granite4": (0.0, 0.0, 0.0),  # same
}
FALLBACK_PRICE = (1.25, 0.3125, 10.00)  # unknown model: assume a pro-tier price


def price_of(model):
  name = model.lower().split("/", 1)[-1]
  for key, price in PRICES.items():
    if name.startswith(key):
      return price
  return FALLBACK_PRICE


def cost_usd(model, prompt_tokens, completion_tokens, cached_tokens):
  p_in, p_cache, p_out = price_of(model)
  uncached = max(prompt_tokens - cached_tokens, 0)
  return (uncached * p_in + cached_tokens * p_cache + completion_tokens * p_out) / 1e6


class Budget:
  """Tracks spend against an optional USD cap and time against the deadline.

  `deadline` is a `time.monotonic()` value or None (no time limit). `cap_usd`
  of None or <= 0 means no money cap (the contest setting).
  """

  # past this share of the cap, the harness stops working and only finishes
  SOFT_CAP = 0.85

  def __init__(self, model, deadline, cap_usd=None, clock=time.monotonic):
    self.model, self.deadline, self.clock = model, deadline, clock
    self.cap = cap_usd if cap_usd and cap_usd > 0 else None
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
    self.spent += cost_usd(self.model, prompt_tokens, completion_tokens, cached_tokens)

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
