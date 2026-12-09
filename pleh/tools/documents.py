"""What read_file shows the model for a file: text extracted from PDF, XLSX, DOCX, DXF and IFC, else the decoded
bytes; images are passed as images."""

import collections
import functools
import io
import json
import re
import zipfile

import docx
import ezdxf
import ifcopenshell
import ifcopenshell.util.element
import ifcopenshell.util.placement
import ifcopenshell.util.unit
import openpyxl
import pypdf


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


_DXF = re.compile(rb"^\s*(?:999\s*\r?\n[^\n]*\n\s*)?0\s*\r?\n\s*SECTION\b")


def _xy(p):
  return f"{p[0]:.6g},{p[1]:.6g}"


def _dxf_text(data):
  """A DXF drawing as tables: entities per layer, block inserts with their points and attributes, every text, every
  dimension, and line and polyline vertices, for each layout. Agents that parsed DXF by hand undercounted or crashed."""
  doc = ezdxf.read(io.StringIO(data.decode("utf-8", "replace")))
  out = [f"units: $INSUNITS={doc.header.get('$INSUNITS', 0)} (0 none, 1 in, 2 ft, 4 mm, 5 cm, 6 m)",
         "layers defined: " + ", ".join(la.dxf.name for la in doc.layers)]
  for layout in doc.layouts:
    ents = list(layout)
    if not ents:
      continue
    out.append(f"\n# layout {layout.name}: {len(ents)} entities")
    out.append("## entities per layer (layer | type | count)")
    out += [f"{la} | {t} | {n}" for (la, t), n in sorted(collections.Counter((e.dxf.layer, e.dxftype()) for e in ents).items())]
    inserts = collections.defaultdict(list)
    for e in ents:
      if e.dxftype() == "INSERT":
        inserts[(e.dxf.name, e.dxf.layer)].append(e)
    if inserts:
      out.append("## block inserts (block | layer | count | insertion points x,y [attributes])")
      for (name, la), es in sorted(inserts.items()):
        pts = "; ".join(_xy(e.dxf.insert) + (" [" + ", ".join(f"{a.dxf.tag}={a.dxf.text}" for a in e.attribs) + "]"
                                              if e.attribs else "") for e in es)
        out.append(f"{name} | {la} | {len(es)} | {pts}")
    texts = [e for e in ents if e.dxftype() in ("TEXT", "MTEXT")]
    if texts:
      out.append("## text (layer | x,y | text)")
      out += [f"{e.dxf.layer} | {_xy(e.dxf.insert)} | "
              + (e.plain_text() if e.dxftype() == "MTEXT" else e.dxf.text).replace("\n", " / ") for e in texts]
    dims = [e for e in ents if e.dxftype() == "DIMENSION"]
    if dims:
      out.append("## dimensions (layer | measurement | text override)")
      out += [f"{e.dxf.layer} | {e.get_measurement():.6g} | {e.dxf.get('text', '')}" for e in dims]
    rounds = [e for e in ents if e.dxftype() in ("CIRCLE", "ARC")]
    if rounds:
      out.append("## circles and arcs (layer | type | center x,y | radius)")
      out += [f"{e.dxf.layer} | {e.dxftype()} | {_xy(e.dxf.center)} | {e.dxf.radius:.6g}" for e in rounds]
    lines = [e for e in ents if e.dxftype() in ("LINE", "LWPOLYLINE", "POLYLINE")]
    if lines:
      out.append("## lines and polylines (layer | type | points x,y)")
      for e in lines:
        if e.dxftype() == "LINE":
          pts = [e.dxf.start, e.dxf.end]
        elif e.dxftype() == "LWPOLYLINE":
          pts = list(e.get_points("xy"))
        else:
          pts = [v.dxf.location for v in e.vertices]
        closed = " (closed)" if getattr(e, "closed", False) or getattr(e, "is_closed", False) else ""
        out.append(f"{e.dxf.layer} | {e.dxftype()}{closed} | " + " ".join(_xy(p) for p in pts))
  nested = [(b.name, n, c) for b in doc.blocks if not b.name.startswith("*")
            for n, c in collections.Counter(e.dxf.name for e in b if e.dxftype() == "INSERT").items()]
  if nested:
    out.append("\n## blocks inside blocks (block | inner block | count per insert): count these too")
    out += [f"{b} | {n} | {c}" for b, n, c in nested]
  return "\n".join(out)


def _ifc_text(data):
  """An IFC model as tables: products per type, then each product with its storey, position and property sets."""
  f = ifcopenshell.file.from_string(data.decode("utf-8", "replace"))
  prods = f.by_type("IfcProduct")
  out = [f"schema {f.schema}; length unit = {ifcopenshell.util.unit.calculate_unit_scale(f):g} m",
         "## products per type (type | count)"]
  out += [f"{t} | {n}" for t, n in sorted(collections.Counter(p.is_a() for p in prods).items())]
  out.append("## products (type | GlobalId | Name | ObjectType | container | x,y,z | property and quantity sets)")
  for p in prods:
    where = ifcopenshell.util.element.get_container(p)
    try:
      xyz = ",".join(f"{v:.6g}" for v in ifcopenshell.util.placement.get_local_placement(p.ObjectPlacement)[:3, 3])
    except Exception:  # no or unusual placement
      xyz = ""
    psets = json.dumps(ifcopenshell.util.element.get_psets(p), default=str, separators=(",", ":"))
    out.append(f"{p.is_a()} | {p.GlobalId} | {p.Name} | {getattr(p, 'ObjectType', '')} | "
               f"{getattr(where, 'Name', '') or ''} | {xyz} | {psets}")
  return "\n".join(out)


def image_type(data):
  """The MIME type of a PNG, JPEG or WebP image (what chat APIs take), else None."""
  if data.startswith(b"\x89PNG\r\n\x1a\n"):
    return "image/png"
  if data.startswith(b"\xff\xd8\xff"):
    return "image/jpeg"
  if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
    return "image/webp"
  return None


@functools.lru_cache(maxsize=4)  # read_file pages a long result: each page would parse the whole file again
def as_text(data):
  """A file's bytes as text for the model: PDF, XLSX, DOCX, DXF and IFC are extracted, anything else is decoded."""
  try:
    if _DXF.match(data[:300]):
      kind, text = "DXF", _dxf_text(data)
    elif data.startswith(b"ISO-10303-21"):
      kind, text = "IFC", _ifc_text(data)
    elif data.startswith(b"%PDF"):
      pages = pypdf.PdfReader(io.BytesIO(data)).pages
      kind, text = "PDF", "\n".join(f"--- page {i} ---\n{p.extract_text() or NO_TEXT_LAYER}"
                                    for i, p in enumerate(pages, 1))
    elif data.startswith(b"PK"):
      kind, text = _office_text(data)
    elif data[:4] in (b"II*\x00", b"MM\x00*"):
      return "[harness: a TIFF image, which cannot be shown to you; convert it to PNG with code and read_file the PNG]"
    else:
      kind = None
  except Exception as exc:  # a damaged or unusual file still reads as raw text
    return f"[harness: could not extract text ({type(exc).__name__}: {exc})]\n" + data.decode("utf-8", "replace")
  if not kind:
    return data.decode("utf-8", "replace")
  if kind in ("DXF", "IFC"):
    return (f"[harness: {'an' if kind == 'IFC' else 'a'} {kind} file summarised as tables; the raw file is text, so parse it with code (ezdxf, "
            f"ifcopenshell) when you need more]\n{text}")
  return f"[harness: text extracted from a {kind} file; the file itself is binary]\n{text}"


NO_TEXT_LAYER = "(no text layer: probably a scanned page; render it to PNG with code and read_file the PNG to see it)"
