# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
from _misc import *


# ********************************************************************* Fixtures
@pytest.fixture
def Sphere():
    return -elsa.openmc.Sphere(0.0, 0.0, 0.0, 1.0)


@pytest.fixture
def Box():
    return elsa.RegionGenerator.Box(0.0, 1.0, 0.0, 1.0, 0.0, 1.0)


# ************************************************************************ Tests


def test_Add(Box, Sphere):
    region = elsa.CombineRegionGenerator.Add(Sphere, Box)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 7
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, True])
    assert_XZvectors(region, 1.0, [False, False, False, True])
    assert_YZvectors(region, 1.0, [False, False, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, True]
    )


def test_Add_base_None(Box):
    region = elsa.CombineRegionGenerator.Add(None, Box)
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


def test_Add_part_None(Sphere):
    region = elsa.CombineRegionGenerator.Add(Sphere, None)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_Remove(Sphere, Box):
    region = elsa.CombineRegionGenerator.Remove(Sphere, Box)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 7
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_Remove_None():
    region = elsa.CombineRegionGenerator.Remove(None, None)
    assert region is None


def test_Remove_base_None(Box):
    region = elsa.CombineRegionGenerator.Remove(None, Box)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 6
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [True, True, True, True, True, True])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(region, 1.0, [True, True, True, True, True, True, True, True])


def test_Remove_part_None(Sphere):
    region = elsa.CombineRegionGenerator.Remove(Sphere, None)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_Merge(Sphere, Box):
    region = elsa.CombineRegionGenerator.Merge([Sphere, Box])
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 7
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, True])
    assert_XZvectors(region, 1.0, [False, False, False, True])
    assert_YZvectors(region, 1.0, [False, False, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, True]
    )


def test_AddMerge(Sphere, Box):
    region = elsa.CombineRegionGenerator.AddMerge(Sphere, [Box])
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 7
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, True])
    assert_XZvectors(region, 1.0, [False, False, False, True])
    assert_YZvectors(region, 1.0, [False, False, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, True]
    )


def test_RemoveMerge(Sphere, Box):
    region = elsa.CombineRegionGenerator.RemoveMerge(Sphere, [Box])
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 7
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )
