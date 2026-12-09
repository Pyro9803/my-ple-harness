import asyncio
import copy
import json
import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pleh.loop import agent  # noqa: E402
from pleh.tools import toolbox as tools  # noqa: E402
from pleh.loop.budget import Budget  # noqa: E402
from test_core import FakeSession  # noqa: E402

PNG = b"\x89PNG\r\n\x1a\n" + b"\0" * 32


class Disk(FakeSession):
  async def read_file(self, path):
    return {"/in/A-101.png": PNG, "/in/huge.png": PNG + b"\0" * tools.MAX_IMAGE_BYTES}[path]


def reply(content=None, read=None):
  turn = {"role": "assistant", "content": content}
  if read:
    turn["tool_calls"] = [{"id": "1", "type": "function",
                           "function": {"name": "read_file", "arguments": json.dumps({"path": read})}}]
  msg = SimpleNamespace(content=content, tool_calls=turn.get("tool_calls"),
                        model_dump=lambda exclude_none=True: copy.deepcopy(turn))
  return SimpleNamespace(usage=None, choices=[SimpleNamespace(message=msg, finish_reason="stop")])


def images_in(messages):
  return [p for m in messages if isinstance(m.get("content"), list) for p in m["content"]
          if p.get("type") == "image_url"]


def run(monkeypatch, replies, create=None):
  sent, replies = [], iter(replies)

  async def default(**req):
    sent.append(copy.deepcopy(req["messages"]))
    return next(replies)

  monkeypatch.setattr(agent, "client", lambda: SimpleNamespace(chat=SimpleNamespace(
      completions=SimpleNamespace(create=create(sent, replies) if create else default))))
  s = Disk()
  box = tools.Toolbox(s)
  ctx = agent.Ctx(s, Budget("gemini-3.8-flash", 1000, 0, clock=lambda: s.now), box)
  text = asyncio.run(agent.run(ctx, [{"role": "user", "content": "how many rack rows?"}], 0))
  return text, sent, box, s


def test_read_file_shows_an_image_to_the_model_after_the_tool_results(monkeypatch):
  text, sent, box, s = run(monkeypatch, [reply(read="/in/A-101.png"), reply("six rows")])
  assert text == ("six rows", "done")
  tool, shown = sent[1][-2], sent[1][-1]
  assert tool["role"] == "tool" and "attached" in tool["content"] and "minutes left" in tool["content"]
  assert shown["role"] == "user" and "/in/A-101.png" in shown["content"][0]["text"]
  assert shown["content"][1]["image_url"]["url"].startswith("data:image/png;base64,")
  assert box.shown == []


def test_an_image_over_the_size_limit_asks_for_a_smaller_copy(monkeypatch):
  text, sent, box, s = run(monkeypatch, [reply(read="/in/huge.png"), reply("ok")])
  assert "smaller copy" in sent[1][-1]["content"] and not images_in(sent[1])


def test_a_model_that_refuses_images_gets_text_instead(monkeypatch):
  err = agent.openai.APIStatusError.__new__(agent.openai.APIStatusError)  # skips the HTTP response it wants
  Exception.__init__(err, "Error code: 400 - this model does not support image input")
  err.status_code = 400

  def create(sent, replies):
    async def call(**req):
      sent.append(copy.deepcopy(req["messages"]))
      if images_in(req["messages"]):
        raise err
      return next(replies)
    return call

  text, sent, box, s = run(monkeypatch, [reply(read="/in/A-101.png"), reply(read="/in/A-101.png"), reply("done")],
                           create)
  assert text == ("done", "done") and images_in(sent[1]) and not images_in(sent[2])
  assert not box.images and "takes no images" in sent[-1][-1]["content"]
  assert any("refused images" in t for t in s.logs)


def test_only_the_newest_images_stay_in_the_conversation():
  url = {"type": "image_url", "image_url": {"url": "data:image/png;base64,AA"}}
  msgs = [{"role": "user", "content": [{"type": "text", "text": f"image {i}"}, url]} for i in range(12)]
  agent.prune_images(msgs)
  assert len(images_in(msgs)) == agent.MAX_IMAGES and images_in(msgs[-agent.MAX_IMAGES:])
  assert "read_file it again" in json.dumps(msgs[0])
