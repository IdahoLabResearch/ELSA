# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

# DISCLAIMER : No s_alpha_beta is added. They must be added manually.
# This script processes material composition data from a PNNL MaterialsCompendium.json file for OpenMC use.
# OpenMCManager class generates Python files with OpenMC material definitions.
# PrintManager class prints material composition data in a human-readable format.
# Workflow: Load JSON data, generate Python files using OpenMCManager, with the possibility to print data using PrintManager.

import numpy as np
import json
import warnings

np.random.seed(19481215)

# Path to the JSON file containing material data
path = "materials/PNNL/MaterialsCompendium.json"


class OpenMCManager:
    """
    A manager class to handle operations related to OpenMC material definitions.
    """

    @staticmethod
    def create_python_file(path, compo, color):
        """
        Create a Python file with OpenMC material definitions.

        Args:
            path (str): The file path where the Python file will be created.
            compo (dict): The material composition data.
        """
        with open(path, "w") as fpyth:
            fpyth.write(OpenMCManager._to_openmc_compo(compo, color))

    @staticmethod
    def to_filename(compo):
        """
        Generate a valid filename based on the material composition data.

        Args:
            compo (dict): The material composition data.

        Returns:
            str: A valid filename for the material.
        """
        compo_name: str = compo["Name"]
        compo_id = compo["MatNum"]
        name = (
            compo_name.lower()
            .replace(" ", "_")
            .replace(",", "_")
            .replace("-", "_")
            .replace(".", "")
            .replace("%", "percent")
            .replace("/", "of")
            .replace("(", "_")
            .replace(")", "_")
        )
        while name.count("__") > 0:
            name = name.replace("__", "_")
        return f"m{compo_id}_{name}.py"

    @staticmethod
    def _to_matname(compo):
        """
        Generate a valid material name based on the material composition data.

        Args:
            compo (dict): The material composition data.

        Returns:
            str: A valid material name.
        """
        compo_id = compo["MatNum"]
        return f"m{compo_id}"

    @staticmethod
    def _to_openmc_isotope(matname, isotope):
        """
        Generate an OpenMC nuclide definition for an isotope.

        Args:
            matname (str): The material name.
            isotope (dict): The isotope data.

        Returns:
            str: The nuclide definition as a string.
        """
        isoName = isotope["Isotope"].replace("-", "")
        fraction = isotope["AtomFraction_whole"]
        if fraction == 0.0:
            warnings.warn(
                f"Isotope '{isoName}' of material {matname} fraction is negligible."
            )
        return f'{matname}.add_nuclide({f'"{isoName}",':7s} {fraction:.6E})\n'

    @staticmethod
    def _to_openmc_compo(compo, color):
        """
        Generate OpenMC material definitions from the composition data.

        Args:
            compo (dict): The material composition data.

        Returns:
            str: The OpenMC material definitions as a string.
        """
        matname = OpenMCManager._to_matname(compo)
        strout = f"# {compo['MatNum']} - {compo['Name']:80s}\n"
        for reference in compo["References"]:
            strout += f"# {reference}\n"
        strout += f"\n"
        strout += f"from elsa import EMaterial\n"
        strout += f"\n"
        strout += f'{matname} = EMaterial(name="{compo["Name"]}",color={color})\n'
        strout += f'{matname}.set_density("g/cm3", {compo["Density"]:.6f})\n'
        for element in compo["Elements"]:
            for isotope in element["Isotopes"]:
                strout += OpenMCManager._to_openmc_isotope(matname, isotope)
        return strout


class PrintManager:
    """
    A manager class to handle printing of material composition data.
    """

    @staticmethod
    def print_compo(compo):
        """
        Print the material composition data in a formatted way.

        Args:
            compo (dict): The material composition data.
        """
        # compoKeys = ['Density', 'Elements', 'References', 'MaterialAtomDensity', 'Mols', 'MatNum', 'MaterialWeight', 'Name']
        print(
            f"MATERIAL ID: {compo['MatNum']:3d} - {compo['Name']:80s} - {compo['Density']:9.6f} g/cm3"
        )
        total = 0.0
        for element in compo["Elements"]:
            total += PrintManager.print_element(element)
        print(f"|- TOTAL - {100 * total:10.6f} %")

    @staticmethod
    def print_element(element):
        """
        Print the element data and calculate the total atom fraction.

        Args:
            element (dict): The element data.

        Returns:
            float: The total atom fraction.
        """
        total = 0.0
        for isotope in element["Isotopes"]:
            total += PrintManager.print_isotope(isotope)
        return total

    @staticmethod
    def print_isotope(isotope):
        """
        Print the isotope data and return its atom fraction.

        Args:
            isotope (dict): The isotope data.

        Returns:
            float: The atom fraction of the isotope.
        """
        print(
            f"|- {isotope['Isotope']:5s} - {100 * isotope['AtomFraction_whole']:10.6f} %"
        )
        return isotope["AtomFraction_whole"]


class ColorManager:
    _relRadius = 2.0
    _absRadius = 0.0
    _families = {
        "uran": (255, 40, 40),
        "water": (40, 40, 255),
        "zirc": (204, 204, 204),
        "beryll": (166, 0, 255),
        "alum": (160, 160, 160),
        "bismuth": (64, 255, 0),
        "bor": (255, 0, 255),
        "air": (40, 255, 255),
        "cadmium": (60, 0, 160),
        "gold": (255, 232, 0),
        "carbon": (40, 40, 40),
        "coal": (0, 0, 0),
        "concrete": (60, 128, 60),
        "steel": (100, 100, 100),
        "ferr": (60, 90, 90),
        "gadolinium": (140, 80, 0),
        "iron": (100, 150, 150),
        "inconel": (100, 100, 150),
        "lead": (0, 204, 0),
        "lithium": (0, 128, 255),
        "pluton": (128, 128, 0),
        "rock": (66, 52, 34),
        "sodium": (255, 180, 0),
        "thorium": (255, 102, 0),
        "muscle": (255, 128, 128),
        "tissue": (255, 160, 160),
        "titan": (90, 0, 180),
    }

    @staticmethod
    def pick_random():
        r, g, b = np.random.randint(low=0, high=255, size=3)
        return (int(r), int(g), int(b))

    @staticmethod
    def pick_colors(rgb=(128, 128, 128), radius=20.0, nColors=5):
        n = nColors
        n = n + 1 if n % 2 == 0 else n
        red = np.linspace(
            min(max(rgb[0] - radius, 0), 255),
            min(max(rgb[0] + radius, 0), 255),
            n,
            endpoint=True,
        )
        green = np.linspace(
            min(max(rgb[1] - radius, 0), 255),
            min(max(rgb[1] + radius, 0), 255),
            n,
            endpoint=True,
        )
        blue = np.linspace(
            min(max(rgb[2] - radius, 0), 255),
            min(max(rgb[2] + radius, 0), 255),
            n,
            endpoint=True,
        )
        colorList = []
        colorList.append(rgb)
        i = 0
        while len(colorList) < nColors:
            r, g, b = (int(red[i % n]), int(green[i % n]), int(blue[i % n]))
            if not (r, g, b) in colorList:
                colorList.append((r, g, b))
            i += 1
        return colorList

    @staticmethod
    def create_colorlist(compos):
        families = {}
        others = []
        for i, compo in enumerate(compos):
            name: str = compo["Name"]
            for key in ColorManager._families.keys():
                if key not in families.keys():
                    families[key] = []
                if name.lower().startswith(key):
                    families[key].append(i)
                    break
            else:
                others.append(i)
        # Fill colorDict
        colorDict = {}
        for key in families.keys():
            radius = (
                ColorManager._relRadius * len(families[key]) + ColorManager._absRadius
            )
            refColor = ColorManager._families[key]
            colors = ColorManager.pick_colors(refColor, radius, len(families[key]))
            for i, index in enumerate(families[key]):
                colorDict[index] = colors[i]
        for i in others:
            colorDict[i] = ColorManager.pick_random()
        # Make colorList
        colorList = []
        for i in range(0, len(colorDict.values())):
            colorList.append(colorDict[i])
        return colorList


# Load the JSON data from the file
with open(path, "r") as file:
    data = json.load(file)

# Create color list for compos
colors = ColorManager.create_colorlist(data["data"])

# Create Python files for each material composition in the JSON data
for i, compo in enumerate(data["data"]):
    filename = OpenMCManager.to_filename(compo)
    color = colors[i]
    OpenMCManager.create_python_file(f"materials/PNNL/{filename}", compo, color)

# Print the material composition data
# for compo in data["data"]:
#     PrintManager.print_compo(compo)
