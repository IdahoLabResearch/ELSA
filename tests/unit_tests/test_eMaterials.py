import pytest
import elsa
import xml.etree.ElementTree as ET


# ************************************************************* Helper functions
def reset_Material():
    elsa.openmc.Material.next_id = 1
    elsa.openmc.Material.used_ids = set()


# ********************************************************************* Fixtures
@pytest.fixture
def EMaterial_init():
    reset_Material()
    return elsa.EMaterial()


@pytest.fixture
def EMaterials_init():
    reset_Material()
    elsa.openmc.Materials.cross_sections = "path/to/xs"
    mat1 = elsa.EMaterial(11)
    mat2 = elsa.EMaterial(name="mat2")
    mat3 = elsa.EMaterial(2, "mat3", 300.0)
    mat4 = elsa.EMaterial(color=(255, 0, 0))
    mat4.set_density("g/cm3", 1.0)
    mat4.add_nuclide("H1", 1.0)
    mat4.add_s_alpha_beta("c_H_in_H2O", 1.0)
    mats = elsa.EMaterials([mat1, mat2, mat3, mat4])
    return mats


# ************************************************************************ Tests
def test_EMaterial_init(EMaterial_init):
    eMaterial = EMaterial_init
    assert eMaterial.name == ""
    assert eMaterial.temperature is None
    assert eMaterial.color is None


def test_EMaterial_from_material(materials_init):
    reset_Material()
    ematerial0 = elsa.EMaterial.from_material(materials_init[0], color=(255, 0, 0))
    ematerial1 = elsa.EMaterial.from_material(materials_init[1])
    ematerial2 = elsa.EMaterial.from_material(materials_init[2])
    ematerial3 = elsa.EMaterial.from_material(materials_init[3])
    assert ematerial1.id == 1
    assert ematerial2.name == "mat3"
    assert ematerial2.temperature == 300.0
    assert ematerial0.color == (255, 0, 0)
    assert len(ematerial3.nuclides) == 1
    assert len(ematerial3._sab) == 1


def test_EMaterials_init(EMaterials_init):
    eMaterials = EMaterials_init
    assert len(eMaterials) == 4
    assert eMaterials[2].temperature == 300.0
    assert eMaterials[3].color == (255, 0, 0)


def test_EMaterials_append(materials_init, EMaterials_init):
    reset_Material()
    eMaterials = elsa.EMaterials()
    with pytest.warns(
        UserWarning,
        match="Material '' with ID '11' is not of type EMaterial. Will try to convert to EMaterial with no color.",
    ):
        eMaterials.append(materials_init[0])
    eMaterials.append(EMaterials_init[0])
    assert len(eMaterials) == 2


def test_EMaterials_get(EMaterials_init):
    with pytest.warns(
        UserWarning, match="EMaterials have found at least 2 materials with name: ''."
    ):
        material0 = EMaterials_init.get("")
    material1 = EMaterials_init.get("mat2")
    with pytest.warns(
        UserWarning, match="EMaterials have found no material with name: 'none'."
    ):
        material2 = EMaterials_init.get("none")
    assert material0 is not None
    assert material1 is not None
    assert material2 is None


def test_EMaterials_quick_list(capfd, EMaterials_init):
    EMaterials_init.quick_list()
    captured = capfd.readouterr()
    outexpected = "  11 -                 - 0.000 g/cm3 - COLOR: None\n   1 - mat2            - 0.000 g/cm3 - COLOR: None\n   2 - mat3            - 0.000 g/cm3 - COLOR: None\n   3 -                 - 1.000 g/cm3 - COLOR: (255, 0, 0)\n"
    assert outexpected == captured.out


def test_EMaterials_get_colors(EMaterials_init):
    colors = EMaterials_init.get_colors()
    values = list(colors.values())
    assert len(values) == 4
    assert values[-1] == (255, 0, 0)


def test_export_to_xml(EMaterials_init, tmp_path):
    EMaterials_init.export_to_xml(tmp_path)
    assert (tmp_path / "materials.xml").exists()


def test_from_xml_element(ematerials_xml):
    reset_Material()
    eMaterials = elsa.EMaterials.from_xml_element(ematerials_xml)
    assert len(eMaterials) == 4
    assert eMaterials[1].temperature == 300.0
    assert eMaterials[2].color == [255, 0, 0]
