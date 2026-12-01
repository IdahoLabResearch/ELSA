# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utilities for constructing :class:`openmc.Universe` objects with simple geometric
transformations (translation, rotation, and arbitrary axis rotation).  The helper
functions are organized as static methods of :class:`UniverseManager` to keep the
interface lightweight and avoid the need for instantiation.
"""

import numpy as np
import openmc


class UniverseManager:
    """
    Collection of static methods that create new :class:`openmc.Universe` objects
    by applying geometric transformations to an existing universe.

    Each method returns a fresh :class:`openmc.Universe` containing a single
    :class:`openmc.Cell` that references the supplied ``universe`` as its fill.
    The cell is optionally assigned a name, an explicit ID, and the universe
    itself may receive a user-specified ID.

    The class does not maintain any internal state; it merely groups related
    helper functions.
    """

    @staticmethod
    def translate(
        universe,
        translation=(0.0, 0.0, 0.0),
        name_cell="",
        id_cell=None,
        id_universe=None,
    ) -> openmc.Universe:
        """
        Create a new universe that is a translated copy of ``universe``.

        Parameters
        ----------
        universe : openmc.Universe
            The original universe to be placed inside a new cell.
        translation : tuple of float, optional
            The (x, y, z) translation vector applied to the cell.  Defaults to
            ``(0.0, 0.0, 0.0)`` (no translation).
        name_cell : str, optional
            Name assigned to the newly created cell.  An empty string results in
            an unnamed cell.
        id_cell : int, optional
            Unique identifier for the new cell.  If ``None``, OpenMC will assign
            an automatic ID.
        id_universe : int, optional
            Unique identifier for the new universe.  If ``None``, OpenMC will
            assign an automatic ID.

        Returns
        -------
        openmc.Universe
            A universe containing a single cell that references ``universe`` and
            is shifted by ``translation``.

        Raises
        ------
        TypeError
            If ``translation`` is not an iterable of three numeric values.
        """
        newUniverse_cell = openmc.Cell(cell_id=id_cell, name=name_cell, fill=universe)
        newUniverse_cell.translation = translation
        newUniverse = openmc.Universe(cells=[newUniverse_cell], universe_id=id_universe)
        return newUniverse

    @staticmethod
    def rotate(
        universe,
        rotation=(0.0, 0.0, 90.0),
        name_cell="",
        id_cell=None,
        id_universe=None,
    ) -> openmc.Universe:
        """
        Create a new universe that is a rotated copy of ``universe``.

        Parameters
        ----------
        universe : openmc.Universe
            The original universe to be placed inside a new cell.
        rotation : tuple of float, optional
            Rotation angles (in degrees) about the x, y, and z axes, respectively.
            The default ``(0.0, 0.0, 90.0)`` rotates 90 degrees about the z-axis.
        name_cell : str, optional
            Name assigned to the newly created cell.
        id_cell : int, optional
            Unique identifier for the new cell; ``None`` lets OpenMC assign one.
        id_universe : int, optional
            Unique identifier for the new universe; ``None`` lets OpenMC assign one.

        Returns
        -------
        openmc.Universe
            A universe containing a single cell that references ``universe`` and
            is rotated according to ``rotation``.

        Raises
        ------
        TypeError
            If ``rotation`` is not an iterable of three numeric values.
        """
        newUniverse_cell = openmc.Cell(cell_id=id_cell, name=name_cell, fill=universe)
        newUniverse_cell.rotation = rotation
        newUniverse = openmc.Universe(cells=[newUniverse_cell], universe_id=id_universe)
        return newUniverse

    @staticmethod
    def axis_rotate(
        universe,
        angle_in_deg: float,
        axis_origin: tuple = (0.0, 0.0, 0.0),
        axis_vector: tuple = (0.0, 0.0, 1.0),
        name_cell="",
        id_cell=None,
        id_universe=None,
    ) -> openmc.Universe:
        """
        Create a new universe rotated about an arbitrary axis.

        The rotation is defined by an angle (in degrees) and an axis specified by
        a point ``axis_origin`` and a direction vector ``axis_vector``.  The
        method constructs the corresponding rotation matrix using Rodrigues'
        formula, applies the rotation to the cell, and translates the cell so
        that the rotation occurs about the specified origin.

        Parameters
        ----------
        universe : openmc.Universe
            The original universe to be placed inside a new cell.
        angle_in_deg : float
            Rotation angle in degrees.
        axis_origin : tuple of float, optional
            (x, y, z) coordinates of a point through which the rotation axis passes.
            Default is the origin ``(0.0, 0.0, 0.0)``.
        axis_vector : tuple of float, optional
            Direction vector of the rotation axis.  It does not need to be
            normalized; the function normalizes it internally.  Default is the
            z-axis ``(0.0, 0.0, 1.0)``.
        name_cell : str, optional
            Name assigned to the newly created cell.
        id_cell : int, optional
            Unique identifier for the new cell; ``None`` lets OpenMC generate one.
        id_universe : int, optional
            Unique identifier for the new universe; ``None`` lets OpenMC generate one.

        Returns
        -------
        openmc.Universe
            A universe containing a single cell that references ``universe``,
            rotated about the specified axis and translated so the axis passes
            through ``axis_origin``.

        Raises
        ------
        ValueError
            If ``axis_vector`` is the zero vector.
        TypeError
            If ``axis_origin`` or ``axis_vector`` cannot be interpreted as a
            three-component numeric tuple.
        """
        angle_in_rad = np.radians(angle_in_deg)
        cos = np.cos(angle_in_rad)
        sin = np.sin(angle_in_rad)
        u, v, w = axis_vector
        norm = (u**2 + v**2 + w**2) ** 0.5
        if norm == 0:
            raise ValueError("axis_vector must be a non-zero vector.")
        u, v, w = u / norm, v / norm, w / norm
        matrix = np.array(
            [
                [
                    u**2 * (1 - cos) + cos,
                    u * v * (1 - cos) + w * sin,
                    u * w * (1 - cos) - v * sin,
                ],
                [
                    u * v * (1 - cos) - w * sin,
                    v**2 * (1 - cos) + cos,
                    v * w * (1 - cos) + u * sin,
                ],
                [
                    u * w * (1 - cos) + v * sin,
                    v * w * (1 - cos) - u * sin,
                    w**2 * (1 - cos) + cos,
                ],
            ]
        )
        newUniverse_cell = openmc.Cell(cell_id=id_cell, name=name_cell, fill=universe)
        translation = np.array(axis_origin) + matrix @ np.array(axis_origin)
        newUniverse_cell.translation = translation
        newUniverse_cell.rotation = matrix
        newUniverse = openmc.Universe(cells=[newUniverse_cell], universe_id=id_universe)
        return newUniverse
