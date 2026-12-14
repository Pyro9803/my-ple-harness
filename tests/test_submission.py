"""Entry guard: local-model settings in submission.yaml must not reach a capable model."""

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCAL_ONLY = ("STOP_ON_SYMPTOMS", "REASONING_EFFORT", "MAX_OUTPUT_TOKENS", "HANDOVER_TOKENS", "CALL_TIMEOUT_SEC",
              "TIME_LIMIT_SEC")


def parse(text):
  """model_api and the env: block of submission.yaml (flat keys only; pyyaml is not installed)."""
  api = re.search(r"^model_api:\s*(\S+)", text, re.M)
  env, in_env = {}, False
  for line in text.splitlines():
    if re.match(r"^env:\s*$", line):
      in_env = True
    elif in_env and line and not line[0].isspace() and not line.startswith("#"):
      in_env = False
    elif in_env and (m := re.match(r"^\s+([A-Z0-9_]+):\s*['\"]?([^'\"#]*?)['\"]?\s*(?:#.*)?$", line)):
      env[m.group(1)] = m.group(2)
  return (api.group(1) if api else ""), env


def misplaced(text):
  """Local-only keys set in env: while the model is not a free local one."""
  api, env = parse(text)
  local = api.startswith("openai-compatible/") and env.get("MODEL_METERED") != "1"
  return [] if local else [k for k in LOCAL_ONLY if k in env]


def test_no_local_model_settings_for_a_capable_model():
  with open(os.path.join(ROOT, "submission.yaml")) as f:
    bad = misplaced(f.read())
  assert not bad, (
      f"remove {', '.join(bad)} from submission.yaml env: the model is not a local one. STOP_ON_SYMPTOMS skips the"
      " rescue; REASONING_EFFORT none, 6k replies (MAX_OUTPUT_TOKENS) and a 33k HANDOVER_TOKENS cripple a capable"
      " model; CALL_TIMEOUT_SEC and TIME_LIMIT_SEC were tuned for a laptop GPU.")


def test_guard_catches_local_settings_on_a_remote_or_metered_model():
  local = 'model_api: openai-compatible/qwen\nenv:\n  HANDOVER_TOKENS: "33000"\n  STOP_ON_SYMPTOMS: "1"\n'
  assert misplaced(local) == []
  assert misplaced(local.replace("openai-compatible/qwen", "google-cloud/gemini-3.8-flash")) == [
      "STOP_ON_SYMPTOMS", "HANDOVER_TOKENS"]
  assert misplaced(local + '  MODEL_METERED: "1"\n') == ["STOP_ON_SYMPTOMS", "HANDOVER_TOKENS"]


def test_dev_budget_goes_into_the_staged_copy_only():
  import sys
  sys.path.insert(0, os.path.join(ROOT, "scripts"))
  from stage_env import with_env
  with open(os.path.join(ROOT, "submission.yaml")) as f:
    entry = f.read()
  assert not {"COST_CAP_USD", "TIME_LIMIT_SEC"} & set(parse(entry)[1])
  staged = with_env(with_env(entry, {"COST_CAP_USD": "9"}), {"COST_CAP_USD": "2", "TIME_LIMIT_SEC": "7200"})
  assert parse(staged)[1] == {**parse(entry)[1], "COST_CAP_USD": "2", "TIME_LIMIT_SEC": "7200"}
