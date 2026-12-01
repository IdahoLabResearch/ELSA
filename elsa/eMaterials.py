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
