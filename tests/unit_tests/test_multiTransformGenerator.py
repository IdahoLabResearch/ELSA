# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
from _misc import *


# ********************************************************************* Fixtures
@pytest.fixture
def Sphere():
    return -elsa.openmc.Sphere(x0=1.0, y0=0.0, z0=0.0, r=0.001)


# ************************************************************************ Tests


def test_Translates(Sphere):
    regions = elsa.MultiTransformGenerator.Translates(Sphere)
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)


def test_AxisRotates(Sphere):
    regions = elsa.MultiTransformGenerator.AxisRotates(
        Sphere,
        angle_in_deg=90.0,
        axis_origin=(0.0, 0.0, 0.0),
        axis_vector=(0.0, 0.0, 1.0),
    )
    assert len(regions) == 1
    region = regions[0]
    assert isinstance(region, elsa.openmc.Region)
