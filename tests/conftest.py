import elsa
import pytest
import xml.etree.ElementTree as ET


# ***************************************************************** XML Fixtures
@pytest.fixture
def ematerials_xml():
    xmlElement = ET.parse("tests/unit_tests/materials.xml").getroot()
    return xmlElement


@pytest.fixture
def parameters_xml():
    xmlElement = ET.parse("tests/unit_tests/parameters.xml").getroot()
    return xmlElement


# *********************************************************** Materials Fixtures
@pytest.fixture
def materials_init():
    elsa.openmc.Material.next_id = 1
    elsa.openmc.Material.used_ids = set()
    elsa.openmc.Materials.cross_sections = "path/to/xs"
    mat1 = elsa.openmc.Material(11)
    mat2 = elsa.openmc.Material(name="mat2")
    mat3 = elsa.openmc.Material(2, "mat3", 300.0)
    mat4 = elsa.openmc.Material()
    mat4.set_density("g/cm3", 1.0)
    mat4.add_nuclide("H1", 1.0)
    mat4.add_s_alpha_beta("c_H_in_H2O", 1.0)
    mats = elsa.openmc.Materials([mat1, mat2, mat3, mat4])
    return mats


@pytest.fixture
def ematerials_init():
    elsa.openmc.Material.next_id = 1
    elsa.openmc.Material.used_ids = set()
    mat1 = elsa.EMaterial(color=(255, 0, 0))
    mat2 = elsa.EMaterial(color=(0, 0, 255))
    mats = elsa.EMaterials([mat1, mat2])
    return mats


# ************************************************************ Geometry Fixtures
@pytest.fixture
def universe_init():
    sphere = elsa.openmc.Sphere(r=+1.0)
    cell1 = elsa.openmc.Cell(name="cell1", region=-sphere)
    cell2 = elsa.openmc.Cell(name="cell2", region=+sphere)
    universe = elsa.openmc.Universe(cells=[cell1, cell2])
    return universe


@pytest.fixture
def region_init():
    universe = elsa.RegionGenerator.WorldBox(-2.0, +2.0, -2.0, +2.0, -2.0, +2.0)
    return universe


@pytest.fixture
def geometry_init(universe_init, region_init):
    return elsa.GeometryManager.from_universe_and_region(universe_init, region_init)
