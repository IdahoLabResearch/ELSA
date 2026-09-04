# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa

# ************************************************************************ Tests


def test_from_universe_and_region(universe_init, region_init):
    with pytest.raises(TypeError):
        elsa.GeometryManager.from_universe_and_region(None, region_init)
    with pytest.raises(TypeError):
        elsa.GeometryManager.from_universe_and_region(universe_init, None)
    geometry1 = elsa.GeometryManager.from_universe_and_region(
        universe_init, region_init
    )
    assert isinstance(geometry1, elsa.openmc.Geometry)


def test_universe_only(universe_init):
    with pytest.raises(TypeError):
        elsa.GeometryManager.universe_only(None)
    geometry = elsa.GeometryManager.universe_only(universe_init)
    assert isinstance(geometry, elsa.openmc.Geometry)
