# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa


# ************************************************************* Helper functions
def reset_Material():
    elsa.openmc.Material.next_id = 1
    elsa.openmc.Material.used_ids = set()


def reset_cell():
    elsa.openmc.Cell.next_id = 1
    elsa.openmc.Cell.used_ids = set()


# ********************************************************************* Fixtures
@pytest.fixture
def fill():
    reset_Material()
    return elsa.EMaterial()


@pytest.fixture
def region():
    return elsa.RegionGenerator.ZRod()


# ************************************************************************ Tests
def test_make_cell(fill, region):
    mainsub = elsa.Submodel()
    submodel1 = elsa.Submodel()
    submodel1.cells_dict = {1: elsa.openmc.Cell()}
    elsa.submodel._make_cell(mainsub, None, "", submodel1, None)
    submodel2 = elsa.Submodel()
    submodel2.cells_dict = {2: elsa.openmc.Cell(fill=fill, region=region)}
    elsa.submodel._make_cell(mainsub, None, "", submodel2, region)


def test_HomogeneousSubmodel(fill):
    homogeneous = elsa.HomogeneousSubmodel(
        fill=fill, name_cell="cell", name_submodel="homogeneous"
    )
    assert isinstance(homogeneous, elsa.Submodel)


def test_OnionSubmodel(fill, region):
    onion = elsa.OnionSubmodel(fills=[fill, fill, fill], regions=[region, region])
    assert isinstance(onion, elsa.Submodel)


def test_PeasSubmodel(fill, region):
    pea = elsa.PeasSubmodel(
        fills=[fill], regions=[region], main_fill=fill, name_submodel="pea"
    )
    assert isinstance(pea, elsa.Submodel)


def test_OnionSubmodel_no_main_cell(fill, region):
    reset_cell()
    onion = elsa.OnionSubmodel(fills=[fill], regions=[region], no_outer_cell=True)
    assert isinstance(onion, elsa.Submodel)


def test_OnionSubmodel_catch_warning(fill, region):
    reset_cell()
    homogeneous = elsa.HomogeneousSubmodel(
        fill=fill, name_cell="cell", name_submodel="homogeneous"
    )
    with pytest.warns(
        UserWarning,
        match="Using Submodel as a filler is ID agnostic. ID provided: '2' will not be used.",
    ):
        elsa.OnionSubmodel(fills=[homogeneous, fill], regions=[region], ids_cell=[2, 3])
