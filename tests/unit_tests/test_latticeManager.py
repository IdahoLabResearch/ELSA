import pytest
import elsa


# ********************************************************************* Fixtures
@pytest.fixture
def RectLattice2D_setup():
    universe0 = elsa.openmc.Universe()
    lattice = elsa.LatticeManager.RectLattice2D(2.0, "0", [universe0])
    return lattice


# ************************************************************************ Tests


def test_RectLattice2D(RectLattice2D_setup):
    assert isinstance(RectLattice2D_setup, elsa.openmc.RectLattice)
    assert RectLattice2D_setup.pitch == (2.0, 2.0)
    assert len(RectLattice2D_setup.universes) == 1
