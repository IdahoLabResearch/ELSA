# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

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

# ************************************************************ ENDF71 Conversion
def test_to_endf71_combines_carbon_and_preserves_other_nuclides():
    """
    C12 + C13 + a pre-existing C0 should collapse into a single C0 whose
    density equals their sum; any other nuclide (here O16) and the total
    atom density must be preserved. The material starts in "g/cm3" and
    must end in "sum".
    """
    mat = elsa.EMaterial(name="carbon_mix")
    mat.add_nuclide("C12", 0.5, "ao")
    mat.add_nuclide("C13", 0.05, "ao")
    mat.add_nuclide("C0", 0.02, "ao")
    mat.add_nuclide("O16", 1.0, "ao")
    mat.set_density("g/cm3", 2.0)
 
    # Capture ground truth from the material itself (atom/b-cm), so the
    # test doesn't depend on independently reproducing OpenMC's ao->atom
    # density conversion.
    before = mat.get_nuclide_atom_densities()
    expected_c0 = before["C12"] + before["C13"] + before["C0"]
    expected_o16 = before["O16"]
    expected_total = sum(before.values())
 
    materials = elsa.EMaterials([mat])
    materials.to_endf71()
 
    after = mat.get_nuclide_atom_densities()
    assert set(after) == {"C0", "O16"}
    assert after["C0"] == pytest.approx(expected_c0, rel=1e-9)
    assert after["O16"] == pytest.approx(expected_o16, rel=1e-9)
    assert sum(after.values()) == pytest.approx(expected_total, rel=1e-9)
    assert mat.density_units == "sum"
 
 
def test_to_endf71_leaves_carbon_free_material_untouched():
    """
    A material with no C12/C13 (nor C0) must be left completely unmodified:
    same density_units, and the underlying nuclide list must never be
    rebuilt (verified via object identity, not just equal content).
    """
    mat = elsa.EMaterial(name="water")
    mat.add_nuclide("H1", 2.0, "ao")
    mat.add_nuclide("O16", 1.0, "ao")
    mat.set_density("g/cm3", 1.0)
 
    nuclides_before = mat.nuclides  # keep the reference, don't copy
    units_before = mat.density_units
 
    elsa.EMaterials([mat]).to_endf71()
 
    assert mat.density_units == units_before == "g/cm3"
    assert mat.nuclides is nuclides_before
 
 
def test_to_endf71_deduplicates_isotropic_entries():
    """
    isotropic entries referencing C12/C13 (and a pre-existing C0) must all
    collapse to a single "C0" entry, with unrelated entries preserved and
    no duplicates introduced.
    """
    mat = elsa.EMaterial(name="carbon_mix_isotropic")
    mat.add_nuclide("C12", 0.5, "ao")
    mat.add_nuclide("C13", 0.05, "ao")
    mat.add_nuclide("C0", 0.02, "ao")
    mat.add_nuclide("O16", 1.0, "ao")
    mat.set_density("g/cm3", 2.0)
    mat.isotropic = ["C12", "C13", "C0", "O16"]
 
    elsa.EMaterials([mat]).to_endf71()
 
    assert mat.isotropic == ["C0", "O16"]
 
 
def test_to_endf71_is_idempotent():
    """
    Calling to_endf71() a second time on an already-converted material
    must be a no-op: C12/C13 no longer exist, so the C0 density must not
    be doubled.
    """
    mat = elsa.EMaterial(name="carbon_mix_repeat")
    mat.add_nuclide("C12", 0.5, "ao")
    mat.add_nuclide("C13", 0.05, "ao")
    mat.set_density("g/cm3", 2.0)
 
    materials = elsa.EMaterials([mat])
    materials.to_endf71()
    c0_after_first = mat.get_nuclide_atom_densities()["C0"]
 
    materials.to_endf71()
    densities_after_second = mat.get_nuclide_atom_densities()
 
    assert set(densities_after_second) == {"C0"}
    assert densities_after_second["C0"] == pytest.approx(c0_after_first, rel=1e-9)
 
 
def test_to_endf71_collection_selectivity_and_chaining():
    """
    In a collection with both a carbon-bearing and a carbon-free material,
    only the carbon-bearing one is converted; the other is left untouched.
    The method must return the exact same EMaterials instance (chaining).
    """
    mat_carbon = elsa.EMaterial(name="carbon_mat")
    mat_carbon.add_nuclide("C12", 1.0, "ao")
    mat_carbon.set_density("g/cm3", 1.8)
 
    mat_no_carbon = elsa.EMaterial(name="steel")
    mat_no_carbon.add_nuclide("Fe56", 1.0, "ao")
    mat_no_carbon.set_density("g/cm3", 7.8)
    nuclides_before = mat_no_carbon.nuclides
    units_before = mat_no_carbon.density_units
 
    materials = elsa.EMaterials([mat_carbon, mat_no_carbon])
    result = materials.to_endf71()
 
    assert result is materials
    assert set(mat_carbon.get_nuclide_atom_densities()) == {"C0"}
    assert mat_no_carbon.nuclides is nuclides_before
    assert mat_no_carbon.density_units == units_before == "g/cm3"
