# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
This module defines the EModel class, which extends the functionality of the
openmc.Model class that extends the OpenMC Model class to provide additional
functionality methods for removing redundant surfaces and exporting to XML.
"""

import os
from pathlib import Path
import xml.etree.ElementTree as ET
import warnings
import openmc
import openmc.geometry
import openmc._xml
from .eParameters import EParameters
from .eMaterials import EMaterials
from .eGeometry import EGeometry
from collections import defaultdict


class EModel(openmc.Model):
    """
    A model class that extends the OpenMC Model class to provide additional functionality methods for removing redundant surfaces and exporting to XML.

    Parameters
    ----------
    geometry : openmc.Geometry or EGeometry, optional
        Geometry of the model.
    materials : openmc.Materials or EMaterials, optional
        Materials used in the model.
    settings : openmc.Settings, optional
        Settings for the simulation.
    tallies : openmc.Tallies, optional
        Tallies for the simulation.
    plots : openmc.Plots, optional
        Plots for visualization.
    parameters : EParameters, optional
        Parameters specific to the model.
    """

    def __init__(
        self,
        geometry=None,
        materials=None,
        settings=None,
        tallies=None,
        plots=None,
        parameters=None,
    ):
        super().__init__(geometry, materials, settings, tallies, plots)
        if parameters is None:
            self.parameters = EParameters()
        else:
            self.parameters: EParameters = parameters

    def export_to_model_xml(self, path="model.xml", remove_surfs=False):
        """
        Exports the model to an XML file, with an option to remove redundant surfaces.

        Parameters
        ----------
        path : str, optional
            Path to the output XML file. Default is 'model.xml'.
        remove_surfs : bool, optional
            If True, removes redundant surfaces before exporting. Default is False.

        """
        xml_path = Path(path)
        # if the provided path doesn't end with the XML extension, assume the
        # input path is meant to be a directory. If the directory does not
        # exist, create it and place a 'model.xml' file there.
        if not str(xml_path).endswith(".xml") and not xml_path.exists():
            os.mkdir(xml_path)
            xml_path /= "model.xml"
        elif not str(xml_path).endswith(".xml"):
            xml_path /= "model.xml"
        # if this is an XML file location and the file's parent directory does
        # not exist, create it before continuing
        elif not xml_path.parent.exists():
            os.mkdir(xml_path.parent)

        if remove_surfs:
            warnings.warn(
                "remove_surfs kwarg will be deprecated soon, please "
                "set the Geometry.merge_surfaces attribute instead."
            )
            self.geometry.merge_surfaces = True

        # provide a memo to track which meshes have been written
        mesh_memo = set()
        settings_element = self.settings.to_xml_element(mesh_memo)
        geometry_element = self.geometry.to_xml_element()

        openmc._xml.clean_indentation(geometry_element, level=1)
        openmc._xml.clean_indentation(settings_element, level=1)

        # If a materials collection was specified, export it. Otherwise, look
        # for all materials in the geometry and use that to automatically build
        # a collection.
        if self.materials:
            materials = self.materials
        else:
            materials = openmc.Materials(self.geometry.get_all_materials().values())

        with open(xml_path, "w", encoding="utf-8", errors="xmlcharrefreplace") as fh:
            # write the XML header
            fh.write("<?xml version='1.0' encoding='utf-8'?>\n")
            fh.write("<model>\n")
            # Write the materials collection to the open XML file first.
            # This will write the XML header also
            materials._write_xml(fh, False, level=1)
            # Write remaining elements as a tree
            fh.write(ET.tostring(geometry_element, encoding="unicode"))
            fh.write(ET.tostring(settings_element, encoding="unicode"))

            if self.tallies:
                tallies_element = self.tallies.to_xml_element(mesh_memo)
                openmc._xml.clean_indentation(
                    tallies_element, level=1, trailing_indent=self.plots
                )
                fh.write(ET.tostring(tallies_element, encoding="unicode"))
            if self.plots:
                plots_element = self.plots.to_xml_element()
                openmc._xml.clean_indentation(
                    plots_element, level=1, trailing_indent=False
                )
                fh.write(ET.tostring(plots_element, encoding="unicode"))
            if self.parameters:
                parameters_element = self.parameters.to_xml_element()
                openmc._xml.clean_indentation(
                    parameters_element, level=1, trailing_indent=False
                )
                fh.write(ET.tostring(parameters_element, encoding="unicode") + "\n")
            fh.write("</model>\n")

    def remove_redundant_surfaces(self):
        """
        Identifies and removes redundant surfaces from the geometry by checking their quadric coefficients.

        Returns
        -------
        redundant_surfaces : dict
            Dictionary mapping IDs of redundant surfaces to the surfaces they should be replaced with.

        """
        # Old version, doesn't work with openmc >0.15.0
        # --------------------------------------
        # def _get_quadric_coeff(surface):
        #
        #     coeff = surface.normalize()
        #     if len(coeff) == 4:
        #         return (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, *coeff)
        #     else:
        #         return coeff
        #
        # surfaces = self.geometry.get_all_surfaces().values()
        # redundancies = openmc.geometry.defaultdict(list)
        # for surf in surfaces:
        #     if not isinstance(surf, openmc.TorusMixin):
        #         coeffs = tuple(
        #             round(coeff, self.geometry.surface_precision)
        #             for coeff in _get_quadric_coeff(surf)
        #         )
        #     elif isinstance(surf, openmc.XTorus):
        #         coeffs = ("xtorus", surf.x0, surf.y0, surf.z0, surf.a, surf.b, surf.c)
        #     elif isinstance(surf, openmc.YTorus):
        #         coeffs = ("ytorus", surf.x0, surf.y0, surf.z0, surf.a, surf.b, surf.c)
        #     elif isinstance(surf, openmc.ZTorus):
        #         coeffs = ("ztorus", surf.x0, surf.y0, surf.z0, surf.a, surf.b, surf.c)
        #     key = coeffs
        #     redundancies[key].append(surf)
        # redundant_surfaces = {
        #     replace.id: keep
        #     for keep, *redundant in redundancies.values()
        #     for replace in redundant
        # }
        # if redundant_surfaces:
        #     # Iterate through all cells contained in the geometry
        #     for cell in self.geometry.get_all_cells().values():
        #         # Recursively remove redundant surfaces from regions
        #         if cell.region:
        #             cell.region.remove_redundant_surfaces(redundant_surfaces)
        #
        # return redundant_surfaces

        # Fallback to openmc-derived redundant surface removal
        # ----------------------------------------------------
        # Get redundant surfaces
        redundancies = defaultdict(list)
        for surf in self.geometry.get_all_surfaces().values():
            coeffs = tuple(
                round(surf._coefficients[k], self.geometry.surface_precision)
                for k in surf._coeff_keys
            )
            key = (surf._type, surf._boundary_type) + coeffs
            redundancies[key].append(surf)

        redundant_surfaces = {}
        for group in redundancies.values():
            kept = [group[0]]
            for surf in group[1:]:
                equivalent = next(
                    (keep for keep in kept if surf.is_equal(keep)),
                    None
                )
                if equivalent is not None:
                    redundant_surfaces[surf.id] = equivalent
                else:
                    kept.append(surf)

        if redundant_surfaces:
            # Iterate through all cells contained in the geometry
            for cell in self.geometry.get_all_cells().values():
                # Recursively remove redundant surfaces from regions
                if cell.region:
                    cell.region.remove_redundant_surfaces(redundant_surfaces)

        return redundant_surfaces
