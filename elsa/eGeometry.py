# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
This module contains the EGeometry class which extends the OpenMC Geometry class
to provide additional functionality such as retrieving cells by name with optional warnings.
"""

import openmc
import typing
import warnings


class EGeometry(openmc.Geometry):
    """
    A class extending openmc.Geometry with additional methods for enhanced geometry manipulation.

    Parameters
    ----------
    root : openmc.UniverseBase, optional
        The root universe of the geometry. Defaults to None.
    merge_surfaces : bool, optional
        Whether to merge identical surfaces. Defaults to False.
    surface_precision : int, optional
        The number of decimal places to consider when merging surfaces. Defaults to 10.
    """

    def __init__(
        self,
        root: typing.Optional[openmc.UniverseBase] = None,
        merge_surfaces: bool = False,
        surface_precision: int = 10,
    ):
        super().__init__(root, merge_surfaces, surface_precision)

    def get(self, name, noWarning=False) -> openmc.Cell:
        """
        Retrieve a cell by its name, with optional warnings if multiple or no cells are found.

        Parameters
        ----------
        name : str
            The name of the cell to retrieve.
        noWarning : bool, optional
            If set to True, suppress warnings for multiple or no cells found. Defaults to False.

        Returns
        -------
        openmc.Cell
            The cell with the specified name. If no cell is found, None is returned.

        Warnings
        --------
        UserWarning
            If multiple cells with the specified name are found and noWarning is False.
            If no cell with the specified name is found and noWarning is False.
        """
        myCell = None
        for cell in self.get_all_cells().values():
            if cell.name == name:
                if myCell is not None and not noWarning:
                    warnings.warn(
                        f"EGeometry have found at least 2 cells with name: '{name}'."
                    )
                myCell = cell
        if myCell is None and not noWarning:
            warnings.warn(f"EGeometry have found no cell with name: '{name}'.")
        return myCell
