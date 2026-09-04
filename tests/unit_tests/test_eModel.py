# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa


# ********************************************************************* Fixtures
@pytest.fixture
def EModel_init():
    return elsa.EModel()


@pytest.fixture
def EModel_setup():
    cyl = elsa.openmc.ZCylinder()
    zP1 = elsa.openmc.ZPlane()
    zP2 = elsa.openmc.ZPlane()
    xT = elsa.openmc.XTorus()
    yT = elsa.openmc.YTorus()
    zT = elsa.openmc.ZTorus()
    aT = elsa.openmc.ZTorus()
    cell = elsa.openmc.Cell(
        region=+zP1 & -cyl & +zP2 & ((-xT & +yT | -zT) | ~(-xT & +yT | -aT))
    )
    geometry = elsa.openmc.Geometry([cell])
    material = elsa.openmc.Material()
    materials = elsa.openmc.Materials([material])
    settings = elsa.openmc.Settings()
    tally = elsa.openmc.Tally()
    tally.scores = ["flux"]
    tallies = elsa.openmc.Tallies([tally])
    plot = elsa.openmc.Plot()
    plots = elsa.openmc.Plots([plot])
    parameter = elsa.EParameter()
    parameters = elsa.EParameters([parameter])
    eModel = elsa.EModel(geometry, materials, settings, tallies, plots, parameters)
    return eModel


# ************************************************************************ Tests
def test_EModel_init(EModel_init):
    model = EModel_init
    assert isinstance(model.geometry, elsa.openmc.Geometry)
    assert isinstance(model.materials, elsa.openmc.Materials)
    assert isinstance(model.settings, elsa.openmc.Settings)
    assert isinstance(model.tallies, elsa.openmc.Tallies)
    assert isinstance(model.plots, elsa.openmc.Plots)
    assert isinstance(model.parameters, elsa.EParameters)


def test_EModel_export_to_model_xml(EModel_setup, tmp_path):
    EModel_setup.export_to_model_xml(tmp_path)
    assert (tmp_path / "model.xml").exists()
    directory = tmp_path / "directory"
    directory.mkdir()
    EModel_setup.export_to_model_xml(directory)
    assert (directory / "model.xml").exists()
    directory = tmp_path / "notCreatedDir"
    EModel_setup.export_to_model_xml(directory)
    assert (directory / "model.xml").exists()


def test_EModel_export_to_custom_xml(EModel_setup, tmp_path):
    EModel_setup.export_to_model_xml(tmp_path / "custom.xml")
    assert (tmp_path / "custom.xml").exists()
    directory = tmp_path / "directory"
    directory.mkdir()
    EModel_setup.export_to_model_xml(directory / "custom.xml")
    assert (directory / "custom.xml").exists()
    directory = tmp_path / "notCreatedDir"
    EModel_setup.export_to_model_xml(directory / "custom.xml")
    assert (directory / "custom.xml").exists()


def test_EModel_export_to_model_xml_remove_surfs(EModel_setup, tmp_path):
    with pytest.warns(
        UserWarning,
        match="remove_surfs kwarg will be deprecated soon, please set the Geometry.merge_surfaces attribute instead.",
    ):
        EModel_setup.export_to_model_xml(tmp_path, remove_surfs=True)
    assert (tmp_path / "model.xml").exists()


def test_EModel_export_to_model_xml_no_materials(EModel_setup, tmp_path):
    eModel = elsa.EModel(
        EModel_setup.geometry,
        None,
        EModel_setup.settings,
        EModel_setup.tallies,
        EModel_setup.plots,
        EModel_setup.parameters,
    )
    eModel.export_to_model_xml(tmp_path)
    assert (tmp_path / "model.xml").exists()


def test_EModel_remove_redundant_surfaces(EModel_setup):
    redundant_surfaces = EModel_setup.remove_redundant_surfaces()
    assert len(redundant_surfaces) == 2
    assert list(redundant_surfaces.values())[0].z0 == 0.0
