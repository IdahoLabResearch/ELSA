# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import numpy as np
import elsa
from unittest.mock import patch


# ************************************************************************ Tests
def test_Vector__str__():
    v0 = elsa.sketch.Vector(0.0, 0.0)
    assert v0.__str__() == "(0.0, 0.0)"


def test_get_conic_region():
    p0 = elsa.sketch.Point(0.0, 0.0)
    v0 = elsa.sketch.Vector(1.0, 1.0)
    region = v0.get_conic_region(p0)
    assert len(region.get_surfaces().values()) == 2


def test_get_conic_region_cylinder():
    p0 = elsa.sketch.Point(1.0, 0.0)
    v0 = elsa.sketch.Vector(-1.0, 0.0)
    region = v0.get_conic_region(p0)
    assert len(region.get_surfaces().values()) == 1
    surface = list(region.get_surfaces().values())[0]
    assert isinstance(surface, elsa.openmc.ZCylinder)


def test_get_conic_region_apex_down():
    p0 = elsa.sketch.Point(1.0, 1.0)
    v0 = elsa.sketch.Vector(-1.0, 1.0)
    region = v0.get_conic_region(p0)
    assert len(region.get_surfaces().values()) == 2
    surface0, surface1 = list(region.get_surfaces().values())
    assert isinstance(surface0, elsa.openmc.Plane) or isinstance(
        surface1, elsa.openmc.Plane
    )


def test_cross_product():
    v0 = elsa.sketch.Vector(1.0, 0.0)
    v1 = elsa.sketch.Vector(0.0, 1.0)
    cp = v0.cross_product(v1)
    assert np.isclose(cp, 1.0, rtol=0.0, atol=1.0e-12)


def test_to_tuple():
    x, y = elsa.sketch.Vector(1.0, 0.0).to_tuple()
    assert np.isclose(x, 1.0, rtol=0.0, atol=1.0e-12)
    assert np.isclose(y, 0.0, rtol=0.0, atol=1.0e-12)
