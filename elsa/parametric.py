# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
This module defines the ParametricTools class, which provides static methods for creating
extruded and revolved regions based on sketches for OpenMC simulations.
"""

import openmc

from .sketch import *
from .regionGenerator import RegionGenerator


class ParametricTools:
    """
    A class with static methods to create extruded and revolved regions from sketches.
    """

    @staticmethod
    def XExtrudedRegion(
        sketch: Sketch, x0: float = None, x1: float = None
    ) -> openmc.Region:
        """
        Create an extruded region along the X-axis based on the provided sketch and limits.

        Parameters
        ----------
        sketch : Sketch
            The sketch from which to create the extruded region.
        x0 : float, optional
            The lower limit along the X-axis. If not provided, no lower limit is applied.
        x1 : float, optional
            The upper limit along the X-axis. If not provided, no upper limit is applied.

        Returns
        -------
        openmc.Region
            The resulting extruded region along the X-axis.

        Raises
        ------
        AssertionError
            If both x0 and x1 are provided and x1 is not greater than x0.
        """
        region = sketch._get_extruded_region().rotate(
            (0.0, +90.0, +90.0), inplace=False, order="zxy"
        )
        for surface in region.get_surfaces().values():
            round_coeffs(surface)
        if x0 is not None and x1 is not None:
            assert x1 > x0
            xP0 = openmc.XPlane(x0)
            xP1 = openmc.XPlane(x1)
            return region & +xP0 & -xP1
        elif x0 is not None:
            xP0 = openmc.XPlane(x0)
            return region & +xP0
        elif x1 is not None:
            xP1 = openmc.XPlane(x1)
            return region & -xP1
        else:
            return region

    @staticmethod
    def YExtrudedRegion(
        sketch: Sketch, y0: float = None, y1: float = None
    ) -> openmc.Region:
        """
        Create an extruded region along the Y-axis based on the provided sketch and limits.

        Parameters
        ----------
        sketch : Sketch
            The sketch from which to create the extruded region.
        y0 : float, optional
            The lower limit along the Y-axis. If not provided, no lower limit is applied.
        y1 : float, optional
            The upper limit along the Y-axis. If not provided, no upper limit is applied.

        Returns
        -------
        openmc.Region
            The resulting extruded region along the Y-axis.

        Raises
        ------
        AssertionError
            If both y0 and y1 are provided and y1 is not greater than y0.
        """
        region = sketch._get_extruded_region().rotate((90.0, 0.0, 0.0), inplace=False)
        for surface in region.get_surfaces().values():
            round_coeffs(surface)
        if y0 is not None and y1 is not None:
            assert y1 > y0
            yP0 = openmc.YPlane(y0)
            yP1 = openmc.YPlane(y1)
            return region & +yP0 & -yP1
        elif y0 is not None:
            yP0 = openmc.YPlane(y0)
            return region & +yP0
        elif y1 is not None:
            yP1 = openmc.YPlane(y1)
            return region & -yP1
        else:
            return region

    @staticmethod
    def ZExtrudedRegion(
        sketch: Sketch, z0: float = None, z1: float = None
    ) -> openmc.Region:
        """
        Create an extruded region along the Z-axis based on the provided sketch and limits.

        Parameters
        ----------
        sketch : Sketch
            The sketch from which to create the extruded region.
        z0 : float, optional
            The lower limit along the Z-axis. If not provided, no lower limit is applied.
        z1 : float, optional
            The upper limit along the Z-axis. If not provided, no upper limit is applied.

        Returns
        -------
        openmc.Region
            The resulting extruded region along the Z-axis.

        Raises
        ------
        AssertionError
            If both z0 and z1 are provided and z1 is not greater than z0.
        """
        region = sketch._get_extruded_region()
        if z0 is not None and z1 is not None:
            assert z1 > z0
            zP0 = openmc.ZPlane(z0)
            zP1 = openmc.ZPlane(z1)
            return region & +zP0 & -zP1
        elif z0 is not None:
            zP0 = openmc.ZPlane(z0)
            return region & +zP0
        elif z1 is not None:
            zP1 = openmc.ZPlane(z1)
            return region & -zP1
        else:
            return region

    @staticmethod
    def XRevolvedRegion(sketch: Sketch) -> openmc.Region:
        """
        Create a revolved region around the X-axis based on the provided sketch.

        Parameters
        ----------
        sketch : Sketch
            The sketch from which to create the revolved region.

        Returns
        -------
        openmc.Region
            The resulting revolved region around the X-axis.
        """
        region = sketch._get_revolved_region().rotate(
            (0.0, +90.0, +90.0), inplace=False, order="zxy"
        )
        return region

    @staticmethod
    def YRevolvedRegion(sketch: Sketch) -> openmc.Region:
        """
        Create a revolved region around the Y-axis based on the provided sketch.

        Parameters
        ----------
        sketch : Sketch
            The sketch from which to create the revolved region.

        Returns
        -------
        openmc.Region
            The resulting revolved region around the Y-axis.
        """
        region = sketch._get_revolved_region().rotate((90.0, 0.0, 0.0), inplace=False)
        return region

    @staticmethod
    def ZRevolvedRegion(sketch: Sketch) -> openmc.Region:
        """
        Create a revolved region around the Z-axis based on the provided sketch.

        Parameters
        ----------
        sketch : Sketch
            The sketch from which to create the revolved region.

        Returns
        -------
        openmc.Region
            The resulting revolved region around the Z-axis.
        """
        region = sketch._get_revolved_region()
        return region

    @staticmethod
    def SweepingCircle(r: float, points: list[tuple]):
        """
        Creates a region defined by sweeping a circle of radius `r` along a series of points.

        Parameters
        ----------
        r : float
            The radius of the circle to be swept along the points.
        points : list of tuple
            A list of 3-tuple points (x, y, z) defining the path along which the circle is swept.

        Returns
        -------
        openmc.Region
            The defined region created by sweeping the circle along the given points.

        Raises
        ------
        AssertionError
            If the number of points provided is less than 2.
        """
        assert len(points) > 1
        region = None
        for i in range(1, len(points)):
            x0, y0, z0 = points[i - 1]
            x1, y1, z1 = points[i]
            vx, vy, vz = x1 - x0, y1 - y0, z1 - z0
            subregion = RegionGenerator.Rod(x0, y0, z0, vx, vy, vz, r)
            region = subregion if region is None else region | subregion
            if i > 1:
                region = region | -openmc.Sphere(x0, y0, z0, r)
        return region
