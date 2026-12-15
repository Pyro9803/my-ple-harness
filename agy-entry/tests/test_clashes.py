import os, sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import selfcheck  # noqa: E402

ifcopenshell = pytest.importorskip("ifcopenshell")
import ifcopenshell.api  # noqa: E402


def model(*xs):
  """IFC text with one 1 m long wall per x offset, placed by whoever: the check must not care."""
  f = ifcopenshell.file(schema="IFC4")
  ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcProject")
  ifcopenshell.api.run("unit.assign_unit", f)
  ctx = ifcopenshell.api.run("context.add_context", f, context_type="Model")
  body = ifcopenshell.api.run("context.add_context", f, context_type="Model", context_identifier="Body",
                              target_view="MODEL_VIEW", parent=ctx)
  for i, x in enumerate(xs):
    wall = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcWall", name=f"W{i}")
    m = np.eye(4)
    m[0][3] = x
    ifcopenshell.api.run("geometry.edit_object_placement", f, product=wall, matrix=m)
    rep = ifcopenshell.api.run("geometry.add_wall_representation", f, context=body, length=1, height=1, thickness=0.2)
    ifcopenshell.api.run("geometry.assign_representation", f, product=wall, representation=rep)
  return f.to_string().encode()


def test_overlapping_elements_are_listed_once():
  hits = selfcheck.clashes(model(0, 0.5))
  assert [(a, b) for a, b, *_ in hits] in ([("IfcWall W0", "IfcWall W1")], [("IfcWall W1", "IfcWall W0")])


def test_boxes_overlapping_in_a_shared_face_plane_are_found():
  assert len(selfcheck.clashes(model(0, 0.5))) == 1  # same y and z extents: the mesh test alone misses this


def test_touching_elements_are_no_clash():
  assert selfcheck.clashes(model(0, 1)) == []


def test_crossing_elements_with_no_corner_inside_the_other_are_found():
  f = ifcopenshell.file.from_string(model(0, 0).decode())
  wall = f.by_type("IfcWall")[1]
  m = np.array([[0, -1, 0, 0.6], [1, 0, 0, -0.4], [0, 0, 1, 0], [0, 0, 0, 1]], float)  # turned 90 degrees, through the first
  ifcopenshell.api.run("geometry.edit_object_placement", f, product=wall, matrix=m)
  assert len(selfcheck.clashes(f.to_string().encode())) == 1


def test_elements_apart_are_no_clash():
  assert selfcheck.clashes(model(0, 2)) == []


def test_an_ifc_file_with_a_clash_is_a_problem():
  found = selfcheck.contents(".ifc", model(0, 0.5))
  assert found and found[0][0] and "1 pairs of elements overlap" in found[0][1]
