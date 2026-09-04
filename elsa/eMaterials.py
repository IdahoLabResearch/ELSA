# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
This module defines the EMaterial and EMaterials classes, which extend the functionality of the
openmc.Material and openmc.Materials classes, respectively, by adding support for color attributes
and additional methods for handling materials.
"""

import openmc
import warnings


class EMaterial(openmc.Material):
    """A material class that includes color information and extends openmc.Material.

    Parameters
    ----------
    material_id : int, optional
        Unique identifier for the material.
    name : str, optional
        Name of the material.
    temperature : float, optional
        Temperature of the material in Kelvin.
    color : tuple of int, optional
        RGB color representation of the material.
    """

    def __init__(self, material_id=None, name="", temperature=None, color=None):
        super().__init__(material_id, name, temperature)
        self.color = color

    def to_xml_element(self, nuclides_to_ignore=None):
        """
        Converts the material to an XML element, including color information.

        Parameters
        ----------
        nuclides_to_ignore : list of str, optional
            List of nuclide names to ignore when creating the XML element.

        Returns
        -------
        element : xml.etree.ElementTree.Element
            XML element representing the material, including color information.

        """
        element = super().to_xml_element(nuclides_to_ignore)
        if self.color is not None:
            r, g, b = self.color
        else:  # black instead
            r, g, b = 0, 0, 0
        element.set("color", f"{r} {g} {b}")
        return element

    @classmethod
    def from_xml_element(cls, elem):
        """
        Creates an EMaterial instance from an XML element.

        Parameters
        ----------
        elem : xml.etree.ElementTree.Element
            XML element representing the material.

        Returns
        -------
        material : EMaterial
            EMaterial instance created from the XML element.

        """
        color = [int(x) for x in elem.get("color").split(" ")]
        material = super().from_xml_element(elem)
        material.color = color
        return material

    @classmethod
    def from_material(cls, material: openmc.Material, color=None):
        """
        Creates an EMaterial instance from an openmc.Material instance, copying all relevant properties.

        Parameters
        ----------
        material : openmc.Material
            OpenMC material instance to be converted.
        color : tuple of int, optional
            RGB color representation of the material.

        Returns
        -------
        eMaterial : EMaterial
            EMaterial instance created from the OpenMC material.

        """
        # Create an EMaterial object with the same properties as the input material
        material_id, name, temperature = (
            material.id,
            material.name,
            material.temperature,
        )
        eMaterial = EMaterial(material_id, name, temperature, color)
        eMaterial.set_density(material.density_units, material.density)
        eMaterial.depletable = material.depletable
        # Copy nuclides and sab tables
        for nuclide in material.nuclides:
            eMaterial.add_nuclide(nuclide.name, nuclide.percent, nuclide.percent_type)
        for sab in material._sab:
            eMaterial.add_s_alpha_beta(sab[0], sab[1])
        # Copy isotropic scattering properties
        eMaterial.isotropic = material.isotropic
        # Copy volume and ncrystal_cfg if present
        eMaterial.volume = material.volume
        eMaterial._ncrystal_cfg = material._ncrystal_cfg
        eMaterial._macroscopic = material._macroscopic
        return eMaterial


class EMaterials(openmc.Materials):
    """A collection class for EMaterial instances, extending openmc.Materials.

    Parameters
    ----------
    materials : list of EMaterial, optional
        List of EMaterial instances to initialize the collection.
    """

    def __init__(self, materials=None):
        super().__init__(materials)

    def append(self, material):
        """
        Adds an EMaterial instance to the collection, converting openmc.Material instances if necessary.

        Parameters
        ----------
        material : EMaterial or openmc.Material
            Material instance to be added to the collection.

        """
        if not isinstance(material, EMaterial):
            warnings.warn(
                f"Material '{material.name}' with ID '{material.id}' is not of type EMaterial. Will try to convert to EMaterial with no color."
            )
            material = EMaterial.from_material(material)
        super().append(material)

    def get(self, name, noWarning=False):
        """
        Retrieves an EMaterial instance by name, with optional warning suppression.

        Parameters
        ----------
        name : str
            Name of the material to retrieve.
        noWarning : bool, optional
            If True, suppress warnings about duplicate or missing materials.

        Returns
        -------
        myMat : EMaterial or None
            The EMaterial instance with the specified name, or None if not found.

        """
        myMat = None
        for material in self:
            if material.name == name:
                if myMat is not None and not noWarning:
                    warnings.warn(
                        f"EMaterials have found at least 2 materials with name: '{name}'."
                    )
                myMat = material
        if myMat is None and not noWarning:
            warnings.warn(f"EMaterials have found no material with name: '{name}'.")
        return myMat

    def quick_list(self):
        """
        Prints a summary of materials, including their ID, name, mass density, and color.

        """
        for material in self:
            if len(material.nuclides) > 0:
                density = material.get_mass_density()
            else:
                density = 0.0
            print(
                f"{material.id:4d} - {material.name:15s} - {density:.3f} g/cm3 - COLOR: {material.color}"
            )

    def get_colors(self) -> dict:
        """
        Returns a dictionary of materials and their corresponding colors.

        Returns
        -------
        colors : dict
            Dictionary with EMaterial instances as keys and their RGB color tuples as values.

        """
        colors = {}
        for material in self:
            color = material.color
            colors[material] = color
        return colors

    def to_endf71(self) -> "EMaterials":
        """
        Lump ``C12``/``C13`` into the elemental ``C0`` nuclide for ENDF/B-VII.1.
 
        ENDF/B-VII.1 provides carbon as a single elemental evaluation
        (nuclide name ``"C0"``) rather than as separate ``C12``/``C13``
        isotopic evaluations. For every material in the collection that
        contains ``C12`` and/or ``C13`` (and/or a pre-existing ``C0``),
        this method rebuilds the material's entire nuclide list as absolute
        atom densities under ``density_units="sum"``, with ``C12``/``C13``
        combined into a single ``"C0"`` entry. The result is compatible
        with an ENDF/B-VII.1 (or similarly elemental-carbon) cross-section
        library, while preserving the material's original total density
        and the relative density of every other nuclide -- regardless of
        whether the material was originally defined in ``"g/cm3"``,
        ``"atom/b-cm"``, relative atom/weight fractions, or any other
        supported density specification.
 
        Materials that contain neither ``C12`` nor ``C13`` are left
        completely unmodified, including their original ``density_units``.
 
        Returns
        -------
        EMaterials
            This same ``EMaterials`` instance (materials are modified
            in place), returned to allow method chaining.
 
        If ``material.isotropic`` references ``"C12"`` or ``"C13"`` by
        name, those entries are repointed to ``"C0"`` so they do not
        dangle after the isotopes are removed.
        """
        for material in self:
            atom_densities = material.get_nuclide_atom_densities()
 
            has_carbon_isotopes = "C12" in atom_densities or "C13" in atom_densities
            if not has_carbon_isotopes:
                continue  # nothing to convert; leave this material untouched
 
            # Combine C12, C13, and any pre-existing C0 into one natural-carbon density.
            c0_density = sum(
                atom_densities.pop(nuclide, 0.0) for nuclide in ("C12", "C13", "C0")
            )
 
            # Rebuild the material from absolute atom densities so that the total
            # density and every other nuclide's density are preserved exactly,
            # independent of the material's original density specification.
            for nuclide in list(material.get_nuclides()):
                material.remove_nuclide(nuclide)
            for nuclide, density in atom_densities.items():
                material.add_nuclide(nuclide, density, percent_type="ao")
            material.add_nuclide("C0", c0_density, percent_type="ao")
            material.set_density("sum")
 
            # Repoint any isotropic-scattering references from the removed
            # isotopes to C0 so they don't dangle, without duplicating entries.
            if material.isotropic:
                updated_isotropic = []
                for nuclide in material.isotropic:
                    nuclide = "C0" if nuclide in ("C12", "C13") else nuclide
                    if nuclide not in updated_isotropic:
                        updated_isotropic.append(nuclide)
                material.isotropic = updated_isotropic
        return self

    @classmethod
    def from_xml_element(cls, elem) -> "EMaterials":
        """
        Creates an EMaterials instance from an XML element, including any cross-sections settings.

        Parameters
        ----------
        elem : xml.etree.ElementTree.Element
            XML element representing the collection of materials.

        Returns
        -------
        materials : EMaterials
            EMaterials instance created from the XML element.

        """
        # Generate each material
        materials = cls()
        for material in elem.findall("material"):
            materials.append(EMaterial.from_xml_element(material))
        # Check for cross sections settings
        xs = elem.find("cross_sections")
        if xs is not None:
            materials.cross_sections = xs.text
        return materials
