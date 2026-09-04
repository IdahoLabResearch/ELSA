# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import elsa
import pytest


# ********************************************************************** Fixture
@pytest.fixture
def polygon():
    return elsa.sketch.Polygon([(0.0, 0.0), (0.0, 1.0), (1.0, 1.0), (1.0, 0.0)])


@pytest.fixture
def polygons():
    tri1 = elsa.sketch.Polygon([(0.0, 0.0), (0.0, 1.0), (1.0, 0.0)])
    tri2 = elsa.sketch.Polygon([(0.0, 1.0), (1.0, 0.0), (1.0, 1.0)])
    tri3 = elsa.sketch.Polygon([(1.0, 0.0), (1.0, 1.0), (2.0, 1.0)])
    return elsa.sketch.Polygons([tri1, tri2, tri3])


# ************************************************************************ Tests
def test_Polygons_merge_into_convex(polygon):
    other = elsa.sketch.Polygon([(1.0, 0.0), (1.0, 1.0), (2.0, 1.0), (2.0, 0.0)])
    polygons = elsa.sketch.Polygons([polygon, other])
    assert len(polygons.merge_into_convexs()) == 1
    new_polygon = polygons[0]
    assert len(new_polygon.triangulation().merge_into_convexs()) == 1


def test_Polygons_get_network(polygons):
    network = polygons.get_network()
    assert 1 in network[0]
    assert 0 in network[1]
    assert 2 in network[1]
    assert 1 in network[2]


def test_Polygons_merge_into_convexs(polygons):
    assert len(polygons.merge_into_convexs()) == 1


def test_Polygons_merge_into_convexs_empty():
    polygons = elsa.sketch.Polygons([])
    assert len(polygons.merge_into_convexs()) == 0


def test_Polygons_merge_into_convexs_one_polygon(polygon):
    polygons = elsa.sketch.Polygons([polygon])
    assert len(polygons.merge_into_convexs()) == 1


def test_Polygons_merge_into_convexs_not_convex():
    tri1 = elsa.sketch.Polygon([(0.0, 0.0), (0.0, 1.0), (1.0, 0.0)])
    tri2 = elsa.sketch.Polygon([(0.0, 0.0), (-1.0, -1.0), (1.0, 0.0)])
    polygons = elsa.sketch.Polygons([tri1, tri2])
    assert len(polygons.merge_into_convexs()) == 2


def test_Polygons_merge_into_convexs_3_with_not_convex():
    tri1 = elsa.sketch.Polygon([(0.0, 0.0), (0.0, 1.0), (1.0, 0.0)])
    tri2 = elsa.sketch.Polygon([(0.0, 0.0), (-1.0, -1.0), (1.0, 0.0)])
    tri3 = elsa.sketch.Polygon([(0.0, 1.0), (1.0, 0.0), (1.0, 1.0)])
    polygons = elsa.sketch.Polygons([tri1, tri2, tri3])
    assert len(polygons.merge_into_convexs()) == 2
