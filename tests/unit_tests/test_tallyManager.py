# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa

# ************************************************************************ Tests


def test_CustomTally(geometry_init):
    tally = elsa.TallyManager.CustomFiltersTally()
    assert isinstance(tally, elsa.openmc.Tally)
    assert len(tally.scores) == 1
    assert len(tally.filters) == 0


def test_CellTally(geometry_init):
    cell = geometry_init.get("cell1")
    tally = elsa.TallyManager.CellTally(["flux"], cell)
    assert isinstance(tally, elsa.openmc.Tally)
    assert isinstance(tally.filters[0], elsa.openmc.CellFilter)
    assert len(tally.filters[0].bins) == 1


def test_EnergyTally():
    tally = elsa.TallyManager.EnergyTally(["flux"])
    assert isinstance(tally, elsa.openmc.Tally)
    assert isinstance(tally.filters[0], elsa.openmc.EnergyFilter)
    assert len(tally.filters[0].bins) == 1


def test_RectilinearMeshTally():
    tally = elsa.TallyManager.RectilinearMeshTally(["flux"])
    assert isinstance(tally, elsa.openmc.Tally)
    assert isinstance(tally.filters[0], elsa.openmc.MeshFilter)
    assert len(tally.filters[0].mesh.x_grid) == 2
    assert len(tally.filters[0].mesh.y_grid) == 2
    assert len(tally.filters[0].mesh.z_grid) == 2


def test_RegularRectilinearMeshTally():
    tally = elsa.TallyManager.RegularRectilinearMeshTally(["flux"])
    assert isinstance(tally, elsa.openmc.Tally)
    assert isinstance(tally.filters[0], elsa.openmc.MeshFilter)
    assert len(tally.filters[0].mesh.x_grid) == 11
    assert len(tally.filters[0].mesh.y_grid) == 11
    assert len(tally.filters[0].mesh.z_grid) == 11


def test_CylindricalMeshTally():
    tally = elsa.TallyManager.CylindricalMeshTally(["flux"])
    assert isinstance(tally, elsa.openmc.Tally)
    assert isinstance(tally.filters[0], elsa.openmc.MeshFilter)
    assert len(tally.filters[0].mesh.r_grid) == 2
    assert len(tally.filters[0].mesh.phi_grid) == 2
    assert len(tally.filters[0].mesh.z_grid) == 2

def test_EnergyAndCellTally():
    tally = elsa.TallyManager.EnergyAndCellTally(["flux"], [1e-5, 2.e+7], elsa.openmc.Cell())
    assert isinstance(tally, elsa.openmc.Tally)
    assert isinstance(tally.filters[0], elsa.openmc.CellFilter)
    assert isinstance(tally.filters[1], elsa.openmc.EnergyFilter)
    assert len(tally.filters[1].bins) == 1
