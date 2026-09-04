# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import elsa
import pytest
from unittest.mock import patch


# ********************************************************************* Fixtures
@pytest.fixture
def sketch():
    sketch = elsa.Sketch(points=[(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)])
    sketch.add_curve((1.0, 0.0), (1.0, 1.0), r=1.5)
    return sketch


@pytest.fixture
def sketch_not_convex():
    sketch = elsa.Sketch(points=[(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (2.0, 3.0)])
    sketch.add_curve((0.0, 0.0), (1.0, 0.0), r=1.5)
    sketch.add_curve(
        (1.0, 0.0), (1.0, 1.0), r=1.5, center_side="OUT", operation="SUBSTRACT"
    )
    return sketch


# ************************************************************************ Tests
def test_plot_polygons(sketch):
    polygons = [sketch._get_polygon()]
    with patch("matplotlib.pyplot.show"):
        elsa.sketch.plot_polygons(polygons)


def test_Sketch__str__(sketch):
    assert (
        sketch.__str__()
        == "POINTS:\n(0.0, 0.0)\n(1.0, 0.0)\n(1.0, 1.0)\n(0.0, 1.0)\n\nCURVES:\n(1.0, 1.0) - (1.0, 0.0) RADIUS: 1.5\n"
    )


def test_add_point(sketch):
    sketch.add_point(0.5, 0.2, None)
    assert len(sketch.points) == 5


def test_add_point_with_curve(sketch):
    with pytest.warns(
        UserWarning,
        match=r"Point insertion conflicts with curve defined between points '\(1.0, 1.0\)' and '\(1.0, 0.0\)'",
    ):
        sketch.add_point(0.7, 0.5, 2)
    assert len(sketch.points) == 5


def test_add_curve_points(sketch):
    sketch.add_curve(
        elsa.sketch.Point(0.0, 0.0),
        elsa.sketch.Point(1.0, 0.0),
        pt2=(0.5, 0.2),
        center_side="OUT",
        operation="SUBSTRACT",
    )
    assert len(sketch.curves) == 2


def test_add_curve_index(sketch):
    sketch.add_curve(0, 1, pt2=(0.5, 0.2), center_side="OUT", operation="SUBSTRACT")
    assert len(sketch.curves) == 2
    assert sketch.curves[1].pt0.to_tuple() in [(0.0, 0.0), (1.0, 0.0)]
    assert sketch.curves[1].pt1.to_tuple() in [(0.0, 0.0), (1.0, 0.0)]


def test_add_curve_tangent(sketch):
    sketch.add_curve(
        (1.0, 0.0),
        (1.0, 1.0),
        tangent_direction=(0.5, 0.2),
        tangent_to=2,
        center_side="OUT",
        operation="SUBSTRACT",
    )
    assert len(sketch.curves) == 2


def test_add_cuvre_type_errors(sketch):
    with pytest.raises(
        TypeError, match=f"pt0 should be tuple, Point or int but is: '<class 'list'>'."
    ):
        sketch.add_curve([0], 1, r=1.5)
    with pytest.raises(
        TypeError, match=f"pt1 should be tuple, Point or int but is: '<class 'list'>'."
    ):
        sketch.add_curve(0, [1], r=1.5)
    with pytest.raises(
        ValueError, match="Should provide either a radius, a point or a tangent vector."
    ):
        sketch.add_curve(0, 1)


def test_get_extruded_region_not_convex(sketch_not_convex):
    sketch_not_convex._get_extruded_region()


def test_get_revolved_region_not_convex(sketch_not_convex):
    sketch_not_convex._get_revolved_region()


def test_order_points(sketch):
    ipt0, ipt1, _, _ = sketch._order_points(
        0, 3, elsa.sketch.Point(0.0, 0.0), elsa.sketch.Point(3.0, 3.0)
    )
    assert (ipt0, ipt1) == (3, 0)
    ipt0, ipt1, _, _ = sketch._order_points(
        3, 0, elsa.sketch.Point(3.0, 3.0), elsa.sketch.Point(0.0, 0.0)
    )
    assert (ipt0, ipt1) == (3, 0)


def test_order_points_error(sketch):
    with pytest.raises(
        ValueError,
        match=f"Points should follow each other in the list, but are of index 0 and 2.",
    ):
        sketch._order_points(
            0, 2, elsa.sketch.Point(0.0, 0.0), elsa.sketch.Point(2.0, 2.0)
        )
