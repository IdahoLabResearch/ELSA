# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
from _misc import *


# ************************************************************************ Tests
def test_XRectangles():
    regions = elsa.MultiRegionGenerator.XRectangles(-1.0, +1.0, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_YRectangles():
    regions = elsa.MultiRegionGenerator.YRectangles(-1.0, +1.0, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_ZRectangles():
    regions = elsa.MultiRegionGenerator.ZRectangles(-1.0, +1.0, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_Boxes():
    regions = elsa.MultiRegionGenerator.Boxes(-1.0, +1.0, -1.0, +1.0, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_OptionalBoxes():
    regions = elsa.MultiRegionGenerator.OptionalBoxes(
        -1.0, +1.0, -1.0, +1.0, -1.0, +1.0
    )
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def tests_Spheres():
    regions = elsa.MultiRegionGenerator.Spheres(0.0, 0.0, 0.0, 1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_XLayers():
    regions = elsa.MultiRegionGenerator.XLayers(-1.0, +1)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_YLayers():
    regions = elsa.MultiRegionGenerator.YLayers(-1.0, +1)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_ZLayers():
    regions = elsa.MultiRegionGenerator.ZLayers(-1.0, +1)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_XRods():
    regions = elsa.MultiRegionGenerator.XRods(0.0, 0.0, 1.0, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_YRods():
    regions = elsa.MultiRegionGenerator.YRods(0.0, 0.0, 1.0, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_ZRods():
    regions = elsa.MultiRegionGenerator.ZRods(0.0, 0.0, 1.0, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_Rods():
    regions = elsa.MultiRegionGenerator.Rods(0.05, 0.05, 0.05, -1.1, -1.1, -1.1, 0.1)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_XRodsHollow():
    regions = elsa.MultiRegionGenerator.XRodsHollow(0.0, 0.0, 0.9, 1.1, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_YRodsHollow():
    regions = elsa.MultiRegionGenerator.YRodsHollow(0.0, 0.0, 0.9, 1.1, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_ZRodsHollow():
    regions = elsa.MultiRegionGenerator.ZRodsHollow(0.0, 0.0, 0.9, 1.1, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_XTruncatedCones():
    regions = elsa.MultiRegionGenerator.XTruncatedCones(0.0, 0.0, 0.9, 1.1, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_YTruncatedCones():
    regions = elsa.MultiRegionGenerator.YTruncatedCones(0.0, 0.0, 0.9, 1.1, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_ZTruncatedCones():
    regions = elsa.MultiRegionGenerator.ZTruncatedCones(0.0, 0.0, 0.9, 1.1, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_XHexagons():
    regions = elsa.MultiRegionGenerator.XHexagons(0.0, 0.0, 1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_YHexagons():
    regions = elsa.MultiRegionGenerator.YHexagons(0.0, 0.0, 1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_ZHexagons():
    regions = elsa.MultiRegionGenerator.ZHexagons(0.0, 0.0, 1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_XHexagonsExtruded():
    regions = elsa.MultiRegionGenerator.XHexagonsExtruded(0.0, 0.0, 1.0, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_YHexagonsExtruded():
    regions = elsa.MultiRegionGenerator.YHexagonsExtruded(0.0, 0.0, 1.0, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_ZHexagonsExtruded():
    regions = elsa.MultiRegionGenerator.ZHexagonsExtruded(0.0, 0.0, 1.0, -1.0, +1.0)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_XOctagons():
    regions = elsa.MultiRegionGenerator.XOctagons(0.0, 0.0, 1.0, 1.1)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_YOctagons():
    regions = elsa.MultiRegionGenerator.YOctagons(0.0, 0.0, 1.0, 1.1)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_ZOctagons():
    regions = elsa.MultiRegionGenerator.ZOctagons(0.0, 0.0, 1.0, 1.1)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_XOctagonsExtruded():
    regions = elsa.MultiRegionGenerator.XOctagonsExtruded(
        0.0, 0.0, 1.0, 1.1, -1.0, +1.0
    )
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_YOctagonsExtruded():
    regions = elsa.MultiRegionGenerator.YOctagonsExtruded(
        0.0, 0.0, 1.0, 1.1, -1.0, +1.0
    )
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_ZOctagonsExtruded():
    regions = elsa.MultiRegionGenerator.ZOctagonsExtruded(
        0.0, 0.0, 1.0, 1.1, -1.0, +1.0
    )
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)
