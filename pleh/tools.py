"""Tools the model calls: bash, file I/O and the task's own MCP tools."""

import io
import json
import re
import zipfile

import docx
import openpyxl
import pypdf

import taskbridge

RESULT_CHARS = 20_000  # a longer tool result loses its middle
DEFAULT_TIMEOUT = 300
MAX_TIMEOUT = 600  # taskbridge.MAX_TIMEOUT_SEC
DIRECT_MCP_CHARS = 40_000  # MCP schemas up to this size become functions


def clip(text, limit=RESULT_CHARS):
  if len(text) <= limit:
    return text
  half = limit // 2
  return (f"{text[:half]}\n[... {len(text) - limit} characters cut; read the"
          f" rest with read_file offset/limit or grep ...]\n{text[-half:]}")


def _office_text(data):
  """Text of an XLSX (every non-empty cell, formulas as written) or a DOCX (paragraphs, then tables)."""
  names = zipfile.ZipFile(io.BytesIO(data)).namelist()
  if "xl/workbook.xml" in names:
    out = []
    for ws in openpyxl.load_workbook(io.BytesIO(data)).worksheets:
      out.append(f"## sheet {ws.title} ({ws.dimensions})")
      for row in ws.iter_rows():
        cells = [f"{c.coordinate}={c.value}" for c in row if c.value is not None]
        if cells:
          out.append(" | ".join(cells))
    return "XLSX", "\n".join(out)
  if "word/document.xml" in names:
    d = docx.Document(io.BytesIO(data))  # shortcut: tables follow the text, not in place; fine for reading inputs
    out = [p.text for p in d.paragraphs if p.text.strip()]
    for i, t in enumerate(d.tables, 1):
      out.append(f"## table {i}")
      out += [" | ".join(c.text.strip() for c in r.cells) for r in t.rows]
    return "DOCX", "\n".join(out)
  return None, None


def as_text(data):
  """A file's bytes as text for the model: PDF, XLSX and DOCX are extracted, anything else is decoded."""
  try:
    if data.startswith(b"%PDF"):
      pages = pypdf.PdfReader(io.BytesIO(data)).pages
      kind, text = "PDF", "\n".join(f"--- page {i} ---\n{p.extract_text() or '(no text layer)'}"
                                    for i, p in enumerate(pages, 1))
    elif data.startswith(b"PK"):
      kind, text = _office_text(data)
    else:
      kind = None
  except Exception as exc:  # a damaged or unusual file still reads as raw text
    return f"[harness: could not extract text ({type(exc).__name__}: {exc})]\n" + data.decode("utf-8", "replace")
  if not kind:
    return data.decode("utf-8", "replace")
  return f"[harness: text extracted from a {kind} file; the file itself is binary]\n{text}"


def slice_lines(text, offset=None, limit=None):
  """Returns lines [offset, offset+limit) (1-based) with a header when partial."""
  lines = text.splitlines()
  start = max(int(offset or 1), 1)
  end = len(lines) if not limit else min(len(lines), start - 1 + int(limit))
  body = "\n".join(lines[start - 1:end])
  if start == 1 and end == len(lines):
    return body
  return f"[lines {start}-{end} of {len(lines)}]\n{body}"


def replace_once(text, old, new):
  """Replaces the single occurrence of `old`; raises ValueError otherwise."""
  n = text.count(old) if old else 0
  if n != 1:
    raise ValueError(f"old_text occurs {n} times; it must occur exactly once")
  return text.replace(old, new, 1)


def fn(name, description, required, **props):
  return {"type": "function", "function": {
      "name": name, "description": description,
      "parameters": {"type": "object", "properties": props, "required": required}}}


S, I = {"type": "string"}, {"type": "integer"}
BASH = fn("bash", "Run a bash command in the task container and return exit code"
          f" and output. timeout_sec defaults to {DEFAULT_TIMEOUT}, max {MAX_TIMEOUT};"
          " run longer jobs in the background with nohup and poll them.",
          ["command"], command=S, timeout_sec=I)
READ = fn("read_file", "Read a file. PDF, XLSX and DOCX files come back as their extracted text. Use"
          " offset/limit (1-based lines) for long files.", ["path"], path=S, offset=I, limit=I)
WRITE = fn("write_file", "Create or overwrite a text file; parent folders are"
           " created.", ["path", "content"], path=S, content=S)
EDIT = fn("edit_file", "Replace old_text, which must occur exactly once in the"
          " file, with new_text.", ["path", "old_text", "new_text"],
          path=S, old_text=S, new_text=S)
MCP_FIND = fn("mcp_find", "Show the parameters of one of the task's own tools.",
              ["tool"], tool=S)
MCP_CALL = fn("mcp_call", "Call one of the task's own tools with a JSON object of"
              " arguments.", ["tool", "arguments"], tool=S,
              arguments={"type": "object"})


class MCPServer(taskbridge.MCPClient):

  def __init__(self, session, spec):
    super().__init__(session, spec["url"], client="pleh")
    self.name = spec.get("name") or "mcp"
    self.tools = []

  async def start(self):
    await self.initialize()
    self.tools = await self.list_tools()

  async def call(self, name, arguments):
    result = await self.call_tool(name, arguments)
    parts = []
    for item in result.get("content") or []:
      kind = item.get("type") if isinstance(item, dict) else None
      if kind == "text":
        parts.append(str(item.get("text", "")))
      elif kind in ("resource", "resource_link"):
        parts.append(json.dumps(item))
      else:
        parts.append(f"[{kind or 'unknown'} content not shown]")
    if not parts and result.get("structuredContent") is not None:
      parts.append(json.dumps(result["structuredContent"]))
    text = "\n".join(parts) or "(no content)"
    return f"error: {text}" if result.get("isError") else text


class Toolbox:
  """The tools of one task, shared by every role."""

  def __init__(self, session):
    self.session = session
    self.mcp = {}  # function name -> (server, tool spec)
    self.mcp_functions = []  # direct function definitions, or [] in catalog mode
    self.mcp_prompt = ""

  async def connect_mcp(self):
    for spec in self.session.mcp_servers:
      server = MCPServer(self.session, spec)
      try:
        await server.start()
      except (taskbridge.TaskError, RuntimeError, ValueError) as exc:
        await self.session.log(f"MCP server {server.name} unavailable: {exc}")
        continue
      for t in server.tools:
        name = re.sub(r"[^A-Za-z0-9_-]", "_", f"{server.name}__{t['name']}")[:64]
        self.mcp[name] = (server, t)
      await self.session.log(f"MCP server {server.name}: {len(server.tools)} tools")
    if not self.mcp:
      return
    direct = [fn_from_mcp(n, t) for n, (_, t) in self.mcp.items()]
    if len(json.dumps(direct)) <= DIRECT_MCP_CHARS:
      self.mcp_functions = direct
      self.mcp_prompt = ("\nThe task also offers its own tools (functions named"
                         " <server>__<tool>). Prefer them where they fit.")
    else:
      listing = "\n".join(f"- {n}: {(t.get('description') or '')[:200]}"
                          for n, (_, t) in self.mcp.items())
      self.mcp_prompt = ("\nThe task also offers its own tools; see parameters with"
                         f" mcp_find, call with mcp_call. Prefer them where they"
                         f" fit:\n{listing}")

  def functions(self):
    base = [BASH, READ, WRITE, EDIT]
    if not self.mcp:
      return base
    return base + (self.mcp_functions or [MCP_FIND, MCP_CALL])

  async def run(self, call):
    """Runs one tool call (OpenAI function dict); returns text for the model."""
    name = call["name"]
    try:
      args = json.loads(call["arguments"] or "{}")
      if not isinstance(args, dict):
        raise TypeError("not a JSON object")
      call["arguments"] = json.dumps(args, allow_nan=False)
    except (TypeError, ValueError) as exc:
      call["arguments"] = "{}"
      return f"error: the arguments are not a JSON object ({exc}); send the call again"
    s = self.session
    try:
      if name == "bash":
        t = min(max(int(args.get("timeout_sec") or DEFAULT_TIMEOUT), 1), MAX_TIMEOUT)
        left = s.time_left()
        if left is not None:  # a command never outlives the task
          t = max(min(t, int(left) - 30), 1)
        r = await s.exec(args["command"], timeout_sec=t)
        note = " (timed out)" if r.get("timed_out") else ""
        return clip(f"exit code {r['exit_code']}{note}\n{r['output']}")
      if name == "read_file":
        text = as_text(await s.read_file(args["path"]))
        return clip(slice_lines(text, args.get("offset"), args.get("limit")))
      if name == "write_file":
        size = await s.write_file(args["path"], args["content"])
        return f"wrote {size} bytes to {args['path']}"
      if name == "edit_file":
        text = (await s.read_file(args["path"])).decode("utf-8")
        text = replace_once(text, args["old_text"], args["new_text"])
        await s.write_file(args["path"], text)
        return f"edited {args['path']}"
      if name == "mcp_find":
        _, t = self.mcp[args["tool"]]
        return clip(json.dumps(t.get("inputSchema") or {}, indent=1))
      if name == "mcp_call":
        server, t = self.mcp[args["tool"]]
        return clip(await server.call(t["name"], args.get("arguments") or {}))
      if name in self.mcp:
        server, t = self.mcp[name]
        return clip(await server.call(t["name"], args))
      return f"error: there is no tool named {name}"
    except (taskbridge.TaskError, KeyError, ValueError, RuntimeError) as exc:
      return f"error: {type(exc).__name__}: {exc}"


def fn_from_mcp(name, t):
  params = {k: v for k, v in (t.get("inputSchema") or {}).items() if k != "$schema"}
  return {"type": "function", "function": {
      "name": name, "description": (t.get("description") or t["name"])[:1024],
      "parameters": params or {"type": "object", "properties": {}}}}
