# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
from _misc import *


# ********************************************************************* Fixtures
@pytest.fixture
def Sphere():
    return -elsa.openmc.Sphere(x0=1.0, y0=0.0, z0=0.0, r=0.001)


# ************************************************************************ Tests


def test_Translate(Sphere):
    region = elsa.TransformRegionGenerator.Translate(Sphere)
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    assert is_in_region((1.0, 0.0, 0.0), Sphere)
    assert not is_in_region((1.0, 0.0, 1.0), Sphere)
    assert not is_in_region((1.0, 0.0, 0.0), region)
    assert is_in_region((1.0, 0.0, 1.0), region)


def test_rotate(Sphere):
    region = Sphere.rotate((0.0, 0.0, 90.0))
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    assert is_in_region((1.0, 0.0, 0.0), Sphere)
    assert not is_in_region((0.0, 1.0, 0.0), Sphere)
    assert not is_in_region((1.0, 0.0, 0.0), region)
    assert is_in_region((0.0, 1.0, 0), region)


def test_AxisRotate(Sphere):
    region = elsa.TransformRegionGenerator.AxisRotate(
        Sphere,
        angle_in_deg=90.0,
        axis_origin=(0.0, 0.0, 0.0),
        axis_vector=(0.0, 0.0, 1.0),
    )
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    assert is_in_region((1.0, 0.0, 0.0), Sphere)
    assert not is_in_region((0.0, 1.0, 0.0), Sphere)
    assert not is_in_region((1.0, 0.0, 0.0), region)
    assert is_in_region((0.0, 1.0, 0), region)


def test_AxisRotate_on_origin(Sphere):
    region = elsa.TransformRegionGenerator.AxisRotate(
        Sphere,
        angle_in_deg=90.0,
        axis_origin=(1.0, 0.0, 0.0),
        axis_vector=(0.0, 0.0, 1.0),
    )
    assert isinstance(region, elsa.openmc.Region)
    surfaces = region.get_surfaces().values()
    assert len(surfaces) == 1
    assert is_in_region((1.0, 0.0, 0.0), Sphere)
    assert not is_in_region((0.0, 1.0, 0), Sphere)
    assert is_in_region((1.0, 0.0, 0), region)
    assert not is_in_region((0.0, 1.0, 0), region)


def test_AxisRotate_error(Sphere):
    with pytest.raises(ValueError, match=f"axis_vector must have non-zero length."):
        region = elsa.TransformRegionGenerator.AxisRotate(
            Sphere,
            angle_in_deg=90.0,
            axis_origin=(1.0, 0.0, 0.0),
            axis_vector=(0.0, 0.0, 0.0),
        )
