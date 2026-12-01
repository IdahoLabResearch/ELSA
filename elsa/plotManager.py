# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utilities for creating OpenMC plot objects.

This module defines the :class:`PlotManager` class, which contains a collection of
static helper methods that generate :class:`openmc.Plot` instances for the
principal coordinate planes (``xy``, ``xz``, ``yz``) as well as convenience
functions that compute the required origin and size from user-supplied limits.
All plots are configured to colour geometry by material and may optionally
display overlapping cells.
"""

import numpy as np
import openmc


class PlotManager:
    """
    Factory for :class:`openmc.Plot` objects.

    The class provides static methods that build fully-initialised
    :class:`openmc.Plot` instances for the three orthogonal planes.  The methods
    accept colour dictionaries, geometric extents, resolution, and an optional
    flag for visualising overlapping cells.  No internal state is stored; each
    call returns a new ``openmc.Plot`` object ready for inclusion in an
    ``openmc.PlotsFile`` collection.

    Notes
    -----
    All plots created by this manager have ``color_by = "material"`` and
    ``show_overlaps`` set according to the ``overlap`` argument.  When
    ``overlap`` is ``True`` the colour used for overlapping geometry is the
    magenta RGB tuple ``(255, 0, 255)``.
    """

    @staticmethod
    def xy_plot(
        colors, x0, y0, z0, xl=10.0, yl=10.0, res=28.35, overlap=False
    ) -> openmc.Plot:
        """
        Create a plot in the ``xy`` plane.

        Parameters
        ----------
        colors : dict
            Mapping from material identifiers (name or ID) to RGB colour tuples.
        x0 : float
            X-coordinate of the plot origin (centre of the image).
        y0 : float
            Y-coordinate of the plot origin (centre of the image).
        z0 : float
            Z-coordinate of the plot origin; this is the constant ``z`` value
            at which the ``xy`` slice is taken.
        xl : float, optional
            Width of the plot in the X direction.  Default is ``10.0``.
        yl : float, optional
            Width of the plot in the Y direction.  Default is ``10.0``.
        res : float, optional
            Resolution in pixels per unit length.  Default is ``28.35`` (~
            720 dpi).  The total number of pixels is ``(xl*res, yl*res)``.
        overlap : bool, optional
            If ``True`` overlapping cells are drawn using the magenta colour.
            Default is ``False``.

        Returns
        -------
        openmc.Plot
            A fully configured ``openmc.Plot`` instance with basis ``"xy"``.

        Raises
        ------
        TypeError
            If ``colors`` is not a dictionary or if any of the numeric
            arguments cannot be interpreted as ``float``.
        """
        plot = openmc.Plot()
        plot.color_by = "material"
        plot.colors = colors
        plot.basis = "xy"
        plot.pixels = (int(xl * res), int(yl * res))
        plot.origin = (x0, y0, z0)
        plot.width = (xl, yl)
        plot.show_overlaps = overlap
        if overlap:
            plot.overlap_color = (255, 0, 255)
        return plot

    @staticmethod
    def z_plot(
        colors, z0, xlim=(-5.0, +5.0), ylim=(-5.0, +5.0), res=28.35, overlap=False
    ) -> openmc.Plot:
        """
        Create an ``xy``-plane plot positioned at a specific ``z`` coordinate.

        Parameters
        ----------
        colors : dict
            Mapping from material identifiers to RGB colour tuples.
        z0 : float
            Z-coordinate of the plot origin (the constant ``z`` value of the
            slice).
        xlim : tuple of float, optional
            ``(x_min, x_max)`` limits of the plot in the X direction.
            Default is ``(-5.0, 5.0)``.
        ylim : tuple of float, optional
            ``(y_min, y_max)`` limits of the plot in the Y direction.
            Default is ``(-5.0, 5.0)``.
        res : float, optional
            Resolution in pixels per unit length.  Default is ``28.35``.
        overlap : bool, optional
            Whether to visualise overlapping cells.  Default is ``False``.

        Returns
        -------
        openmc.Plot
            An ``xy``-basis plot centred on the midpoint of ``xlim`` and
            ``ylim`` and located at ``z0``.

        Raises
        ------
        ValueError
            If ``xlim`` or ``ylim`` are not length-2 sequences with the first
            element less than the second.
        """
        x0, y0 = np.mean(xlim), np.mean(ylim)
        xl = xlim[1] - xlim[0]
        yl = ylim[1] - ylim[0]
        return PlotManager.xy_plot(colors, x0, y0, z0, xl, yl, res, overlap)

    @staticmethod
    def xz_plot(
        colors, x0, y0, z0, xl=10.0, zl=10.0, res=28.35, overlap=False
    ) -> openmc.Plot:
        """
        Create a plot in the ``xz`` plane.

        Parameters
        ----------
        colors : dict
            Mapping from material identifiers to RGB colour tuples.
        x0 : float
            X-coordinate of the plot origin.
        y0 : float
            Y-coordinate (constant for the ``xz`` slice).
        z0 : float
            Z-coordinate of the plot origin.
        xl : float, optional
            Width of the plot in the X direction.  Default is ``10.0``.
        zl : float, optional
            Width of the plot in the Z direction.  Default is ``10.0``.
        res : float, optional
            Resolution in pixels per unit length.  Default is ``28.35``.
        overlap : bool, optional
            Whether to draw overlapping cells.  Default is ``False``.

        Returns
        -------
        openmc.Plot
            An ``xz``-basis plot configured with the supplied geometry.

        Raises
        ------
        TypeError
            If ``colors`` is not a dictionary.
        """
        plot = openmc.Plot()
        plot.color_by = "material"
        plot.colors = colors
        plot.basis = "xz"
        plot.pixels = (int(xl * res), int(zl * res))
        plot.origin = (x0, y0, z0)
        plot.width = (xl, zl)
        plot.show_overlaps = overlap
        if overlap:
            plot.overlap_color = (255, 0, 255)
        return plot

    @staticmethod
    def y_plot(
        colors, y0, xlim=(-5.0, +5.0), zlim=(-5.0, +5.0), res=28.35, overlap=False
    ) -> openmc.Plot:
        """
        Create an ``xz``-plane plot at a given ``y`` coordinate.

        Parameters
        ----------
        colors : dict
            Mapping from material identifiers to RGB colour tuples.
        y0 : float
            Y-coordinate of the plot origin (the constant ``y`` value of the
            slice).
        xlim : tuple of float, optional
            ``(x_min, x_max)`` limits in the X direction.  Default is
            ``(-5.0, 5.0)``.
        zlim : tuple of float, optional
            ``(z_min, z_max)`` limits in the Z direction.  Default is
            ``(-5.0, 5.0)``.
        res : float, optional
            Resolution in pixels per unit length.  Default is ``28.35``.
        overlap : bool, optional
            Whether to visualise overlapping cells.  Default is ``False``.

        Returns
        -------
        openmc.Plot
            An ``xz``-basis plot centred on the midpoints of ``xlim`` and
            ``zlim`` and positioned at ``y0``.

        Raises
        ------
        ValueError
            If ``xlim`` or ``zlim`` are not valid (min >= max).
        """
        x0, z0 = np.mean(xlim), np.mean(zlim)
        xl = xlim[1] - xlim[0]
        zl = zlim[1] - zlim[0]
        return PlotManager.xz_plot(colors, x0, y0, z0, xl, zl, res, overlap)

    @staticmethod
    def yz_plot(
        colors, x0, y0, z0, yl=10.0, zl=10.0, res=28.35, overlap=False
    ) -> openmc.Plot:
        """
        Create a plot in the ``yz`` plane.

        Parameters
        ----------
        colors : dict
            Mapping from material identifiers to RGB colour tuples.
        x0 : float
            X-coordinate (constant for the ``yz`` slice).
        y0 : float
            Y-coordinate of the plot origin.
        z0 : float
            Z-coordinate of the plot origin.
        yl : float, optional
            Width of the plot in the Y direction.  Default is ``10.0``.
        zl : float, optional
            Width of the plot in the Z direction.  Default is ``10.0``.
        res : float, optional
            Resolution in pixels per unit length.  Default is ``28.35``.
        overlap : bool, optional
            Whether to draw overlapping cells.  Default is ``False``.

        Returns
        -------
        openmc.Plot
            A fully configured ``yz``-basis plot.

        Raises
        ------
        TypeError
            If ``colors`` is not a dictionary.
        """
        plot = openmc.Plot()
        plot.color_by = "material"
        plot.colors = colors
        plot.basis = "yz"
        plot.pixels = (int(yl * res), int(zl * res))
        plot.origin = (x0, y0, z0)
        plot.width = (yl, zl)
        plot.show_overlaps = overlap
        if overlap:
            plot.overlap_color = (255, 0, 255)
        return plot

    @staticmethod
    def x_plot(
        colors, x0, ylim=(-5.0, +5.0), zlim=(-5.0, +5.0), res=28.35, overlap=False
    ) -> openmc.Plot:
        """
        Create a ``yz``-plane plot at a given ``x`` coordinate.

        Parameters
        ----------
        colors : dict
            Mapping from material identifiers to RGB colour tuples.
        x0 : float
            X-coordinate of the plot origin (the constant ``x`` value of the
            slice).
        ylim : tuple of float, optional
            ``(y_min, y_max)`` limits in the Y direction.  Default is
            ``(-5.0, 5.0)``.
        zlim : tuple of float, optional
            ``(z_min, z_max)`` limits in the Z direction.  Default is
            ``(-5.0, 5.0)``.
        res : float, optional
            Resolution in pixels per unit length.  Default is ``28.35``.
        overlap : bool, optional
            Whether to visualise overlapping cells.  Default is ``False``.

        Returns
        -------
        openmc.Plot
            A ``yz``-basis plot centred on the midpoints of ``ylim`` and
            ``zlim`` and positioned at ``x0``.

        Raises
        ------
        ValueError
            If ``ylim`` or ``zlim`` are malformed (min >= max).
        """
        y0, z0 = np.mean(ylim), np.mean(zlim)
        yl = ylim[1] - ylim[0]
        zl = zlim[1] - zlim[0]
        return PlotManager.yz_plot(colors, x0, y0, z0, yl, zl, res, overlap)
