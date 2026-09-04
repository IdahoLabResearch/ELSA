# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
from unittest.mock import patch


# ********************************************************************* Fixtures
@pytest.fixture
def statepoint():
    return elsa.EStatePoint("tests/unit_tests/estatepoint.h5")

@pytest.fixture
def statepoint2():
    return elsa.EStatePoint("tests/unit_tests/estatepoint2.h5")

# ************************************************************************ Tests.
def test_print_tallies_infos(statepoint):
    with patch("builtins.print"):
        statepoint.print_tallies_infos()


def test_get_scalar_value(statepoint2):
    result = statepoint2.get_scalar_value(2)
    assert isinstance(result, dict)
    assert isinstance(result["mean"], float)
    assert isinstance(result["std. dev."], float)


def test_get_energy_values(statepoint):
    results = statepoint.get_energy_values(1)
    assert len(results) == 1
    result = results[0]
    assert result["filters"]["nuclide"] == "total"
    assert result["filters"]["score"] == "flux"


def test_get_energy_values_energy_normalization(statepoint):
    results = statepoint.get_energy_values(1, normalisation="energy")
    assert len(results) == 1
    result = results[0]
    assert result["filters"]["nuclide"] == "total"
    assert result["filters"]["score"] == "flux"


def test_get_energy_values_lethargy_normalization(statepoint):
    results = statepoint.get_energy_values(1, normalisation="lethargy")
    assert len(results) == 1
    result = results[0]
    assert result["filters"]["nuclide"] == "total"
    assert result["filters"]["score"] == "flux"


def test_get_mesh(statepoint):
    mesh = statepoint.get_mesh(2)
    assert isinstance(mesh, elsa.openmc.RectilinearMesh)
    assert len(mesh.x_grid) == 2
    assert len(mesh.y_grid) == 2
    assert len(mesh.z_grid) == 2


def test_get_mesh_warning(statepoint):
    with pytest.warns(UserWarning, match="No MeshFilter found. Will return 'None'."):
        mesh = statepoint.get_mesh(1)
    assert mesh is None


def test_get_mesh_values(statepoint):
    results = statepoint.get_mesh_values(2)
    assert len(results) == 1
    result = results[0]
    assert result["filters"]["nuclide"] == "total"
    assert result["filters"]["score"] == "flux"
