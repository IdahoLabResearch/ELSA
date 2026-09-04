# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
from _misc import *


# ********************************************************************* Fixtures
@pytest.fixture
def sketch():
    sketch = elsa.Sketch(points=[(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)])
    return sketch


@pytest.fixture
def sketch_curve():
    sketch = elsa.Sketch(points=[(0.0, -1.0), (1.0, -1.0), (1.0, +1.0), (0.0, +1.0)])
    sketch.add_curve(
        pt0=(1.0, -1.0), pt1=(1.0, +1.0), r=2.0, center_side="IN", operation="ADD"
    )
    return sketch


# ************************************************************************ Tests
def test_XExtrudedRegion(sketch):
    region = elsa.ParametricTools.XExtrudedRegion(sketch, 0.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 6
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, True, False, True, False, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, True])
    assert_XZvectors(region, 1.0, [False, False, False, True])
    assert_YZvectors(region, 1.0, [False, False, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, True]
    )


def test_XExtrudedRegion_nolimit(sketch):
    region = elsa.ParametricTools.XExtrudedRegion(sketch)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 4
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, False, True, False, True])
    assert_monovectors(region, 2.0, [True, True, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, True, True])
    assert_XZvectors(region, 1.0, [False, False, True, True])
    assert_YZvectors(region, 1.0, [False, False, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, True, True]
    )


def test_XExtrudedRegion_nox0(sketch):
    region = elsa.ParametricTools.XExtrudedRegion(sketch, x1=0.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 5
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, False, False, True, False, True])
    assert_monovectors(region, 2.0, [True, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, True, False])
    assert_XZvectors(region, 1.0, [False, False, True, False])
    assert_YZvectors(region, 1.0, [False, False, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, True, False]
    )


def test_XExtrudedRegion_nox1(sketch):
    region = elsa.ParametricTools.XExtrudedRegion(sketch, x0=0.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 5
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, True, False, True, False, True])
    assert_monovectors(region, 2.0, [False, True, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, True])
    assert_XZvectors(region, 1.0, [False, False, False, True])
    assert_YZvectors(region, 1.0, [False, False, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, True]
    )


def test_YExtrudedRegion(sketch):
    region = elsa.ParametricTools.YExtrudedRegion(sketch, 0.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 6
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, True, False, True, False, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, True])
    assert_XZvectors(region, 1.0, [False, False, False, True])
    assert_YZvectors(region, 1.0, [False, False, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, True]
    )


def test_YExtrudedRegion_nolimit(sketch):
    region = elsa.ParametricTools.YExtrudedRegion(sketch)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 4
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, True, True, True, False, True])
    assert_monovectors(region, 2.0, [False, False, True, True, False, False])
    assert_XYvectors(region, 1.0, [False, True, False, True])
    assert_XZvectors(region, 1.0, [False, False, False, True])
    assert_YZvectors(region, 1.0, [False, False, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, True, False, True]
    )


def test_YExtrudedRegion_noy0(sketch):
    region = elsa.ParametricTools.YExtrudedRegion(sketch, y1=0.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 5
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, True, True, False, False, True])
    assert_monovectors(region, 2.0, [False, False, True, False, False, False])
    assert_XYvectors(region, 1.0, [False, True, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, True])
    assert_YZvectors(region, 1.0, [False, False, True, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, True, False, False]
    )


def test_YExtrudedRegion_noy1(sketch):
    region = elsa.ParametricTools.YExtrudedRegion(sketch, y0=0.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 5
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, True, False, True, False, True])
    assert_monovectors(region, 2.0, [False, False, False, True, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, True])
    assert_XZvectors(region, 1.0, [False, False, False, True])
    assert_YZvectors(region, 1.0, [False, False, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, True]
    )


def test_ZExtrudedRegion(sketch):
    region = elsa.ParametricTools.ZExtrudedRegion(sketch, 0.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 6
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, True, False, True, False, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, True])
    assert_XZvectors(region, 1.0, [False, False, False, True])
    assert_YZvectors(region, 1.0, [False, False, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, True]
    )


def test_ZExtrudedRegion_nolimit(sketch):
    region = elsa.ParametricTools.ZExtrudedRegion(sketch)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 4
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, True, False, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, True, True])
    assert_XYvectors(region, 1.0, [False, False, False, True])
    assert_XZvectors(region, 1.0, [False, True, False, True])
    assert_YZvectors(region, 1.0, [False, True, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, True, False, False, False, True]
    )


def test_ZExtrudedRegion_noz0(sketch):
    region = elsa.ParametricTools.ZExtrudedRegion(sketch, z1=0.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 5
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, True, False, True, True, False])
    assert_monovectors(region, 2.0, [False, False, False, False, True, False])
    assert_XYvectors(region, 1.0, [False, False, False, True])
    assert_XZvectors(region, 1.0, [False, True, False, False])
    assert_YZvectors(region, 1.0, [False, True, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, True, False, False, False, False]
    )


def test_ZExtrudedRegion_noz1(sketch):
    region = elsa.ParametricTools.ZExtrudedRegion(sketch, z0=0.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 5
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, True, False, True, False, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, True])
    assert_XYvectors(region, 1.0, [False, False, False, True])
    assert_XZvectors(region, 1.0, [False, False, False, True])
    assert_YZvectors(region, 1.0, [False, False, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, True]
    )


def test_XRevolvedRegion(sketch_curve):
    region = elsa.ParametricTools.XRevolvedRegion(sketch_curve)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 5
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_YRevolvedRegion(sketch_curve):
    region = elsa.ParametricTools.YRevolvedRegion(sketch_curve)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 5
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ZRevolvedRegion(sketch_curve):
    region = elsa.ParametricTools.ZRevolvedRegion(sketch_curve)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 5
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_SweepingCircle():
    region = elsa.ParametricTools.SweepingCircle(
        0.1,
        [(-1.01, -1.0, 0.0), (+1.0, -1.0, 0.0), (+1.0, +1.0, 0.0), (-1.01, +1.0, 0.0)],
    )
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 11
    assert_origin(region, False)
    assert_monovectors(region, 1.0, [False, True, True, True, False, False])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )
