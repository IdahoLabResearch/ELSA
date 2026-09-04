# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
import xml.etree.ElementTree as ET


# ********************************************************************* Fixtures
@pytest.fixture
def EGeometry_init():
    return elsa.EGeometry()


@pytest.fixture
def EGeometry_setup():
    cell1 = elsa.openmc.Cell(name="cell1")
    cell2 = elsa.openmc.Cell(name="cell2")
    cell3 = elsa.openmc.Cell(name="cell1")  # Duplicate name
    universe = elsa.openmc.Universe(cells=[cell1, cell2, cell3])
    geometry = elsa.EGeometry(root=universe)
    return geometry


# ************************************************************************ Tests
def test_EGeometry_init(EGeometry_init):
    geometry = EGeometry_init
    assert geometry.merge_surfaces == False
    assert geometry.surface_precision == 10
    assert geometry.root_universe is None


def test_EGeometry_get(EGeometry_setup):
    geometry = EGeometry_setup
    with pytest.warns(
        UserWarning, match="EGeometry have found at least 2 cells with name: 'cell1'."
    ):
        eParameter0 = geometry.get("cell1")
    eParameter1 = geometry.get("cell2")
    with pytest.warns(
        UserWarning, match="EGeometry have found no cell with name: 'none'."
    ):
        eParameter2 = geometry.get("none")
    assert eParameter0 is not None
    assert eParameter1 is not None
    assert eParameter2 is None
