# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa


# ********************************************************************* Fixtures
@pytest.fixture
def universe_base():
    sphere = elsa.openmc.Sphere(x0=1.0, y0=0.0, z0=0.0, r=0.001)
    cell1 = elsa.openmc.Cell(name="target", region=-sphere)
    cell2 = elsa.openmc.Cell(region=+sphere)
    universe = elsa.openmc.Universe(cells=[cell1, cell2])
    return universe


# ************************************************************************ Tests


def test_universe_base(universe_base):
    assert isinstance(universe_base, elsa.openmc.Universe)
    assert universe_base.find((0.0, 0.0, 0.0))[-1].name == ""
    assert universe_base.find((1.0, 0.0, 0.0))[-1].name == "target"


def test_translate(universe_base):
    newUniverse = elsa.UniverseManager.translate(
        universe_base, translation=(0.0, 0.0, 1.0)
    )
    assert isinstance(newUniverse, elsa.openmc.Universe)
    assert newUniverse.find((1.0, 0.0, 0.0))[-1].name == ""
    assert newUniverse.find((1.0, 0.0, 1.0))[-1].name == "target"


def test_rotate(universe_base):
    newUniverse = elsa.UniverseManager.rotate(universe_base, rotation=(0.0, 0.0, 90.0))
    assert isinstance(newUniverse, elsa.openmc.Universe)
    assert newUniverse.find((0.0, 0.0, 0.0))[-1].name == ""
    assert newUniverse.find((1.0, 0.0, 0.0))[-1].name == ""
    assert newUniverse.find((0.0, 1.0, 0.0))[-1].name == "target"


def test_axis_rotate(universe_base):
    newUniverse = elsa.UniverseManager.axis_rotate(
        universe_base, 90.0, axis_vector=(0.0, 0.0, 1.0)
    )
    assert isinstance(newUniverse, elsa.openmc.Universe)
    assert newUniverse.find((0.0, 0.0, 0.0))[-1].name == ""
    assert newUniverse.find((1.0, 0.0, 0.0))[-1].name == ""
    assert newUniverse.find((0.0, 1.0, 0.0))[-1].name == "target"


def test_axis_rotate_on_origin(universe_base):
    newUniverse = elsa.UniverseManager.axis_rotate(
        universe_base, 90.0, axis_vector=(0.0, 0.0, 1.0), axis_origin=(1.0, 0.0, 0.0)
    )
    assert isinstance(newUniverse, elsa.openmc.Universe)
    assert newUniverse.find((0.0, 0.0, 0.0))[-1].name == ""
    assert newUniverse.find((1.0, 0.0, 0.0))[-1].name == "target"
    assert newUniverse.find((0.0, 1.0, 0.0))[-1].name == ""


def test_axis_rotate_norm_error(universe_base):
    with pytest.raises(ValueError, match=f"axis_vector must be a non-zero vector."):
        newUniverse = elsa.UniverseManager.axis_rotate(
            universe_base, 90.0, axis_vector=(0.0, 0.0, 0.0)
        )
