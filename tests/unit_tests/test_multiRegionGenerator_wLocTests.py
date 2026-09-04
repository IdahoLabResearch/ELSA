# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
from _misc import *

# ************************************************************************ Tests


def test_XSlices():
    regions = elsa.MultiRegionGenerator.XSlices([-0.5, +0.5])
    assert len(regions) == 3
    assert isinstance(regions[0], elsa.openmc.Region)
    assert len(regions[0].get_surfaces().values()) == 1
    assert_origin(regions[0], False)
    assert_monovectors(regions[0], 1.0, [True, False, False, False, False, False])
    assert_monovectors(regions[0], 2.0, [True, False, False, False, False, False])
    assert_XYvectors(regions[0], 1.0, [True, False, True, False])
    assert_XZvectors(regions[0], 1.0, [True, False, True, False])
    assert_YZvectors(regions[0], 1.0, [False, False, False, False])
    assert_XYZvectors(
        regions[0], 1.0, [True, False, True, False, True, False, True, False]
    )
    assert isinstance(regions[1], elsa.openmc.Region)
    assert len(regions[1].get_surfaces().values()) == 2
    assert_origin(regions[1], True)
    assert_monovectors(regions[1], 1.0, [False, False, True, True, True, True])
    assert_monovectors(regions[1], 2.0, [False, False, True, True, True, True])
    assert_XYvectors(regions[1], 1.0, [False, False, False, False])
    assert_XZvectors(regions[1], 1.0, [False, False, False, False])
    assert_YZvectors(regions[1], 1.0, [True, True, True, True])
    assert_XYZvectors(
        regions[1], 1.0, [False, False, False, False, False, False, False, False]
    )
    assert isinstance(regions[2], elsa.openmc.Region)
    assert len(regions[2].get_surfaces().values()) == 1
    assert_origin(regions[2], False)
    assert_monovectors(regions[2], 1.0, [False, True, False, False, False, False])
    assert_monovectors(regions[2], 2.0, [False, True, False, False, False, False])
    assert_XYvectors(regions[2], 1.0, [False, True, False, True])
    assert_XZvectors(regions[2], 1.0, [False, True, False, True])
    assert_YZvectors(regions[2], 1.0, [False, False, False, False])
    assert_XYZvectors(
        regions[2], 1.0, [False, True, False, True, False, True, False, True]
    )


def test_YSlices():
    regions = elsa.MultiRegionGenerator.YSlices([-0.5, +0.5])
    assert len(regions) == 3
    assert isinstance(regions[0], elsa.openmc.Region)
    assert len(regions[0].get_surfaces().values()) == 1
    assert_origin(regions[0], False)
    assert_monovectors(regions[0], 1.0, [False, False, True, False, False, False])
    assert_monovectors(regions[0], 2.0, [False, False, True, False, False, False])
    assert_XYvectors(regions[0], 1.0, [True, True, False, False])
    assert_XZvectors(regions[0], 1.0, [False, False, False, False])
    assert_YZvectors(regions[0], 1.0, [True, False, True, False])
    assert_XYZvectors(
        regions[0], 1.0, [True, True, False, False, True, True, False, False]
    )
    assert isinstance(regions[1], elsa.openmc.Region)
    assert len(regions[1].get_surfaces().values()) == 2
    assert_origin(regions[1], True)
    assert_monovectors(regions[1], 1.0, [True, True, False, False, True, True])
    assert_monovectors(regions[1], 2.0, [True, True, False, False, True, True])
    assert_XYvectors(regions[1], 1.0, [False, False, False, False])
    assert_XZvectors(regions[1], 1.0, [True, True, True, True])
    assert_YZvectors(regions[1], 1.0, [False, False, False, False])
    assert_XYZvectors(
        regions[1], 1.0, [False, False, False, False, False, False, False, False]
    )
    assert isinstance(regions[2], elsa.openmc.Region)
    assert len(regions[2].get_surfaces().values()) == 1
    assert_origin(regions[2], False)
    assert_monovectors(regions[2], 1.0, [False, False, False, True, False, False])
    assert_monovectors(regions[2], 2.0, [False, False, False, True, False, False])
    assert_XYvectors(regions[2], 1.0, [False, False, True, True])
    assert_XZvectors(regions[2], 1.0, [False, False, False, False])
    assert_YZvectors(regions[2], 1.0, [False, True, False, True])
    assert_XYZvectors(
        regions[2], 1.0, [False, False, True, True, False, False, True, True]
    )


def test_ZSlices():
    regions = elsa.MultiRegionGenerator.ZSlices([-0.5, +0.5])
    assert len(regions) == 3
    assert isinstance(regions[0], elsa.openmc.Region)
    assert len(regions[0].get_surfaces().values()) == 1
    assert_origin(regions[0], False)
    assert_monovectors(regions[0], 1.0, [False, False, False, False, True, False])
    assert_monovectors(regions[0], 2.0, [False, False, False, False, True, False])
    assert_XYvectors(regions[0], 1.0, [False, False, False, False])
    assert_XZvectors(regions[0], 1.0, [True, True, False, False])
    assert_YZvectors(regions[0], 1.0, [True, True, False, False])
    assert_XYZvectors(
        regions[0], 1.0, [True, True, True, True, False, False, False, False]
    )
    assert isinstance(regions[1], elsa.openmc.Region)
    assert len(regions[1].get_surfaces().values()) == 2
    assert_origin(regions[1], True)
    assert_monovectors(regions[1], 1.0, [True, True, True, True, False, False])
    assert_monovectors(regions[1], 2.0, [True, True, True, True, False, False])
    assert_XYvectors(regions[1], 1.0, [True, True, True, True])
    assert_XZvectors(regions[1], 1.0, [False, False, False, False])
    assert_YZvectors(regions[1], 1.0, [False, False, False, False])
    assert_XYZvectors(
        regions[1], 1.0, [False, False, False, False, False, False, False, False]
    )
    assert isinstance(regions[2], elsa.openmc.Region)
    assert len(regions[2].get_surfaces().values()) == 1
    assert_origin(regions[2], False)
    assert_monovectors(regions[2], 1.0, [False, False, False, False, False, True])
    assert_monovectors(regions[2], 2.0, [False, False, False, False, False, True])
    assert_XYvectors(regions[2], 1.0, [False, False, False, False])
    assert_XZvectors(regions[2], 1.0, [False, False, True, True])
    assert_YZvectors(regions[2], 1.0, [False, False, True, True])
    assert_XYZvectors(
        regions[2], 1.0, [False, False, False, False, True, True, True, True]
    )


def test_XCylinders():
    regions = elsa.MultiRegionGenerator.XCylinders(0.0, 0.0, 1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [True, True, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_YCylinders():
    regions = elsa.MultiRegionGenerator.YCylinders(0.0, 0.0, 1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, True, True, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ZCylinders():
    regions = elsa.MultiRegionGenerator.ZCylinders(0.0, 0.0, 1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, True, True])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_XCones():
    regions = elsa.MultiRegionGenerator.XCones(0.0, 0.0, 0.0, 1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, False, False, False, False])
    assert_monovectors(region, 2.0, [True, True, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_YCones():
    regions = elsa.MultiRegionGenerator.YCones(0.0, 0.0, 0.0, 1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, False, True, True, False, False])
    assert_monovectors(region, 2.0, [False, False, True, True, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ZCones():
    regions = elsa.MultiRegionGenerator.ZCones(0.0, 0.0, 0.0, 1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, False, False, False, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, True, True])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )
