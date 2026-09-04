# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa


# ********************************************************************* Fixtures
@pytest.fixture
def RectLattice2D_setup():
    universe0 = elsa.openmc.Universe()
    lattice = elsa.LatticeManager.RectLattice2D(2.0, "0", [universe0])
    return lattice

@pytest.fixture
def RectLattice2DExtruded_setup():
    universe0 = elsa.openmc.Universe()
    lattice = elsa.LatticeManager.RectLattice2DExtruded(2.0, 2.0, "0", [universe0], nLayers=1)
    return lattice

@pytest.fixture
def HexLattice2D_setup():
    universe0 = elsa.openmc.Universe()
    universe1 = elsa.openmc.Universe()
    lattice = elsa.LatticeManager.HexLattice2D(2.0, " 0 0\n0 0 0\n 0 0", [universe0, universe1])
    return lattice

@pytest.fixture
def HexLattice2D_y_setup():
    universe0 = elsa.openmc.Universe()
    universe1 = elsa.openmc.Universe()
    lattice = elsa.LatticeManager.HexLattice2D(2.0, " 0 \n0 0\n 1 \n0 0\n 0 ", [universe0, universe1])
    return lattice

# ************************************************************************ Tests


def test_RectLattice2D(RectLattice2D_setup):
    assert isinstance(RectLattice2D_setup, elsa.openmc.RectLattice)
    assert RectLattice2D_setup.pitch == (2.0, 2.0)
    assert len(RectLattice2D_setup.universes) == 1

def test_RectLattice2DExtruded(RectLattice2DExtruded_setup):
    assert isinstance(RectLattice2DExtruded_setup, elsa.openmc.RectLattice)
    assert RectLattice2DExtruded_setup.pitch == (2.0, 2.0, 2.0)
    assert len(RectLattice2DExtruded_setup.universes) == 1

def test_HexLattice2D(HexLattice2D_setup):
    assert isinstance(HexLattice2D_setup, elsa.openmc.HexLattice)
    assert HexLattice2D_setup.pitch == (2.0,)
    assert len(HexLattice2D_setup.universes) == 2

def test_HexLattice2D_y(HexLattice2D_y_setup):
    assert isinstance(HexLattice2D_y_setup, elsa.openmc.HexLattice)
    assert HexLattice2D_y_setup.pitch == (2.0,)
    assert len(HexLattice2D_y_setup.universes) == 2
