# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utilities for generating transformed OpenMC list of regions.

This module provides the :class:`MultiTransformGenerator` class, which
conveniently wraps the low-level :class:`~TransformRegionGenerator` functions
with :class:`~MultiCallWrapper` to apply translations and axis rotations to
single regions or collections of regions.
"""

import openmc
from .transformRegionsGenerator import TransformRegionGenerator
from .multiCallWrapper import MultiCallWrapper


class MultiTransformGenerator:
    """
    Utilities for generating transformed OpenMC list of regions.

    The static methods in this class forward the actual transformation work to
    :class:`TransformRegionGenerator` while handling single objects or iterables
    uniformly via :class:`MultiCallWrapper.CallGenerator`.  All returned objects
    are instances of :class:`openmc.Region`.

    Notes
    -----
    * The class does not maintain any internal state; it merely provides a
      namespace for the static helper methods.
    * The underlying ``TransformRegionGenerator`` may clone surfaces that are
      invariant under a rotation.  If such surfaces are not subsequently removed,
      they can cause errors in later geometry processing.
    """

    @staticmethod
    def Translates(
        region: openmc.Region | list,
        vector: tuple | list = (0.0, 0.0, 1.0),
    ) -> list[openmc.Region]:
        """
        Translate one or more regions by a given vector.

        Parameters
        ----------
        region : openmc.Region or list of openmc.Region
            The region or collection of regions to be translated.
        vector : tuple or list, optional
            A three-component vector ``(dx, dy, dz)`` specifying the translation
            distance along each axis.  Defaults to ``(0.0, 0.0, 1.0)``.

        Returns
        -------
        list of openmc.Region
            A list containing the translated region(s) in the same order as the
            input.

        Raises
        ------
        TypeError
            If ``region`` is not an ``openmc.Region`` instance or a list thereof,
            or if ``vector`` is not a three-component iterable of numbers.
        ValueError
            If the length of ``vector`` is not three.
        """
        return MultiCallWrapper.CallGenerator(
            TransformRegionGenerator.Translate, region=region, vector=vector
        )

    @staticmethod
    def AxisRotates(
        region: openmc.Region | list,
        angle_in_deg: float | list,
        axis_origin: tuple | list = (0.0, 0.0, 0.0),
        axis_vector: tuple | list = (0.0, 0.0, 1.0),
    ) -> list[openmc.Region]:
        """
        Rotate one or more regions about a specified axis.

        Parameters
        ----------
        region : openmc.Region or list of openmc.Region
            The region or collection of regions to rotate.
        angle_in_deg : float or list of float
            Rotation angle(s) in degrees.  If a list is supplied, it must be the
            same length as ``region``; each region is rotated by the
            corresponding angle.
        axis_origin : tuple or list, optional
            The ``(x, y, z)`` coordinates of a point through which the rotation
            axis passes.  Defaults to the origin ``(0.0, 0.0, 0.0)``.
        axis_vector : tuple or list, optional
            A three-component vector defining the direction of the rotation axis.
            Defaults to the ``z``-axis ``(0.0, 0.0, 1.0)``.

        Returns
        -------
        list of openmc.Region
            A list of the rotated region(s) in the same order as the input.

        Raises
        ------
        TypeError
            If inputs are of incorrect types (e.g., non-numeric angles, or
            improperly shaped vectors).
        ValueError
            If ``axis_vector`` or ``axis_origin`` does not contain exactly three
            components, or if the lengths of ``region`` and ``angle_in_deg`` do
            not match when both are iterable.
        """
        # Be careful! Surfaces invariant by rotations might be cloned and not removed causing errors.
        return MultiCallWrapper.CallGenerator(
            TransformRegionGenerator.AxisRotate,
            region=region,
            angle_in_deg=angle_in_deg,
            axis_origin=axis_origin,
            axis_vector=axis_vector,
        )
