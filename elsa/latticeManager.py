# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utility classes for constructing OpenMC geometry objects.

This module provides helper classes that simplify the creation of common
OpenMC geometry components.  At present it contains the :class:`LatticeManager`,
which offers static methods for building rectangular lattices from a compact
string representation.
"""

import openmc


class LatticeManager:
    """
    Collection of static helper methods for building OpenMC lattice objects.

    The class does not maintain any state; it merely groups related factory
    functions under a common namespace.
    """

    @staticmethod
    def RectLattice2D(
        pitch: float,
        universe_map: str,
        universe_list: list[openmc.Universe],
        x0: float = 0.0,
        y0: float = 0.0,
        lattice_id: int | None = None,
        name: str = "",
    ) -> openmc.RectLattice:
        """
        Create a two-dimensional rectangular lattice from a textual map.

        The ``universe_map`` argument is a multiline string where each line
        corresponds to a row of the lattice and each entry (separated by
        whitespace) is an integer index into ``universe_list``.  The resulting
        lattice has square cells of side length ``pitch`` and is centred at
        ``(x0, y0)``.  The first universe in ``universe_list`` is used as the
        outer (background) universe.

        Parameters
        ----------
        pitch : float
            Length of each lattice cell (both x- and y-direction) in centimeters.
        universe_map : str
            Multiline string describing the lattice layout.  Empty lines are
            ignored; entries are separated by whitespace.  Each entry must be a
            valid integer index into ``universe_list``.
        universe_list : list of openmc.Universe
            List of universes that can be referenced from ``universe_map``.
        x0 : float, optional
            x-coordinate of the lattice centre.  Defaults to ``0.0``.
        y0 : float, optional
            y-coordinate of the lattice centre.  Defaults to ``0.0``.
        lattice_id : int or None, optional
            Identifier to assign to the created ``openmc.RectLattice``.  If
            ``None`` (default), OpenMC will assign an automatic ID.
        name : str, optional
            Human-readable name for the lattice.  Defaults to an empty string.

        Returns
        -------
        openmc.RectLattice
            The constructed rectangular lattice with the specified geometry
            and universe arrangement.

        Raises
        ------
        ValueError
            If an entry in ``universe_map`` cannot be converted to an integer or
            if the integer is out of range for ``universe_list``.
        IndexError
            Propagated from list indexing when an invalid universe index is
            encountered.
        """
        # Make Lattice list
        latticeList = []
        for line in [string for string in universe_map.split("\n") if string != ""]:
            rowList = []
            for char in [string for string in line.split(" ") if string != ""]:
                ui = int(char)
                rowList.append(universe_list[ui])
            latticeList.append(list(rowList))
        # build lattice
        xmin = x0 - pitch * len(latticeList[0]) / 2
        ymin = y0 - pitch * len(latticeList) / 2
        lattice = openmc.RectLattice(lattice_id, name)
        lattice.universes = latticeList
        lattice.outer = universe_list[0]
        lattice.lower_left = (xmin, ymin)
        lattice.pitch = (pitch, pitch)
        return lattice

    @staticmethod
    def RectLattice2DExtruded(
        pitch: float,
        zPitch: float,
        universe_map: str,
        universe_list: list[openmc.Universe],
        x0: float = 0.0,
        y0: float = 0.0,
        z0: float = 0.0,
        lattice_id: int | None = None,
        name: str = "",
        nLayers: int=1,
    ) -> openmc.RectLattice:
        # Make Lattice list
        latticeList = []
        for line in [string for string in universe_map.split("\n") if string != ""]:
            rowList = []
            for char in [string for string in line.split(" ") if string != ""]:
                ui = int(char)
                rowList.append(universe_list[ui])
            latticeList.append(list(rowList))
        # build lattice
        xmin = x0 - pitch * len(latticeList[0]) / 2
        ymin = y0 - pitch * len(latticeList) / 2
        zmin = z0 - zPitch * nLayers / 2
        lattice = openmc.RectLattice(lattice_id, name)
        lattice.universes = [latticeList] * nLayers
        lattice.outer = universe_list[0]
        lattice.lower_left = (xmin, ymin, zmin)
        lattice.pitch = (pitch, pitch, zPitch)
        return lattice