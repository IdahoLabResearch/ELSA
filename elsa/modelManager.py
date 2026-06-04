# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utilities for loading OpenMC models and associated extended data structures from
XML files.

The module provides two high-level helpers:

* :class:`ModelLoader` - low-level static methods that parse individual
  XML sections (geometry, materials, parameters, etc.) and construct the
  corresponding ``openmc`` and extended ELSA objects.
* :class:`ModelManager` - convenience wrapper that combines the loader methods
  to return ready-to-use model components (universes, geometries, materials
  and parameters) for one or many files.
"""

from .eGeometry import *
from .eMaterials import *
from .eParameters import *
import numpy as np
from copy import deepcopy
import openmc._xml as xml
import openmc.surface
import xml.etree.ElementTree as ET


class ModelLoader:
    """
    Low-level static loader for OpenMC XML data.

    The class groups a collection of ``@staticmethod`` functions that read
    individual sections of an OpenMC model (geometry, materials, parameters,
    ...) from an XML file and instantiate the corresponding ``openmc`` objects
    as well as the extended ``eGeometry``/``eMaterials``/``eParameters``
    containers.

    The methods are deliberately static so that they can be called without
    creating an instance of :class:`ModelLoader`.  All methods accept an
    ``ID_agnostic`` flag that determines whether OpenMC identifiers are taken
    from the XML file (``False``) or ignored and automatically generated
    (``True``).
    """

    @staticmethod
    def load_geometry(path: str, matDict: dict, ID_agnostic: bool = True) -> EGeometry:
        """
        Load the geometry section of an OpenMC XML file.

        Parameters
        ----------
        path : str
            Path to the XML file containing a ``<geometry>`` element.
        matDict : dict
            Mapping from material IDs (as strings) to ``EMaterial`` objects.
        ID_agnostic : bool, optional
            If ``True`` (default), OpenMC objects are created with automatically
            generated identifiers.  If ``False``, identifiers are taken from the
            XML file.

        Returns
        -------
        EGeometry
            An ``EGeometry`` instance wrapping the root ``openmc.Universe``
            of the loaded model.

        Raises
        ------
        ValueError
            If no root universe can be identified (i.e., every universe is a
            child of another object).
        """
        tree = ET.parse(path)
        root = tree.getroot().find("geometry")
        # Helper function for keeping a cache of Universe instances
        universes = {}

        def get_universe(univ_id):
            if univ_id not in universes:
                if ID_agnostic:
                    univ = openmc.Universe()
                else:
                    univ = openmc.Universe(univ_id)
                universes[univ_id] = univ
            return universes[univ_id]

        # Get surfaces
        surfaces = {}
        periodic = {}
        for surface in root.findall("surface"):
            s, surface_id = ModelLoader.load_Surface(surface, ID_agnostic)
            surfaces[surface_id] = s
            # Check for periodic surface
            other_id = xml.get_text(surface, "periodic_surface_id")
            if other_id is not None:
                periodic[surface_id] = int(other_id)
        # Apply periodic surfaces
        for s1, s2 in periodic.items():
            surfaces[s1].periodic_surface = surfaces[s2]
        # Add any DAGMC universes
        for e in root.findall("dagmc_universe"):
            dag_univ, dag_univ_id = ModelLoader.load_DAGMCUniverse(e, ID_agnostic)
            universes[dag_univ_id] = dag_univ
        # Dictionary that maps each universe to a list of cells/lattices that
        # contain it (needed to determine which universe is the elem)
        child_of = openmc.geometry.defaultdict(list)
        for e in root.findall("lattice"):
            lat, lat_id = ModelLoader.load_RectLattice(e, get_universe, ID_agnostic)
            universes[lat_id] = lat
            if lat.outer is not None:
                child_of[lat.outer].append(lat)
            for u in lat.universes.ravel():
                child_of[u].append(lat)
        for e in root.findall("hex_lattice"):
            lat, lat_id = ModelLoader.load_HexLattice(e, get_universe, ID_agnostic)
            universes[lat_id] = lat
            if lat.outer is not None:
                child_of[lat.outer].append(lat)
            if lat.ndim == 2:
                for ring in lat.universes:
                    for u in ring:
                        child_of[u].append(lat)
            else:
                for axial_slice in lat.universes:
                    for ring in axial_slice:
                        for u in ring:
                            child_of[u].append(lat)
        for e in root.findall("cell"):
            c = ModelLoader.load_Cell(e, surfaces, matDict, get_universe, ID_agnostic)
            if c.fill_type in ("universe", "lattice"):
                child_of[c.fill].append(c)
        # Determine which universe is the root by finding one which is not a
        # child of any other object
        for u in universes.values():
            if not child_of[u]:
                return EGeometry(u)
        else:
            raise ValueError("Error determining root universe.")

    @staticmethod
    def load_EMaterials(
        path: str,
        eMaterials: EMaterials = None,
        ID_agnostic: bool = True,
        unique_names=True,
    ) -> EMaterials:
        """
        Load all ``<material>`` elements from an OpenMC XML file.

        Parameters
        ----------
        path : str
            Path to the XML file containing a ``<materials>`` element.
        eMaterials : EMaterials, optional
            An existing container to which the loaded materials will be added.
            If ``None`` (default), a new :class:`EMaterials` instance is created.
        ID_agnostic : bool, optional
            When ``True`` (default) the material IDs are ignored and new IDs are
            generated automatically.
        unique_names : bool, optional
            If ``True`` (default), duplicate material names are ignored and the
            previously loaded material is reused.

        Returns
        -------
        tuple (EMaterials, dict)
            A tuple containing the populated :class:`EMaterials` container and a
            dictionary mapping XML material IDs (as strings) to the corresponding
            ``EMaterial`` objects.
        """
        root = ET.parse(path)
        materials = root.find("materials")
        matDict = {"void": None}
        if eMaterials is None:
            eMaterials = EMaterials()
        for material in materials.findall("material"):
            eMaterials, matDict = ModelLoader.load_EMaterial(
                material, eMaterials, matDict, ID_agnostic, unique_names
            )
        xs = materials.find("cross_sections")
        if xs is not None:
            eMaterials.cross_sections = xs.text
        return eMaterials, matDict

    @staticmethod
    def load_EMaterial(
        elem: ET.Element,
        eMaterials: EMaterials,
        matDict: dict,
        ID_agnostic=True,
        unique_names=True,
    ) -> EMaterial:
        """
        Parse a single ``<material>`` element.

        Parameters
        ----------
        elem : xml.etree.ElementTree.Element
            The ``<material>`` XML element.
        eMaterials : EMaterials
            Container to which the material will be appended.
        matDict : dict
            Dictionary mapping material IDs (as strings) to ``EMaterial`` objects.
        ID_agnostic : bool, optional
            Whether to generate a new identifier for the material.
        unique_names : bool, optional
            If ``True`` (default) a material with an existing name is reused.

        Returns
        -------
        tuple (EMaterials, dict)
            Updated ``eMaterials`` container and ``matDict`` dictionary.
        """
        mat_id = int(elem.get("id"))
        name = elem.get("name")
        if unique_names:
            myMat = eMaterials.get(name, True)
            if myMat is not None:
                matDict[str(mat_id)] = myMat
                return eMaterials, matDict
        # Add NCrystal material from cfg string
        if "cfg" in elem.attrib:
            cfg = elem.get("cfg")
            if ID_agnostic:
                mat = EMaterial.from_ncrystal(cfg)
                color = [int(x) for x in elem.get("color").split(" ")]
                mat.color = color
                eMaterials.append(mat)
                matDict[str(mat_id)] = mat
                return eMaterials, matDict
            else:
                mat = EMaterial.from_ncrystal(cfg, material_id=mat_id)
                color = [int(x) for x in elem.get("color").split(" ")]
                mat.color = color
                eMaterials.append(mat)
                matDict[str(mat_id)] = mat
                return eMaterials, matDict
        if ID_agnostic:
            mat = EMaterial()
        else:
            mat = EMaterial(mat_id)
        mat.name = name
        if "temperature" in elem.attrib:
            mat.temperature = float(elem.get("temperature"))

        if "volume" in elem.attrib:
            mat.volume = float(elem.get("volume"))
        mat.depletable = bool(elem.get("depletable"))
        # Get each nuclide
        for nuclide in elem.findall("nuclide"):
            name = nuclide.attrib["name"]
            if "ao" in nuclide.attrib:
                mat.add_nuclide(name, float(nuclide.attrib["ao"]))
            elif "wo" in nuclide.attrib:
                mat.add_nuclide(name, float(nuclide.attrib["wo"]), "wo")
        # Get each S(a,b) table
        for sab in elem.findall("sab"):
            fraction = float(sab.get("fraction", 1.0))
            mat.add_s_alpha_beta(sab.get("name"), fraction)
        # Get total material density
        density = elem.find("density")
        units = density.get("units")
        if units == "sum":
            mat.set_density(units)
        else:
            value = float(density.get("value"))
            mat.set_density(units, value)
        # Check for isotropic scattering nuclides
        isotropic = elem.find("isotropic")
        if isotropic is not None:
            mat.isotropic = isotropic.text.split()
        # Colors
        color = [int(x) for x in elem.get("color").split(" ")]
        mat.color = color
        # !Not in OpenMC Macroscopic
        if units == "macro":
            macro = elem.find("macroscopic")
            macroscopic = macro.get("name")
            mat.add_macroscopic(macroscopic)
        # Append
        eMaterials.append(mat)
        matDict[str(mat_id)] = mat
        return eMaterials, matDict

    @staticmethod
    def load_Surface(elem: ET.Element, ID_agnostic=True):
        """
        Construct an OpenMC surface from a ``<surface>`` element.

        Parameters
        ----------
        elem : xml.etree.ElementTree.Element
            ``<surface>`` XML element.
        ID_agnostic : bool, optional
            If ``True``, ignore the XML ``id`` attribute and let OpenMC assign a
            new identifier.

        Returns
        -------
        tuple (openmc.Surface, int)
            The instantiated surface object and the integer identifier read from
            the XML (or generated if ``ID_agnostic`` is ``True``).
        """
        # Determine appropriate class
        surf_type = elem.get("type")
        cls = openmc.surface._SURFACE_CLASSES[surf_type]
        # Determine ID, boundary type, boundary albedo, coefficients
        kwargs = {}
        surface_id = int(elem.get("id"))
        if not ID_agnostic:
            kwargs["surface_id"] = surface_id
        kwargs["boundary_type"] = elem.get("boundary", "transmission")
        if kwargs["boundary_type"] in openmc.surface._ALBEDO_BOUNDARIES:
            kwargs["albedo"] = float(elem.get("albedo", 1.0))
        kwargs["name"] = elem.get("name")
        coeffs = [float(x) for x in elem.get("coeffs").split()]
        kwargs.update(dict(zip(cls._coeff_keys, coeffs)))
        return cls(**kwargs), surface_id

    @staticmethod
    def load_DAGMCUniverse(elem: ET.Element, ID_agnostic=True):
        """
        Load a DAGMC universe definition.

        Parameters
        ----------
        elem : xml.etree.ElementTree.Element
            ``<dagmc_universe>`` XML element.
        ID_agnostic : bool, optional
            Whether to ignore the XML ``id`` attribute.

        Returns
        -------
        tuple (openmc.DAGMCUniverse, int)
            The created DAGMC universe and its identifier.
        """
        dag_univ_id = int(xml.get_text(elem, "id"))
        fname = xml.get_text(elem, "filename")
        if ID_agnostic:
            out = openmc.DAGMCUniverse(fname)
        else:
            out = openmc.DAGMCUniverse(fname, universe_id=dag_univ_id)
        name = xml.get_text(elem, "name")
        if name is not None:
            out.name = name
        out.auto_geom_ids = bool(elem.get("auto_geom_ids"))
        out.auto_mat_ids = bool(elem.get("auto_mat_ids"))
        return out, dag_univ_id

    @staticmethod
    def load_RectLattice(elem: ET.Element, get_universe, ID_agnostic=True):
        """
        Load a rectangular lattice definition.

        Parameters
        ----------
        elem : xml.etree.ElementTree.Element
            ``<lattice>`` XML element.
        get_universe : callable
            Function that returns an ``openmc.Universe`` given an integer ID.
        ID_agnostic : bool, optional
            Determines whether to respect the XML lattice ID.

        Returns
        -------
        tuple (openmc.RectLattice, int)
            The constructed lattice and its identifier.
        """
        lat_id = int(xml.get_text(elem, "id"))
        name = xml.get_text(elem, "name")
        if ID_agnostic:
            lat = openmc.RectLattice(name=name)
        else:
            lat = openmc.RectLattice(lat_id, name)
        lat.lower_left = [float(i) for i in xml.get_text(elem, "lower_left").split()]
        lat.pitch = [float(i) for i in xml.get_text(elem, "pitch").split()]
        outer = xml.get_text(elem, "outer")
        if outer is not None:
            lat.outer = get_universe(int(outer))
        # Get array of universes
        dimension = xml.get_text(elem, "dimension").split()
        shape = np.array(dimension, dtype=int)[::-1]
        uarray = np.array(
            [get_universe(int(i)) for i in xml.get_text(elem, "universes").split()]
        )
        uarray.shape = shape
        lat.universes = uarray
        return lat, lat_id

    @staticmethod
    def load_HexLattice(elem: ET.Element, get_universe, ID_agnostic=True):
        """
        Load a hexagonal lattice definition.

        Parameters
        ----------
        elem : xml.etree.ElementTree.Element
            ``<hex_lattice>`` XML element.
        get_universe : callable
            Function that returns an ``openmc.Universe`` given an integer ID.
        ID_agnostic : bool, optional
            Determines whether the lattice ID from the file is used.

        Returns
        -------
        tuple (openmc.HexLattice, int)
            The created lattice and its identifier.
        """
        lat_id = int(xml.get_text(elem, "id"))
        name = xml.get_text(elem, "name")
        if ID_agnostic:
            lat = openmc.HexLattice(name=name)
        else:
            lat = openmc.HexLattice(lat_id, name)
        lat.center = [float(i) for i in xml.get_text(elem, "center").split()]
        lat.pitch = [float(i) for i in xml.get_text(elem, "pitch").split()]
        lat.orientation = xml.get_text(elem, "orientation", "y")
        outer = xml.get_text(elem, "outer")
        if outer is not None:
            lat.outer = get_universe(int(outer))

        # Get nested lists of universes
        lat._num_rings = n_rings = int(xml.get_text(elem, "n_rings"))
        lat._num_axial = n_axial = int(xml.get_text(elem, "n_axial", 1))

        # Create empty nested lists for one axial level
        univs = [
            [None for _ in range(max(6 * (n_rings - 1 - r), 1))] for r in range(n_rings)
        ]
        if n_axial > 1:
            univs = [deepcopy(univs) for i in range(n_axial)]

        # Get flat array of universes
        uarray = np.array(
            [get_universe(int(i)) for i in xml.get_text(elem, "universes").split()]
        )

        # Fill nested lists
        j = 0
        for z in range(n_axial):
            # Get list for a single axial level
            axial_level = univs[z] if n_axial > 1 else univs

            if lat.orientation == "y":
                # Start iterating from top
                x, alpha = 0, n_rings - 1
                while True:
                    # Set entry in list based on (x,alpha,z) coordinates
                    _, i_ring, i_within = lat.get_universe_index((x, alpha, z))
                    axial_level[i_ring][i_within] = uarray[j]

                    # Move to the right
                    x += 2
                    alpha -= 1
                    if not lat.is_valid_index((x, alpha, z)):
                        # Move down in y direction
                        alpha += x - 1
                        x = 1 - x
                        if not lat.is_valid_index((x, alpha, z)):
                            # Move to the right
                            x += 2
                            alpha -= 1
                            if not lat.is_valid_index((x, alpha, z)):
                                # Reached the bottom
                                j += 1
                                break
                    j += 1
            else:
                # Start iterating from top
                alpha, y = 1 - n_rings, n_rings - 1
                while True:
                    # Set entry in list based on (alpha,y,z) coordinates
                    _, i_ring, i_within = lat.get_universe_index((alpha, y, z))
                    axial_level[i_ring][i_within] = uarray[j]

                    # Move to the right
                    alpha += 1
                    if not lat.is_valid_index((alpha, y, z)):
                        # Move down to next row
                        alpha = 1 - n_rings
                        y -= 1

                        # Check if we've reached the bottom
                        if y == -n_rings:
                            j += 1
                            break

                        while not lat.is_valid_index((alpha, y, z)):
                            # Move to the right
                            alpha += 1
                    j += 1

        lat.universes = univs
        return lat, lat_id

    @staticmethod
    def load_Cell(
        elem: ET.Element, surfaces, materials, get_universe, ID_agnostic=True
    ):
        """
        Create an OpenMC cell from a ``<cell>`` element.

        Parameters
        ----------
        elem : xml.etree.ElementTree.Element
            ``<cell>`` XML element.
        surfaces : dict
            Mapping from surface IDs to ``openmc.Surface`` objects.
        materials : dict
            Mapping from material IDs (as strings) to ``EMaterial`` objects.
        get_universe : callable
            Function returning a universe given an integer ID.
        ID_agnostic : bool, optional
            If ``True`` (default) the cell ID from the XML is ignored.

        Returns
        -------
        openmc.Cell
            The instantiated cell (already added to its universe).
        """
        cell_id = int(xml.get_text(elem, "id"))
        name = xml.get_text(elem, "name")
        if ID_agnostic:
            c = openmc.Cell(name=name)
        else:
            c = openmc.Cell(cell_id, name)
        # Assign material/distributed materials or fill
        mat_text = xml.get_text(elem, "material")
        if mat_text is not None:
            mat_ids = mat_text.split()
            if len(mat_ids) > 1:
                c.fill = [materials[i] for i in mat_ids]
            else:
                c.fill = materials[mat_ids[0]]
        else:
            fill_id = int(xml.get_text(elem, "fill"))
            c.fill = get_universe(fill_id)

        # Assign region
        region = xml.get_text(elem, "region")
        if region is not None:
            c.region = openmc.Region.from_expression(region, surfaces)

        # Check for other attributes
        t = xml.get_text(elem, "temperature")
        if t is not None:
            if " " in t:
                c.temperature = [float(t_i) for t_i in t.split()]
            else:
                c.temperature = float(t)
        v = xml.get_text(elem, "volume")
        if v is not None:
            c.volume = float(v)
        for key in ("temperature", "rotation", "translation"):
            value = xml.get_text(elem, key)
            if value is not None:
                values = [float(x) for x in value.split()]
                if key == "rotation" and len(values) == 9:
                    values = np.array(values).reshape(3, 3)
                setattr(c, key, values)

        # Add this cell to appropriate universe
        univ_id = int(xml.get_text(elem, "universe", 0))
        get_universe(univ_id).add_cell(c)
        return c

    def load_EParameters(
        path: str,
        eParameters: EParameters = None,
        ID_agnostic: bool = True,
        prefix: str = "",
    ):
        """
        Load all ``<parameter>`` elements from an OpenMC XML file.

        Parameters
        ----------
        path : str
            Path to the XML file containing a ``<parameters>`` element.
        eParameters : EParameters, optional
            Existing container to which the parameters will be added; a new one
            is created if ``None`` (default).
        ID_agnostic : bool, optional
            If ``True`` (default) the XML ``id`` attribute is ignored.
        prefix : str, optional
            Optional prefix added to each parameter name (used by
            :class:`ModelManager` to avoid name clashes).

        Returns
        -------
        EParameters
            Container with the loaded parameters.
        """
        root = ET.parse(path)
        parameters = root.find("parameters")
        if eParameters is None:
            eParameters = EParameters()
        if parameters is not None:
            for parameter in parameters.findall("parameter"):
                eParameters = ModelLoader.load_EParameter(
                    parameter, eParameters, ID_agnostic, prefix
                )
        return eParameters

    def load_EParameter(
        elem: ET.Element,
        eParameters: EParameters = None,
        ID_agnostic: bool = True,
        prefix: str = "",
    ):
        """
        Parse a single ``<parameter>`` element.

        Parameters
        ----------
        elem : xml.etree.ElementTree.Element
            ``<parameter>`` XML element.
        eParameters : EParameters, optional
            Container to which the created :class:`EParameter` will be appended.
        ID_agnostic : bool, optional
            If ``True`` (default) the XML ``id`` attribute is ignored.
        prefix : str, optional
            Prefix added to the parameter name; useful when loading several
            files with potentially overlapping names.

        Returns
        -------
        EParameters
            Updated container with the new parameter.
        """
        param_id = None
        if not ID_agnostic:
            param_id = int(elem.get("id"))
        name = elem.get("name")
        if len(prefix) > 0:
            name = f"{prefix}/{name}"
        shape = elem.get("shape")
        value = elem.get("value")
        if shape != "1":
            array = np.array([float(x) for x in list(value.split(" "))])
            shapeArgs = shape.split(" ")
            shape = tuple(int(x) for x in shapeArgs)
            value = np.reshape(array, shape, order="C")
        elif value == "True":
            value = True
        elif value == "False":
            value = False
        else:
            try:
                value = float(value)
            except:
                value = str(value)
        parameter = EParameter(name, value, param_id)
        eParameters.append(parameter)
        return eParameters


class ModelManager:
    """
    High-level class for loading OpenMC ``.xml`` models.

    The static methods combine the low-level loaders to provide convenient
    entry points for loading a single model (geometry plus materials and
    parameters) or batches of models.  Each method returns either the root
    ``openmc.Universe`` or the full :class:`EGeometry` object together with the
    populated material and parameter containers.
    """

    @staticmethod
    def load_root(
        path: str,
        eMaterials: EMaterials = None,
        eParameters: EParameters = None,
        ID_agnostic: bool = True,
        unique_material_names=True,
        unique_parameter_names=True,
    ):
        """
        Load the root universe of a model together with its materials and parameters.

        Parameters
        ----------
        path : str
            Path to the OpenMC XML file.
        eMaterials : EMaterials, optional
            Existing material container; a new one is created if ``None``.
        eParameters : EParameters, optional
            Existing parameter container; a new one is created if ``None``.
        ID_agnostic : bool, optional
            Whether to ignore XML identifiers (default ``True``).
        unique_material_names : bool, optional
            Enforce unique material names when loading (default ``True``).
        unique_parameter_names : bool, optional
            Prefix parameter names with the file base name to ensure uniqueness
            (default ``True``).

        Returns
        -------
        tuple (openmc.Universe, EMaterials, EParameters)
            The root universe, the populated materials container, and the
            populated parameters container.
        """
        prefix = ""
        if unique_parameter_names:
            prefix = path.split("/")[-1].split(".")[0]
        eMaterials, matDict = ModelLoader.load_EMaterials(
            path, eMaterials, ID_agnostic, unique_material_names
        )
        geometry = ModelLoader.load_geometry(path, matDict, ID_agnostic)
        universe = geometry.root_universe
        eParameters = ModelLoader.load_EParameters(
            path, eParameters, ID_agnostic, prefix
        )
        return universe, eMaterials, eParameters

    @staticmethod
    def load_model(
        path: str,
        eMaterials: EMaterials = None,
        eParameters: EParameters = None,
        ID_agnostic: bool = True,
        unique_material_names=True,
        unique_parameter_names=True,
    ):
        """
        Load a complete model (geometry, materials and parameters) as an :class:`EGeometry`.

        Parameters
        ----------
        path : str
            Path to the OpenMC XML file.
        eMaterials : EMaterials, optional
            Existing material container.
        eParameters : EParameters, optional
            Existing parameter container.
        ID_agnostic : bool, optional
            If ``True`` identifiers are generated automatically.
        unique_material_names : bool, optional
            Require material names to be unique.
        unique_parameter_names : bool, optional
            Prefix parameters with the file base name.

        Returns
        -------
        tuple (EGeometry, EMaterials, EParameters)
            The loaded geometry wrapper, material container and parameter container.
        """
        prefix = ""
        if unique_parameter_names:
            prefix = path.split("/")[-1].split(".")[0]
        eMaterials, matDict = ModelLoader.load_EMaterials(
            path, eMaterials, ID_agnostic, unique_material_names
        )
        geometry = ModelLoader.load_geometry(path, matDict, ID_agnostic)
        eParameters = ModelLoader.load_EParameters(
            path, eParameters, ID_agnostic, prefix
        )
        return geometry, eMaterials, eParameters

    @staticmethod
    def load_roots(
        paths: list[str],
        eMaterials: EMaterials = None,
        eParameters: EParameters = None,
        ID_agnostic: bool = True,
        unique_material_names=True,
        unique_parameter_names=True,
    ):
        """
        Load the root universes from multiple OpenMC XML files.

        Parameters
        ----------
        paths : list of str
            List of file paths to load.
        eMaterials : EMaterials, optional
            Shared material container that will be updated with materials from
            all files.
        eParameters : EParameters, optional
            Shared parameter container that will be updated with parameters from
            all files.
        ID_agnostic : bool, optional
            Identifier handling flag (default ``True``).
        unique_material_names : bool, optional
            Enforce unique material names across all files.
        unique_parameter_names : bool, optional
            Prefix each file's parameters with its basename to avoid clashes.

        Returns
        -------
        tuple (list[openmc.Universe], EMaterials, EParameters)
            List of root universes, the combined material container and the
            combined parameter container.
        """
        universes: list[openmc.Universe] = []
        for path in paths:
            prefix = ""
            if unique_parameter_names:
                prefix = path.split("/")[-1].split(".")[0]
            eMaterials, matDict = ModelLoader.load_EMaterials(
                path, eMaterials, ID_agnostic, unique_material_names
            )
            geometry = ModelLoader.load_geometry(path, matDict, ID_agnostic)
            universe = geometry.root_universe
            universes.append(universe)
            eParameters = ModelLoader.load_EParameters(
                path, eParameters, ID_agnostic, prefix
            )
        return universes, eMaterials, eParameters

    @staticmethod
    def load_models(
        paths: list[str],
        eMaterials: EMaterials = None,
        eParameters: EParameters = None,
        ID_agnostic: bool = True,
        unique_material_names=True,
        unique_parameter_names=True,
    ):
        """
        Load full models from several XML files.

        Parameters
        ----------
        paths : list of str
            Paths to the model XML files.
        eMaterials : EMaterials, optional
            Shared material container.
        eParameters : EParameters, optional
            Shared parameter container.
        ID_agnostic : bool, optional
            Identifier handling flag.
        unique_material_names : bool, optional
            Require material names to be unique across all files.
        unique_parameter_names : bool, optional
            Prefix parameter names with the corresponding file name.

        Returns
        -------
        tuple (list[EGeometry], EMaterials, EParameters)
            List of loaded geometry wrappers, the combined material container,
            and the combined parameter container.
        """
        geometries: list[EGeometry] = []
        for path in paths:
            prefix = ""
            if unique_parameter_names:
                prefix = path.split("/")[-1].split(".")[0]
            eMaterials, matDict = ModelLoader.load_EMaterials(
                path, eMaterials, ID_agnostic, unique_material_names
            )
            geometry = ModelLoader.load_geometry(path, matDict, ID_agnostic)
            geometries.append(geometry)
            eParameters = ModelLoader.load_EParameters(
                path, eParameters, ID_agnostic, prefix
            )
        return geometries, eMaterials, eParameters
