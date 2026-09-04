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
    regions = elsa.MultiCombineGenerator.Adds(Sphere, Box)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_Remove(Sphere, Box):
    regions = elsa.MultiCombineGenerator.Removes(Sphere, Box)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)
