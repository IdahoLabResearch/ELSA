# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
This module defines the Submodel, HomogeneousSubmodel, OnionSubmodel, and PeasSubmodel
classes, which provide methods for creating and managing submodels in OpenMC.
"""

import openmc
import warnings


def _get_cell_name(name_submodel: str, name_cell: str):
    """
    Generate a hierarchical cell name from a submodel name and a cell name.

    Parameters
    ----------
    name_submodel : str
        The name of the submodel.
    name_cell : str
        The name of the cell.

    Returns
    -------
    name : str
        The concatenated cell name in the form ``<submodel>/<cell>``. If
        ``name_cell`` is an empty string, the returned name is simply
        ``name_submodel``.
    """
    name = name_submodel
    if len(name_cell) > 0:
        name = name + "/" + name_cell
    return name


def _make_cell(submodel: "Submodel", id_cell, name, fill, region):
    """
    Create and register a cell (or a collection of sub‑cells) within a Submodel.

    Parameters
    ----------
    submodel : Submodel
        The Submodel instance to which the cell(s) will be added.
    id_cell : int or None
        Desired cell identifier. Ignored when ``fill`` is a ``Submodel`` because
        the filler is ID‑agnostic.
    name : str
        Name of the cell to be created.
    fill : openmc.Material, openmc.Universe, openmc.Lattice, or Submodel
        The filler for the cell.  If a ``Submodel``, its cells are recursively
        added to ``submodel``.
    region : openmc.Region or None
        Geometric region defining the cell.  If ``None`` and ``fill`` is a
        ``Submodel``, the region from each sub‑cell is used.

    Returns
    -------
    None

    Raises
    ------
    Warning
        Issued when ``fill`` is a ``Submodel`` and ``id_cell`` is provided,
        because the cell ID will be ignored.
    """
    if isinstance(fill, Submodel):
        if id_cell is not None:
            warnings.warn(
                f"Using Submodel as a filler is ID agnostic. ID provided: '{id_cell}' will not be used."
            )
        for _, subcell in fill.cells_dict.items():
            subname = _get_cell_name(name, subcell.name)
            subfill = subcell.fill
            if region is None:
                subregion = subcell.region
            elif subcell.region is None:
                subregion = region
            else:
                subregion = region & subcell.region
            cell = openmc.Cell(name=subname, fill=subfill, region=subregion)
            submodel.cells_dict[cell.id] = cell
    else:
        cell = openmc.Cell(cell_id=id_cell, name=name, fill=fill, region=region)
        submodel.cells_dict[cell.id] = cell


class Submodel:
    """
    Base class representing a collection of OpenMC geometry objects that constitute a
    submodel.

    Attributes
    ----------
    surfaces_dict : dict[int, openmc.Surface]
        Mapping from surface IDs to the ``openmc.Surface`` objects used in the submodel.
    cells_dict : dict[int, openmc.Cell]
        Mapping from cell IDs to the ``openmc.Cell`` objects defined in the submodel.
    universe : openmc.Universe or None
        The ``openmc.Universe`` that groups the cells of the submodel; created when
        ``build_universe`` is True in derived classes.
    """

    def __init__(self):
        self.surfaces_dict: dict[int, openmc.Surface] = {}
        self.cells_dict: dict[int, openmc.Cell] = {}
        self.universe: openmc.Universe = None


class HomogeneousSubmodel(Submodel):
    """
    Create a homogeneous submodel consisting of a single cell that is filled with the
    provided material, universe, lattice, or another submodel.

    Parameters
    ----------
    fill : openmc.Material or openmc.Universe or openmc.Lattice or Submodel
        The material, universe, lattice, or submodel used to fill the cell.
    name_submodel : str, optional
        Base name for the submodel.  Default is an empty string.
    name_cell : str, optional
        Name for the single cell.  Default is an empty string.
    id_cell : int, optional
        Desired cell ID.  If ``None`` OpenMC will assign an ID.  Ignored when
        ``fill`` is a ``Submodel``.
    universe_id : int, optional
        ID to assign to the generated universe.  If ``None`` a default ID is used.
    build_universe : bool, optional
        If ``True`` (default), a ``openmc.Universe`` containing the created cell is
        stored in ``self.universe``.
    """

    def __init__(
        self,
        fill: openmc.Material | openmc.Universe | openmc.Lattice | Submodel,
        name_submodel: str = "",
        name_cell: str = "",
        id_cell=None,
        universe_id=None,
        build_universe=True,
    ):
        super().__init__()
        name = _get_cell_name(name_submodel, name_cell)
        _make_cell(self, id_cell, name, fill, None)
        if build_universe:
            self.universe = openmc.Universe(
                universe_id, name_submodel, self.cells_dict.values()
            )


class OnionSubmodel(Submodel):
    """
    Create an onion submodel consisting of concentric layers (shells) defined by
    a sequence of regions.  Each shell is filled with a corresponding material,
    universe, or lattice.

    Parameters
    ----------
    fills : list of openmc.Material, openmc.Universe, or openmc.Lattice
        Fill objects for each concentric region.  If ``no_outer_cell`` is ``False``,
        the number of fills must be one greater than the number of regions.
    regions : list of openmc.Halfspace
        Regions that define the boundaries of the concentric layers.
    name_submodel : str, optional
        Base name for the submodel.  Default is an empty string.
    names_cell : list of str, optional
        Names for each cell.  If empty, cells are unnamed.
    ids_cell : list of int, optional
        Desired cell IDs.  If empty, OpenMC will assign IDs.
    universe_id : int, optional
        ID to assign to the generated universe.
    build_universe : bool, optional
        If ``True`` (default), construct an ``openmc.Universe`` containing the cells.
    no_outer_cell : bool, optional
        If ``True``, the outermost cell is omitted; ``fills`` and ``regions`` must be
        the same length.

    Raises
    ------
    AssertionError
        If the lengths of ``fills``, ``regions``, ``names_cell``, or ``ids_cell`` do not
        satisfy the consistency requirements described above.
    """

    def __init__(
        self,
        fills: list[openmc.Material | openmc.Universe | openmc.Lattice],
        regions: list[openmc.Halfspace],
        name_submodel: str = "",
        names_cell: list[str] = [],
        ids_cell: list[int] = [],
        universe_id=None,
        build_universe=True,
        no_outer_cell=False,
    ):
        super().__init__()
        if not no_outer_cell:
            assert (
                len(fills) == len(regions) + 1
            ), f"There are {len(fills)} fills but {len(regions)} regions. Mind the outer cell."
        else:
            assert len(fills) == len(
                regions
            ), f"There are {len(fills)} fills but {len(regions)} regions, and no outer cell."
        assert (
            len(names_cell) == len(fills) or len(names_cell) == 0
        ), f"There are {len(fills)} fills but {len(names_cell)} names_cell."
        assert (
            len(ids_cell) == len(ids_cell) or len(ids_cell) == 0
        ), f"There are {len(fills)} fills but {len(ids_cell)} ids_cell."
        self.shell_region = None
        for region in regions:
            surfaces = region.get_surfaces()
            for surface_id, surf in surfaces.items():
                if surface_id not in list(self.surfaces_dict.keys()):
                    self.surfaces_dict[surface_id] = surf
        for i, fill in enumerate(fills):
            if i == 0:
                region = regions[0]
            elif i == len(regions):
                region = ~regions[-1]
                self.shell_region = regions[-1]
            else:
                region = regions[i] & ~regions[i - 1]
            name_cell = "" if len(names_cell) == 0 else names_cell[i]
            name = _get_cell_name(name_submodel, name_cell)
            cell_id = None if len(ids_cell) == 0 else ids_cell[i]
            _make_cell(self, cell_id, name, fill, region)
        if build_universe:
            self.universe = openmc.Universe(
                universe_id, name_submodel, self.cells_dict.values()
            )


class PeasSubmodel(Submodel):
    """
    Create a "peas" submodel in which multiple inner cells are placed within an
    optional outer (main) cell.

    Parameters
    ----------
    fills : list of openmc.Material, openmc.Universe, or openmc.Lattice
        Fill objects for each inner cell.
    regions : list of openmc.Halfspace
        Corresponding regions for the inner cells.
    main_fill : openmc.Material, openmc.Universe, or openmc.Lattice
        Fill for the outer/main cell.
    main_region : openmc.Halfspace, optional
        Region for the main cell.  If ``None``, the complement of the union of all
        inner regions is used.
    name_submodel : str, optional
        Base name for the submodel.  Default is an empty string.
    names_cell : list of str, optional
        Names for the inner cells; default uses empty names.
    ids_cell : list of int, optional
        IDs for the inner cells; default lets OpenMC assign IDs.
    name_main_cell : str, optional
        Name for the main cell.
    id_main_cell : int, optional
        ID for the main cell; ignored if ``no_main_cell`` is ``True``.
    universe_id : int, optional
        ID for the generated universe.
    build_universe : bool, optional
        If ``True`` (default), construct an ``openmc.Universe`` from the cells.
    no_main_cell : bool, optional
        If ``True``, the main cell is omitted.

    Raises
    ------
    AssertionError
        If the lengths of ``fills``, ``regions``, ``names_cell``, or ``ids_cell`` are
        inconsistent.
    """

    def __init__(
        self,
        fills: list[openmc.Material | openmc.Universe | openmc.Lattice],
        regions: list[openmc.Halfspace],
        main_fill: openmc.Material | openmc.Universe | openmc.Lattice,
        main_region: openmc.Halfspace = None,
        name_submodel: str = "",
        names_cell: list[str] = [],
        ids_cell: list[int] = [],
        name_main_cell="",
        id_main_cell=None,
        universe_id=None,
        build_universe=True,
        no_main_cell=False,
    ):
        super().__init__()
        assert len(fills) == len(
            regions
        ), f"There are {len(fills)} fills but {len(regions)} regions."
        assert (
            len(names_cell) == len(fills) or len(names_cell) == 0
        ), f"There are {len(names_cell)} names but {len(fills)} fills."
        assert (
            len(ids_cell) == len(fills) or len(ids_cell) == 0
        ), f"There are {len(ids_cell)} ids but {len(fills)} fills."
        for region in regions:
            surfaces = region.get_surfaces()
            for surface_id, surf in surfaces.items():
                if surface_id not in list(self.surfaces_dict.keys()):
                    self.surfaces_dict[surface_id] = surf
        for i, fill in enumerate(fills):
            region = regions[i]
            main_region = ~region if main_region is None else main_region & ~region
            name = name_submodel
            name_cell = "" if len(names_cell) == 0 else names_cell[i]
            name = _get_cell_name(name_submodel, name_cell)
            cell_id = None if len(ids_cell) == 0 else ids_cell[i]
            _make_cell(self, cell_id, name, fill, region)
        if not no_main_cell:
            name_main = _get_cell_name(name_submodel, name_main_cell)
            _make_cell(self, id_main_cell, name_main, main_fill, main_region)
        if build_universe:
            self.universe = openmc.Universe(
                universe_id, name_submodel, self.cells_dict.values()
            )
