# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
import xml.etree.ElementTree as ET

# ************************************************************* Helper functions


def reset_all():
    elsa.openmc.Material.next_id = 1
    elsa.openmc.Material.used_ids = set()
    elsa.openmc.Surface.next_id = 1
    elsa.openmc.Surface.used_ids = set()
    elsa.openmc.Cell.next_id = 1
    elsa.openmc.Cell.used_ids = set()
    elsa.EParameter.next_id = 1
    elsa.EParameter.used_ids = set()
    elsa.openmc.UniverseBase.next_id = 1
    elsa.openmc.UniverseBase.used_ids = set()
    elsa.openmc.Lattice.next_id = 1
    elsa.openmc.Lattice.used_ids = set()


# ********************************************************************* Fixtures


# ************************************************************************ Tests


def test_load_model():
    reset_all()
    geometry, materials, parameters = elsa.ModelManager.load_model(
        "tests/unit_tests/model.xml"
    )
    assert isinstance(geometry, elsa.EGeometry)
    assert isinstance(materials, elsa.EMaterials)
    assert isinstance(parameters, elsa.EParameters)


def test_load_model_twice():
    reset_all()
    geometry, materials, parameters = elsa.ModelManager.load_model(
        "tests/unit_tests/model.xml"
    )
    geometry, materials, parameters = elsa.ModelManager.load_model(
        "tests/unit_tests/model.xml", materials, parameters
    )
    assert isinstance(geometry, elsa.EGeometry)
    assert isinstance(materials, elsa.EMaterials)
    assert isinstance(parameters, elsa.EParameters)


def test_load_model_not_id_agnostic():
    reset_all()
    geometry, materials, parameters = elsa.ModelManager.load_model(
        "tests/unit_tests/model.xml",
        ID_agnostic=False,
        unique_material_names=False,
        unique_parameter_names=False,
    )
    assert isinstance(geometry, elsa.EGeometry)
    assert isinstance(materials, elsa.EMaterials)
    assert isinstance(parameters, elsa.EParameters)


def test_load_model():
    reset_all()
    geometries, materials, parameters = elsa.ModelManager.load_models(
        ["tests/unit_tests/model.xml"]
    )
    assert len(geometries) == 1
    geometry = geometries[0]
    assert isinstance(geometry, elsa.EGeometry)
    assert isinstance(materials, elsa.EMaterials)
    assert isinstance(parameters, elsa.EParameters)


def test_load_root():
    reset_all()
    universe, materials, parameters = elsa.ModelManager.load_root(
        "tests/unit_tests/model.xml"
    )
    assert isinstance(universe, elsa.openmc.Universe)
    assert isinstance(materials, elsa.EMaterials)
    assert isinstance(parameters, elsa.EParameters)


def test_load_roots():
    reset_all()
    universes, materials, parameters = elsa.ModelManager.load_roots(
        ["tests/unit_tests/model.xml"]
    )
    assert len(universes) == 1
    universe = universes[0]
    assert isinstance(universe, elsa.openmc.Universe)
    assert isinstance(materials, elsa.EMaterials)
    assert isinstance(parameters, elsa.EParameters)


def test_load_geometry_error():
    with pytest.raises(ValueError):
        elsa.ModelManager.load_model("tests/unit_tests/model_err.xml")
