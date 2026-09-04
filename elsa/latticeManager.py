# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utility classes for constructing OpenMC geometry objects.

This module provides helper classes that simplify the creation of common
OpenMC geometry components.  At present it contains the :class:`LatticeManager`,
which offers static methods for building rectangular lattices from a compact
string representation.
"""

import numpy as np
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
        """
        Create a three-dimensional rectangular lattice by extruding a 2D map.
 
        Behaves like :meth:`RectLattice2D`, but repeats the same 2D
        ``universe_map`` layout across ``nLayers`` axial layers of thickness
        ``zPitch``, centred at ``z0``.
 
        Parameters
        ----------
        pitch : float
            Length of each lattice cell (x- and y-direction) in centimeters.
        zPitch : float
            Thickness of each axial layer in centimeters.
        universe_map : str
            Multiline string describing the (single, repeated) lattice layer
            layout. See :meth:`RectLattice2D` for the exact format.
        universe_list : list of openmc.Universe
            List of universes that can be referenced from ``universe_map``.
        x0 : float, optional
            x-coordinate of the lattice centre. Defaults to ``0.0``.
        y0 : float, optional
            y-coordinate of the lattice centre. Defaults to ``0.0``.
        z0 : float, optional
            z-coordinate of the lattice centre. Defaults to ``0.0``.
        lattice_id : int or None, optional
            Identifier to assign to the created ``openmc.RectLattice``. If
            ``None`` (default), OpenMC will assign an automatic ID.
        name : str, optional
            Human-readable name for the lattice. Defaults to an empty string.
        nLayers : int, optional
            Number of axial layers to repeat the 2D map across. Defaults to 1.
 
        Returns
        -------
        openmc.RectLattice
            The constructed 3D rectangular lattice.
 
        Raises
        ------
        ValueError
            If an entry in ``universe_map`` cannot be converted to an integer or
            if the integer is out of range for ``universe_list``.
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
        zmin = z0 - zPitch * nLayers / 2
        lattice = openmc.RectLattice(lattice_id, name)
        lattice.universes = [latticeList] * nLayers
        lattice.outer = universe_list[0]
        lattice.lower_left = (xmin, ymin, zmin)
        lattice.pitch = (pitch, pitch, zPitch)
        return lattice
    
    @staticmethod
    def HexLattice2D(
        pitch: float,
        universe_map: str,
        universe_list: list[openmc.Universe],
        x0: float = 0.0,
        y0: float = 0.0,
        lattice_id: int | None = None,
        name: str = ""
        ) -> openmc.HexLattice:
        """
        Create a two-dimensional hexagonal lattice from a textual map.
 
        DISCLAIMER
        ----------
        ``universe_map`` must be the same diamond-shaped, whitespace-separated
        text layout that OpenMC itself prints for a ``HexLattice`` (i.e. what
        ``print(a_hex_lattice)`` shows, or the ``<universes>`` text OpenMC
        writes to a geometry XML file) -- rows of varying length, read
        top-to-bottom and left-to-right. Orientation and ring count are
        inferred from that row-length pattern (see ``_get_rings_orientation``
        below), and the fill order matches OpenMC's own ring-filling
        algorithm (mirrored in ``_get_universe_index``/``_is_valid_index``,
        adapted from OpenMC's public natural-indexing scheme for hexagonal
        lattices). A map in any other shape/order will silently produce an
        incorrect lattice.
 
        Parameters
        ----------
        pitch : float
            Distance between adjacent hexagon centers, in centimeters.
        universe_map : str
            Diamond-shaped, multiline string describing the lattice layout
            (see DISCLAIMER above). Each entry must be a valid integer index
            into ``universe_list``.
        universe_list : list of openmc.Universe
            List of universes that can be referenced from ``universe_map``.
        x0 : float, optional
            x-coordinate of the lattice centre. Defaults to ``0.0``.
        y0 : float, optional
            y-coordinate of the lattice centre. Defaults to ``0.0``.
        lattice_id : int or None, optional
            Identifier to assign to the created ``openmc.HexLattice``. If
            ``None`` (default), OpenMC will assign an automatic ID.
        name : str, optional
            Human-readable name for the lattice. Defaults to an empty string.
 
        Returns
        -------
        openmc.HexLattice
            The constructed hexagonal lattice with the specified geometry
            and universe arrangement.
 
        Raises
        ------
        ValueError
            If an entry in ``universe_map`` cannot be converted to an integer or
            if the integer is out of range for ``universe_list``.
        """
        def _get_rings_orientation(universe_map:str):
            # Infers (n_rings, orientation) from the per-line token-count
            # pattern of a diamond-shaped OpenMC-style hex map: if the
            # widest row is unique, it's 'x' orientation (n_rings = (max+1)//2);
            # if the widest row length repeats, it's 'y' orientation
            # (n_rings = max). Validated against OpenMC's own printed
            # hex-lattice diagrams for both orientations.
            lines = [string for string in universe_map.split("\n") if string != ""]
            is_x_orient, maxlen = True, 0
            for line in lines:
                chars = [string for string in line.split(" ") if string != ""]
                if len(chars) == maxlen:
                    is_x_orient = False
                elif len(chars) > maxlen:
                    maxlen = len(chars)
            if is_x_orient:
                return (maxlen+1)//2, 'x'
            else:
                return maxlen, 'y'
        def _get_universe_index(x, a, n_rings, orientation):
            # Pure reimplementation of openmc.HexLattice.get_universe_index,
            # decoupled from any HexLattice instance / private attributes.
            z = -a - x
            g = max(abs(x), abs(a), abs(z))
            i_ring = n_rings - 1 - g
            if x >= 0:
                i_within = x if a >= 0 else 2*g + z
            else:
                i_within = 3*g - x if a <= 0 else 5*g - z
            if orientation == "x" and g > 0:
                i_within = (i_within + 5*g) % (6*g)
            return i_ring, i_within
        def _is_valid_index(x, a, n_rings):
            # Pure reimplementation of openmc.HexLattice.is_valid_index.
            z = -a - x
            g = max(abs(x), abs(a), abs(z))
            return g < n_rings
        # Lattice construction
        lat = openmc.HexLattice(lattice_id, name)
        lat.center = (x0, y0)
        lat.pitch = (pitch,)
        n_rings, orientation = _get_rings_orientation(universe_map)
        lat.orientation = orientation
        lat.outer = universe_list[0]

        # Create empty nested lists for one axial level
        univs = [[None for _ in range(max(6*(n_rings - 1 - r), 1))]
                 for r in range(n_rings)]

        # Get flat array of universes
        uarray = np.array([int(ui) for ui in universe_map.replace('\n', ' ').split(" ") if ui != ""])

        # Fill nested lists
        j = 0

        if orientation == "y":
            # Start iterating from top
            x, alpha = 0, n_rings - 1
            while True:
                # Set entry in list based on (x,alpha) coordinates
                i_ring, i_within = _get_universe_index(x, alpha, n_rings, orientation)
                univs[i_ring][i_within] = universe_list[uarray[j]]

                # Move to the right
                x += 2
                alpha -= 1
                if not _is_valid_index(x, alpha, n_rings):
                    # Move down in y direction
                    alpha += x - 1
                    x = 1 - x
                    if not _is_valid_index(x, alpha, n_rings):
                        # Move to the right
                        x += 2
                        alpha -= 1
                        if not _is_valid_index(x, alpha, n_rings):
                            # Reached the bottom
                            j += 1
                            break
                j += 1
        else:
            # Start iterating from top
            alpha, y = 1 - n_rings, n_rings - 1
            while True:
                # Set entry in list based on (alpha,y) coordinates
                i_ring, i_within = _get_universe_index(alpha, y, n_rings, orientation)
                univs[i_ring][i_within] = universe_list[uarray[j]]

                # Move to the right
                alpha += 1
                if not _is_valid_index(alpha, y, n_rings):
                    # Move down to next row
                    alpha = 1 - n_rings
                    y -= 1

                    # Check if we've reached the bottom
                    if y == -n_rings:
                        j += 1
                        break

                    while not _is_valid_index(alpha, y, n_rings):
                        # Move to the right
                        alpha += 1
                j += 1

        lat.universes = univs
        return lat