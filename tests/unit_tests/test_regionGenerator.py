# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
from _misc import *

# ************************************************************************ Tests


def test_WorldBox():
    region = elsa.RegionGenerator.WorldBox(-1.0, +1.0, -1.0, +1.0, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 6
    for surface in surfaces:
        assert surface.boundary_type == "vacuum"
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(region, 1.0, [True, True, True, True, True, True, True, True])


def test_WorldSphere():
    region = elsa.RegionGenerator.WorldSphere()
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    for surface in surfaces:
        assert surface.boundary_type == "vacuum"
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_XWorldCan():
    region = elsa.RegionGenerator.XWorldCan()
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    for surface in surfaces:
        assert surface.boundary_type == "vacuum"
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_YWorldCan():
    region = elsa.RegionGenerator.YWorldCan()
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    for surface in surfaces:
        assert surface.boundary_type == "vacuum"
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ZWorldCan():
    region = elsa.RegionGenerator.ZWorldCan()
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    for surface in surfaces:
        assert surface.boundary_type == "vacuum"
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_XRectangle():
    region = elsa.RegionGenerator.XRectangle(-1.0, +1.0, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 4
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [True, True, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(region, 1.0, [True, True, True, True, True, True, True, True])


def test_YRectangle():
    region = elsa.RegionGenerator.YRectangle(-1.0, +1.0, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 4
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, True, True, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(region, 1.0, [True, True, True, True, True, True, True, True])


def test_ZRectangle():
    region = elsa.RegionGenerator.ZRectangle(-1.0, +1.0, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 4
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, True, True])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(region, 1.0, [True, True, True, True, True, True, True, True])


def test_Box():
    region = elsa.RegionGenerator.Box(-1.0, +1.0, -1.0, +1.0, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 6
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(region, 1.0, [True, True, True, True, True, True, True, True])

def test_BoxParametric():
    region = elsa.RegionGenerator.BoxParametric(2.,2.,2.,(0.,0.,0.))
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 6
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(region, 1.0, [True, True, True, True, True, True, True, True])

def test_OptionalBox():
    region = elsa.RegionGenerator.OptionalBox(-1.0, +1.0, -1.0, +1.0, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 6
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(region, 1.0, [True, True, True, True, True, True, True, True])


def test_XLayer():
    region = elsa.RegionGenerator.XLayer(-1.0, +1)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 2
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, True, True, True, True])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(region, 1.0, [True, True, True, True, True, True, True, True])


def test_YLayer():
    region = elsa.RegionGenerator.YLayer(-1.0, +1)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 2
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [True, True, False, False, True, True])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(region, 1.0, [True, True, True, True, True, True, True, True])


def test_ZLayer():
    region = elsa.RegionGenerator.ZLayer(-1.0, +1)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 2
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [True, True, True, True, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(region, 1.0, [True, True, True, True, True, True, True, True])


def test_XRod():
    region = elsa.RegionGenerator.XRod(0.0, 0.0, 1.0, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_YRod():
    region = elsa.RegionGenerator.YRod(0.0, 0.0, 1.0, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ZRod():
    region = elsa.RegionGenerator.ZRod(0.0, 0.0, 1.0, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )

def test_XRodParametric():
    region = elsa.RegionGenerator.XRodParametric(1., 2., (0.,0.,0.))
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_YRod():
    region = elsa.RegionGenerator.YRodParametric(1., 2., (0.,0.,0.))
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ZRod():
    region = elsa.RegionGenerator.ZRodParametric(1., 2., (0.,0.,0.))
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )

def test_Rod():
    region = elsa.RegionGenerator.Rod(-0.05, -0.05, -0.05, 1.1, 1.1, 1.1, 0.1)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, False, False, False, False, False])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, True]
    )


def test_Rod_vertical():
    region = elsa.RegionGenerator.Rod(0.0, 0.0, 0.0, 0.0, 0.0, 1.1, 0.1)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, False, False, False, False, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_RodNeg():
    region = elsa.RegionGenerator.Rod(0.05, 0.05, 0.05, -1.1, -1.1, -1.1, 0.1)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [False, False, False, False, False, False])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [True, False, False, False, False, False, False, False]
    )


def test_XRodHollow():
    region = elsa.RegionGenerator.XRodHollow(0.0, 0.0, 0.9, 1.1, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 4
    assert_origin(region, False)
    assert_monovectors(region, 1.0, [False, False, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_YRodHollow():
    region = elsa.RegionGenerator.YRodHollow(0.0, 0.0, 0.9, 1.1, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 4
    assert_origin(region, False)
    assert_monovectors(region, 1.0, [True, True, False, False, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ZRodHollow():
    region = elsa.RegionGenerator.ZRodHollow(0.0, 0.0, 0.9, 1.1, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 4
    assert_origin(region, False)
    assert_monovectors(region, 1.0, [True, True, True, True, False, False])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_XStitchedRods():
    region = elsa.RegionGenerator.XStitchedRods(0.0, 0.0, [0.5, 1.0], [-1.0, 0.0, +1.0])
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 5
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, True, False, True])
    assert_XZvectors(region, 1.0, [False, True, False, True])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_YStitchedRods():
    region = elsa.RegionGenerator.YStitchedRods(0.0, 0.0, [0.5, 1.0], [-1.0, 0.0, +1.0])
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 5
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, True, True])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, True, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ZStitchedRods():
    region = elsa.RegionGenerator.ZStitchedRods(0.0, 0.0, [0.5, 1.0], [-1.0, 0.0, +1.0])
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 5
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, True, True])
    assert_YZvectors(region, 1.0, [False, False, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_XTruncatedCone():
    region = elsa.RegionGenerator.XTruncatedCone(0.0, 0.0, 0.9, 1.1, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, True, False, True])
    assert_XZvectors(region, 1.0, [False, True, False, True])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_YTruncatedCone():
    region = elsa.RegionGenerator.YTruncatedCone(0.0, 0.0, 0.9, 1.1, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, True, True])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [False, True, False, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ZTruncatedCone():
    region = elsa.RegionGenerator.ZTruncatedCone(0.0, 0.0, 0.9, 1.1, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 3
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [False, False, True, True])
    assert_YZvectors(region, 1.0, [False, False, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_XOctagon():
    region = elsa.RegionGenerator.XOctagon(0.0, 0.0, 1.0, 1.1)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 8
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [True, True, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_YOctagon():
    region = elsa.RegionGenerator.YOctagon(0.0, 0.0, 1.0, 1.1)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 8
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, True, True, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ZOctagon():
    region = elsa.RegionGenerator.ZOctagon(0.0, 0.0, 1.0, 1.1)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 8
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, True, True])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_XOctagonExtruded():
    region = elsa.RegionGenerator.XOctagonExtruded(0.0, 0.0, 1.0, 1.1, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 10
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [False, False, False, False])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_YOctagonExtruded():
    region = elsa.RegionGenerator.YOctagonExtruded(0.0, 0.0, 1.0, 1.1, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 10
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [False, False, False, False])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ZOctagonExtruded():
    region = elsa.RegionGenerator.ZOctagonExtruded(0.0, 0.0, 1.0, 1.1, -1.0, +1.0)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 10
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [False, False, False, False])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ConvexHull_simple():
    xCoordinates = [1.0, 0.0, 0.0, 0.0]
    yCoordinates = [0.0, 1.0, 0.0, 0.0]
    zCoordinates = [0.0, 0.0, 1.0, 0.0]
    region = elsa.RegionGenerator.ConvexHull(xCoordinates, yCoordinates, zCoordinates)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 4


def test_ConvexHull_complex():
    xCoordinates = [-1.0, +1.0, -1.0, +1.0, -1.0, +1.0, -1.0, +1.0, 0.0, 0.0, 0.0, 0.0]
    yCoordinates = [-1.0, -1.0, +1.0, +1.0, 0.0, 0.0, 0.0, 0.0, -1.0, +1.0, -1.0, +1.0]
    zCoordinates = [0.0, 0.0, 0.0, 0.0, -1.0, -1.0, +1.0, +1.0, -1.0, -1.0, +1.0, +1.0]
    region = elsa.RegionGenerator.ConvexHull(xCoordinates, yCoordinates, zCoordinates)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 14
    assert_origin(region, True)
    assert_monovectors(region, 1.0, [True, True, True, True, True, True])
    assert_monovectors(region, 2.0, [False, False, False, False, False, False])
    assert_XYvectors(region, 1.0, [True, True, True, True])
    assert_XZvectors(region, 1.0, [True, True, True, True])
    assert_YZvectors(region, 1.0, [True, True, True, True])
    assert_XYZvectors(
        region, 1.0, [False, False, False, False, False, False, False, False]
    )


def test_ConvexHull_redundant_points():
    xCoordinates = [-1.0, +1.0, -1.0, +1.0, -1.0, +1.0, -1.0, +1.0, 0.0, 0.0, 0.0, 0.0]
    yCoordinates = [-1.0, -1.0, +1.0, +1.0, 0.0, 0.0, 0.0, 0.0, -1.0, -1.0, +1.0, +1.0]
    zCoordinates = [0.0, 0.0, 0.0, 0.0, -1.0, -1.0, +1.0, +1.0, -1.0, -1.0, +1.0, +1.0]
    with pytest.raises(ValueError):
        elsa.RegionGenerator.ConvexHull(xCoordinates, yCoordinates, zCoordinates)
