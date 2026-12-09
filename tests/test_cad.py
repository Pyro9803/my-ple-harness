import io
import os
import sys

import ezdxf
import ifcopenshell
import ifcopenshell.guid

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pleh.tools.documents import as_text  # noqa: E402


def dxf_bytes():
  doc = ezdxf.new()
  doc.layers.add("E-DEVICE")
  dev = doc.blocks.new("RECEPT")
  dev.add_circle((0, 0), 0.5)
  dev.add_attdef("TAG", (0, 1))
  pair = doc.blocks.new("PAIR")
  pair.add_blockref("RECEPT", (0, 0))
  pair.add_blockref("RECEPT", (1, 0))
  msp = doc.modelspace()
  for x in (10, 20, 30):
    msp.add_blockref("RECEPT", (x, 5), dxfattribs={"layer": "E-DEVICE"}).add_auto_attribs({"TAG": f"R{x}"})
  msp.add_blockref("PAIR", (40, 5), dxfattribs={"layer": "E-DEVICE"})
  msp.add_text("ROOM 101", dxfattribs={"layer": "A-ANNO", "insert": (2, 3)})
  msp.add_lwpolyline([(0, 0), (50, 0), (50, 20)], dxfattribs={"layer": "A-WALL"})
  buf = io.StringIO()
  doc.write(buf)
  return buf.getvalue().encode()


def test_a_dxf_reads_as_counts_points_attributes_and_text():
  out = as_text(dxf_bytes())
  assert out.startswith("[harness: a DXF file summarised as tables")
  assert "E-DEVICE" in out.split("layers defined: ")[1].splitlines()[0]
  assert "RECEPT | E-DEVICE | 3 | 10,5 [TAG=R10]; 20,5 [TAG=R20]; 30,5 [TAG=R30]" in out
  assert "PAIR | RECEPT | 2" in out  # inserts inside a block are counted too
  assert "A-ANNO | 2,3 | ROOM 101" in out
  assert "A-WALL | LWPOLYLINE | 0,0 50,0 50,20" in out


def test_an_ifc_reads_as_products_with_their_property_sets():
  f = ifcopenshell.file(schema="IFC4")
  wall = f.createIfcWall(GlobalId=ifcopenshell.guid.new(), Name="W-1", ObjectType="CMU 8in")
  props = f.createIfcPropertySet(GlobalId=ifcopenshell.guid.new(), Name="Pset_WallCommon", HasProperties=[
      f.createIfcPropertySingleValue("FireRating", None, f.createIfcLabel("2HR"), None)])
  f.createIfcRelDefinesByProperties(GlobalId=ifcopenshell.guid.new(), RelatedObjects=[wall],
                                    RelatingPropertyDefinition=props)
  out = as_text(f.to_string().encode())
  assert out.startswith("[harness: an IFC file summarised as tables")
  assert "IfcWall | 1" in out
  assert '| W-1 | CMU 8in |' in out and '"FireRating":"2HR"' in out


def test_a_damaged_dxf_still_reads_as_raw_text():
  out = as_text(b"  0\nSECTION\n  2\nENTITIES\n  0\nLINE\n  8\nX\n 10\nnot-a-number\n")
  assert "could not extract text" in out and "SECTION" in out
