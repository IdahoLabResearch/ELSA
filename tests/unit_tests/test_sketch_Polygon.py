# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import elsa
import pytest


# ********************************************************************** Fixture
@pytest.fixture
def polygon():
    return elsa.sketch.Polygon([(0.0, 0.0), (0.0, 1.0), (1.0, 1.0), (1.0, 0.0)])


# ************************************************************************ Tests
def test_Polygon__str__(polygon):
    assert (
        polygon.__str__()
        == "Polygon with 4 points: (0.0, 0.0) (0.0, 1.0) (1.0, 1.0) (1.0, 0.0)"
    )


def test_Polygon_equals(polygon):
    other = elsa.sketch.Polygon([(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)])
    assert polygon.equals(other)


def test_Polygon_get_shared_path(polygon):
    other = elsa.sketch.Polygon([(1.0, 0.0), (1.0, 1.0), (2.0, 1.0), (2.0, 0.0)])
    assert len(polygon.get_shared_path(other)) == 2


def test_Polygon_merge_with(polygon):
    other = elsa.sketch.Polygon([(1.0, 0.0), (1.0, 1.0), (2.0, 1.0), (2.0, 0.0)])
    new_polygon = polygon.merge_with(other)
    assert len(new_polygon.get_coordinates()) == 6


def test_Polygon_merge_with_longer(polygon):
    other = elsa.sketch.Polygon(
        [
            (1.0, 0.0),
            (1.0, 1.0),
            (1.5, 1.2),
            (2.0, 1.0),
            (2.2, 0.5),
            (2.0, 0.0),
            (1.5, 0.2),
        ]
    )
    new_polygon = other.merge_with(polygon)
    assert len(new_polygon.get_coordinates()) == 9


def test_Polygon_merge_with_start_before_merge(polygon):
    other = elsa.sketch.Polygon([(0.0, 1.0), (1.0, 1.0), (1.0, 2.0), (0.0, 2.0)])
    new_polygon = polygon.merge_with(other)
    assert len(new_polygon.get_coordinates()) == 6


def test_Polygon_triangulation_error():
    with pytest.raises(
        ValueError,
        match="Polygon should have at least 3 points.",
    ):
        wrong_poly = elsa.sketch.Polygon([(0.0, 0.0), (0.0, 1.0), (1.0, 1.0)])
        wrong_poly.pop(-1)
        wrong_poly.triangulation()


def test_Polygon_triangulation_slice_error():
    wrong_poly = elsa.sketch.Polygon([(0.0, 0.0), (1.0, 1.0), (1.0, 0.0), (0.0, 1.0)])
    with pytest.raises(
        ValueError,
        match=r"Could not slice polygon into triangle: Polygon with 4 points: \(0.0, 1.0\) \(1.0, 0.0\) \(1.0, 1.0\) \(0.0, 0.0\)",
    ):
        wrong_poly.triangulation()
