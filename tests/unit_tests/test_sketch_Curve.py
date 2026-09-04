# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import numpy as np
import elsa
from _misc import *


# ************************************************************************ Tests
def test_Curve__str__():
    curve = elsa.Curve((0.0, 1.0), (1.0, 1.0), 1.5)
    assert curve.__str__() == "(0.0, 1.0) - (1.0, 1.0) RADIUS: 1.5"


def test_get_extruded_region():
    curve = elsa.Curve(
        (0.0, -1.0), (0.0, +1.0), 2.0, clockwise=False, center_side="LEFT"
    )
    region = curve._get_extruded_region()
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 2
    assert_origin(region, True)
    assert_monovectors(region, 0.9999, [False, False, True, True, True, True])
    assert_monovectors(region, 0.1, [False, True, True, True, True, True])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_get_extruded_region_center_side_right():
    curve = elsa.Curve(
        (0.0, -1.0), (0.0, +1.0), 2.0, clockwise=True, center_side="RIGHT"
    )
    region = curve._get_extruded_region()
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 2
    assert_origin(region, True)
    assert_monovectors(region, 0.9999, [False, False, True, True, True, True])
    assert_monovectors(region, 0.1, [True, False, True, True, True, True])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_get_revolved_region():
    curve = elsa.Curve(
        (0.0, -1.0), (0.0, +1.0), 2.0, clockwise=False, center_side="LEFT"
    )
    region = curve._get_revolved_region()
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 2
    assert_origin(region, True)
    assert_monovectors(region, 0.9999, [False, False, False, False, True, True])
    assert_monovectors(region, 0.1, [True, True, True, True, True, True])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_get_revolved_region_sphere():
    curve = elsa.Curve(
        (0.0, -1.0), (0.0, +1.0), 1.0, clockwise=False, center_side="LEFT"
    )
    region = curve._get_revolved_region()
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 2
    assert_origin(region, True)
    assert_monovectors(region, 0.9999, [True, True, True, True, True, True])
    assert_monovectors(region, 0.1, [True, True, True, True, True, True])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_from_third_point():
    curve = elsa.Curve.from_third_point(
        (0.0, -1.0), (0.0, +1.0), (1.0, 0.0), clockwise=False
    )
    assert np.isclose(curve.r, 1.0, rtol=0.0, atol=1e-12)


def test_from_third_point_center_side_right():
    curve = elsa.Curve.from_third_point(
        (0.0, -1.0), (0.0, +1.0), (-1.0, 0.0), clockwise=False
    )
    assert np.isclose(curve.r, 1.0, rtol=0.0, atol=1e-12)


def test_from_tangent():
    curve = elsa.Curve.from_tangent((0.0, -1.0), (0.0, +1.0), (0.0, -1.0), (1.0, 0.0))
    assert np.isclose(curve.r, 1.0, rtol=0.0, atol=1e-12)


def test_from_tangent_pt1():
    curve = elsa.Curve.from_tangent((0.0, -1.0), (0.0, +1.0), (0.0, +1.0), (1.0, 1.0))
    assert np.isclose(curve.r, 2.0**0.5, rtol=0.0, atol=1e-12)
