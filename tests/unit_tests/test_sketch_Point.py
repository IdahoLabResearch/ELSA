# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import numpy as np
import elsa
from unittest.mock import patch


# ************************************************************************ Tests
def test_Point__str__():
    p0 = elsa.sketch.Point(0.0, 0.0)
    assert p0.__str__() == "(0.0, 0.0)"


def test_Point_equals():
    p0 = elsa.sketch.Point(0.0, 0.0)
    p1 = elsa.sketch.Point(0.0, 0.0)
    assert p0.equals(p1)


def test_Point_distance_to():
    p0 = elsa.sketch.Point(0.0, 0.0)
    p1 = elsa.sketch.Point(1.0, 1.0)
    assert np.isclose(p0.distance_to(p1), 2**0.5, rtol=0.0, atol=1.0e-12)


def test_Point_get_barycenter_with():
    p0 = elsa.sketch.Point(0.0, 0.0)
    p1 = elsa.sketch.Point(1.0, 1.0)
    barycenter = elsa.sketch.Point(0.5, 0.5)
    assert p0.get_barycenter_with(p1).equals(barycenter)


def test_Point_get_translated_point():
    p0 = elsa.sketch.Point(0.0, 0.0)
    v = elsa.sketch.Vector(1.0, 1.0)
    p1 = elsa.sketch.Point(1.0, 1.0)
    assert p0.get_translated_point(v).equals(p1)
