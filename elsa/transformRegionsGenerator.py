# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utilities for generating transformed OpenMC region.

This module provides a small helper class, :class:`TransformRegionGenerator`,
containing static methods that apply geometric transformations (translation
and arbitrary-axis rotation) to an :class:`openmc.Region`.  Each method returns
a new region object while leaving the original untouched.
"""

import numpy as np
import openmc


class TransformRegionGenerator:
    """
    Utilities for generating transformed OpenMC region.

    The class is a thin wrapper around the corresponding OpenMC ``Region``
    methods.  All transformations are carried out **out-of-place** (the original
    region is not altered) and the result is returned as a new
    :class:`openmc.Region` instance.

    The transformer is implemented as a collection of ``@staticmethod``,
    allowing use without instantiating the class::

        new_region = TransformRegionGenerator.Translate(old_region, (1, 0, 0))
    """

    @staticmethod
    def Translate(
        region: openmc.Region, vector: tuple = (0.0, 0.0, 1.0)
    ) -> openmc.Region:
        """Translate a region by a Cartesian vector.

        Parameters
        ----------
        region : openmc.Region
            The OpenMC region to be translated.
        vector : tuple of float, optional
            A three-component (x, y, z) translation vector.  The default is
            ``(0.0, 0.0, 1.0)``.

        Returns
        -------
        openmc.Region
            A new region that is the result of translating ``region`` by
            ``vector``.  The original region is left unchanged because
            ``inplace=False`` is used.

        Raises
        ------
        ValueError
            If ``vector`` does not contain exactly three numeric elements.
        """
        translatedRegion = region.translate(vector, inplace=False)
        return translatedRegion

    @staticmethod
    def AxisRotate(
        region: openmc.Region,
        angle_in_deg: float,
        axis_origin: tuple = (0.0, 0.0, 0.0),
        axis_vector: tuple = (0.0, 0.0, 1.0),
    ) -> (
        openmc.Region
    ):  # Be careful! Surfaces invariant by rotations might be cloned and not removed causing errors.
        """Rotate a region about an arbitrary axis.

        The rotation is performed using a 3x3 rotation matrix constructed from
        the supplied axis and angle.  The operation creates a new region; the
        original is not modified.

        Parameters
        ----------
        region : openmc.Region
            The OpenMC region to be rotated.
        angle_in_deg : float
            Rotation angle in degrees.  Positive values correspond to a
            counter-clockwise rotation when looking along the axis direction.
        axis_origin : tuple of float, optional
            The ``(x, y, z)`` coordinates of the pivot point about which the
            rotation is applied.  Defaults to the origin ``(0.0, 0.0, 0.0)``.
        axis_vector : tuple of float, optional
            A three-component vector defining the rotation axis direction.
            The vector is normalised internally.  Defaults to the *z*-axis
            ``(0.0, 0.0, 1.0)``.

        Returns
        -------
        openmc.Region
            A new region representing ``region`` rotated by ``angle_in_deg`` about
            the specified axis and pivot point.

        Raises
        ------
        ValueError
            If ``axis_vector`` does not contain exactly three numeric elements or
            if its length is zero (cannot be normalised).
        RuntimeError
            Propagated from OpenMC if the rotation creates duplicate invariant
            surfaces that cannot be removed automatically (see the comment in the
            source code).
        """
        angle_in_rad = np.radians(angle_in_deg)
        cos = np.cos(angle_in_rad)
        sin = np.sin(angle_in_rad)
        u, v, w = axis_vector
        norm = (u**2 + v**2 + w**2) ** 0.5
        if norm == 0:
            raise ValueError("axis_vector must have non-zero length.")
        u, v, w = u / norm, v / norm, w / norm
        matrix = np.array(
            [
                [
                    u**2 * (1 - cos) + cos,
                    u * v * (1 - cos) - w * sin,
                    u * w * (1 - cos) + v * sin,
                ],
                [
                    u * v * (1 - cos) + w * sin,
                    v**2 * (1 - cos) + cos,
                    v * w * (1 - cos) - u * sin,
                ],
                [
                    u * w * (1 - cos) - v * sin,
                    v * w * (1 - cos) + u * sin,
                    w**2 * (1 - cos) + cos,
                ],
            ]
        )
        rotatedRegion = region.rotate(rotation=matrix, pivot=axis_origin, inplace=False)
        return rotatedRegion
