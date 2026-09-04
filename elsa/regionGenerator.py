# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utilities for generating collections of OpenMC region.
"""

import openmc
import numpy as np
import scipy.spatial


class RegionGenerator:
    """
    Utilities for generating collections of OpenMC region.
    """

    @staticmethod
    def WorldBox(
        x0: float,
        x1: float,
        y0: float,
        y1: float,
        z0: float,
        z1: float,
        boundary_type="vacuum",
        ids_surface=(None, None, None, None, None, None),
    ) -> openmc.Region:
        """
        Create a rectangular box region with specified boundaries.

        Parameters
        ----------
        x0 : float
            The minimum x-coordinate of the box.
        x1 : float
            The maximum x-coordinate of the box.
        y0 : float
            The minimum y-coordinate of the box.
        y1 : float
            The maximum y-coordinate of the box.
        z0 : float
            The minimum z-coordinate of the box.
        z1 : float
            The maximum z-coordinate of the box.
        boundary_type : str or list of str, optional
            The boundary type for each of the six surfaces (default is ``\"vacuum\"``). If a single
            string is provided, it will be used for all six surfaces.
        ids_surface : tuple of int or None, optional
            Surface IDs for the six surfaces (default is ``(None, None, None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the rectangular box with the defined boundaries.

        Raises
        ------
        AssertionError
            If ``ids_surface`` does not contain exactly six elements.
        AssertionError
            If ``x0 >= x1``, ``y0 >= y1`` or ``z0 >= z1``.
        """
        assert len(ids_surface) == 6
        assert x0 < x1
        assert y0 < y1
        assert z0 < z1
        if isinstance(boundary_type, str):
            boundary_type = [boundary_type] * 6
        xP0 = openmc.XPlane(
            x0, boundary_type=boundary_type[0], surface_id=ids_surface[0]
        )
        xP1 = openmc.XPlane(
            x1, boundary_type=boundary_type[1], surface_id=ids_surface[1]
        )
        yP0 = openmc.YPlane(
            y0, boundary_type=boundary_type[2], surface_id=ids_surface[2]
        )
        yP1 = openmc.YPlane(
            y1, boundary_type=boundary_type[3], surface_id=ids_surface[3]
        )
        zP0 = openmc.ZPlane(
            z0, boundary_type=boundary_type[4], surface_id=ids_surface[4]
        )
        zP1 = openmc.ZPlane(
            z1, boundary_type=boundary_type[5], surface_id=ids_surface[5]
        )
        return +xP0 & -xP1 & +yP0 & -yP1 & +zP0 & -zP1

    @staticmethod
    def WorldSphere(
        x0: float = 0.0,
        y0: float = 0.0,
        z0: float = 0.0,
        r: float = 1.0,
        boundary_type="vacuum",
        ids_surface=(None,),
    ) -> openmc.Region:
        """
        Create a spherical region with specified boundaries.

        Parameters
        ----------
        x0 : float, optional
            The x-coordinate of the sphere centre (default is ``0.0``).
        y0 : float, optional
            The y-coordinate of the sphere centre (default is ``0.0``).
        z0 : float, optional
            The z-coordinate of the sphere centre (default is ``0.0``).
        r : float, optional
            The radius of the sphere (default is ``1.0``).
        boundary_type : str, optional
            The boundary type for the spherical surface (default is ``\"vacuum\"``).
        ids_surface : tuple of int or None, optional
            Surface ID for the sphere (default is ``(None,)``).

        Returns
        -------
        openmc.Region
            The region representing the interior of the sphere.

        Raises
        ------
        AssertionError
            If ``r`` is not positive.
        """
        assert r > 0.0
        sphere = openmc.Sphere(
            x0, y0, z0, r, boundary_type=boundary_type, surface_id=ids_surface[0]
        )
        return -sphere

    @staticmethod
    def XWorldCan(
        y0: float = 0.0,
        z0: float = 0.0,
        r: float = 1.0,
        x0: float = -1.0,
        x1: float = +1.0,
        boundary_type="vacuum",
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a cylindrical region aligned along the x-axis with specified boundaries.

        Parameters
        ----------
        y0 : float, optional
            The y-coordinate of the cylinder centre (default is ``0.0``).
        z0 : float, optional
            The z-coordinate of the cylinder centre (default is ``0.0``).
        r : float, optional
            The cylinder radius (default is ``1.0``).
        x0 : float, optional
            The minimum x-coordinate of the cylinder (default is ``-1.0``).
        x1 : float, optional
            The maximum x-coordinate of the cylinder (default is ``+1.0``).
        boundary_type : str, optional
            Boundary type applied to all surfaces (default is ``\"vacuum\"``).
        ids_surface : tuple of three int or None, optional
            Surface IDs for the cylinder and the two end planes (default is ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the cylindrical volume with the defined boundaries.

        Raises
        ------
        AssertionError
            If ``x0 >= x1`` or ``r <= 0``.
        """
        assert x0 < x1
        assert r > 0.0
        cyl = openmc.XCylinder(
            y0, z0, r, boundary_type=boundary_type, surface_id=ids_surface[0]
        )
        xP0 = openmc.XPlane(x0, boundary_type=boundary_type, surface_id=ids_surface[1])
        xP1 = openmc.XPlane(x1, boundary_type=boundary_type, surface_id=ids_surface[2])
        return -cyl & +xP0 & -xP1

    @staticmethod
    def YWorldCan(
        x0: float = 0.0,
        z0: float = 0.0,
        r: float = 1.0,
        y0: float = -1.0,
        y1: float = +1.0,
        boundary_type="vacuum",
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a cylindrical region aligned along the y-axis with specified boundaries.

        Parameters
        ----------
        x0 : float, optional
            The x-coordinate of the cylinder centre (default is ``0.0``).
        z0 : float, optional
            The z-coordinate of the cylinder centre (default is ``0.0``).
        r : float, optional
            The cylinder radius (default is ``1.0``).
        y0 : float, optional
            The minimum y-coordinate of the cylinder (default is ``-1.0``).
        y1 : float, optional
            The maximum y-coordinate of the cylinder (default is ``+1.0``).
        boundary_type : str, optional
            Boundary type applied to all surfaces (default is ``\"vacuum\"``).
        ids_surface : tuple of three int or None, optional
            Surface IDs for the cylinder and the two end planes (default is ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the cylindrical volume with the defined boundaries.

        Raises
        ------
        AssertionError
            If ``y0 >= y1`` or ``r <= 0``.
        """
        assert y0 < y1
        assert r > 0.0
        cyl = openmc.YCylinder(
            x0, z0, r, boundary_type=boundary_type, surface_id=ids_surface[0]
        )
        yP0 = openmc.YPlane(y0, boundary_type=boundary_type, surface_id=ids_surface[1])
        yP1 = openmc.YPlane(y1, boundary_type=boundary_type, surface_id=ids_surface[2])
        return -cyl & +yP0 & -yP1

    @staticmethod
    def ZWorldCan(
        x0: float = 0.0,
        y0: float = 0.0,
        r: float = 1.0,
        z0: float = -1.0,
        z1: float = +1.0,
        boundary_type="vacuum",
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a cylindrical region aligned along the z-axis with specified boundaries.

        Parameters
        ----------
        x0 : float, optional
            The x-coordinate of the cylinder centre (default is ``0.0``).
        y0 : float, optional
            The y-coordinate of the cylinder centre (default is ``0.0``).
        r : float, optional
            The cylinder radius (default is ``1.0``).
        z0 : float, optional
            The minimum z-coordinate of the cylinder (default is ``-1.0``).
        z1 : float, optional
            The maximum z-coordinate of the cylinder (default is ``+1.0``).
        boundary_type : str, optional
            Boundary type applied to all surfaces (default is ``\"vacuum\"``).
        ids_surface : tuple of three int or None, optional
            Surface IDs for the cylinder and the two end planes (default is ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the cylindrical volume with the defined boundaries.

        Raises
        ------
        AssertionError
            If ``z0 >= z1`` or ``r <= 0``.
        """
        assert z0 < z1
        assert r > 0.0
        cyl = openmc.ZCylinder(
            x0, y0, r, boundary_type=boundary_type, surface_id=ids_surface[0]
        )
        zP0 = openmc.ZPlane(z0, boundary_type=boundary_type, surface_id=ids_surface[1])
        zP1 = openmc.ZPlane(z1, boundary_type=boundary_type, surface_id=ids_surface[2])
        return -cyl & +zP0 & -zP1

    @staticmethod
    def XRectangle(
        y0: float, y1: float, z0: float, z1: float, ids_surface=(None, None, None, None)
    ) -> openmc.Region:
        """
        Create a rectangular region in the x-direction defined by y- and z-planes.

        Parameters
        ----------
        y0 : float
            Minimum y-coordinate of the rectangle.
        y1 : float
            Maximum y-coordinate of the rectangle.
        z0 : float
            Minimum z-coordinate of the rectangle.
        z1 : float
            Maximum z-coordinate of the rectangle.
        ids_surface : tuple of four int or None, optional
            Surface IDs for the y- and z-planes in the order
            ``(yP0_id, yP1_id, zP0_id, zP1_id)`` (default is ``(None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The rectangular region defined by the specified y- and z-planes.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 4`` or ``y0 >= y1`` or ``z0 >= z1``.
        """
        assert len(ids_surface) == 4
        assert y0 < y1
        assert z0 < z1
        yP0 = openmc.YPlane(y0, surface_id=ids_surface[0])
        yP1 = openmc.YPlane(y1, surface_id=ids_surface[1])
        zP0 = openmc.ZPlane(z0, surface_id=ids_surface[2])
        zP1 = openmc.ZPlane(z1, surface_id=ids_surface[3])
        return +yP0 & -yP1 & +zP0 & -zP1

    @staticmethod
    def YRectangle(
        x0: float, x1: float, z0: float, z1: float, ids_surface=(None, None, None, None)
    ) -> openmc.Region:
        """
        Create a rectangular region in the y-direction defined by x- and z-planes.

        Parameters
        ----------
        x0 : float
            Minimum x-coordinate of the rectangle.
        x1 : float
            Maximum x-coordinate of the rectangle.
        z0 : float
            Minimum z-coordinate of the rectangle.
        z1 : float
            Maximum z-coordinate of the rectangle.
        ids_surface : tuple of four int or None, optional
            Surface IDs for the x- and z-planes in the order
            ``(xP0_id, xP1_id, zP0_id, zP1_id)`` (default is ``(None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The rectangular region defined by the specified x- and z-planes.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 4`` or ``x0 >= x1`` or ``z0 >= z1``.
        """
        assert len(ids_surface) == 4
        assert x0 < x1
        assert z0 < z1
        xP0 = openmc.XPlane(x0, surface_id=ids_surface[0])
        xP1 = openmc.XPlane(x1, surface_id=ids_surface[1])
        zP0 = openmc.ZPlane(z0, surface_id=ids_surface[2])
        zP1 = openmc.ZPlane(z1, surface_id=ids_surface[3])
        return +xP0 & -xP1 & +zP0 & -zP1

    @staticmethod
    def ZRectangle(
        x0: float, x1: float, y0: float, y1: float, ids_surface=(None, None, None, None)
    ) -> openmc.Region:
        """
        Create a rectangular region in the z-direction defined by x- and y-planes.

        Parameters
        ----------
        x0 : float
            Minimum x-coordinate of the rectangle.
        x1 : float
            Maximum x-coordinate of the rectangle.
        y0 : float
            Minimum y-coordinate of the rectangle.
        y1 : float
            Maximum y-coordinate of the rectangle.
        ids_surface : tuple of four int or None, optional
            Surface IDs for the x- and y-planes in the order
            ``(xP0_id, xP1_id, yP0_id, yP1_id)`` (default is ``(None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The rectangular region defined by the specified x- and y-planes.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 4`` or ``x0 >= x1`` or ``y0 >= y1``.
        """
        assert len(ids_surface) == 4
        assert x0 < x1
        assert y0 < y1
        xP0 = openmc.XPlane(x0, surface_id=ids_surface[0])
        xP1 = openmc.XPlane(x1, surface_id=ids_surface[1])
        yP0 = openmc.YPlane(y0, surface_id=ids_surface[2])
        yP1 = openmc.YPlane(y1, surface_id=ids_surface[3])
        return +xP0 & -xP1 & +yP0 & -yP1

    @staticmethod
    def Box(
        x0: float,
        x1: float,
        y0: float,
        y1: float,
        z0: float,
        z1: float,
        ids_surface=(None, None, None, None, None, None),
    ) -> openmc.Region:
        """
        Create a box-shaped region defined by x-, y-, and z-planes.

        Parameters
        ----------
        x0 : float
            Minimum x-coordinate of the box.
        x1 : float
            Maximum x-coordinate of the box.
        y0 : float
            Minimum y-coordinate of the box.
        y1 : float
            Maximum y-coordinate of the box.
        z0 : float
            Minimum z-coordinate of the box.
        z1 : float
            Maximum z-coordinate of the box.
        ids_surface : tuple of six int or None, optional
            Surface IDs for the six planes in the order
            ``(xP0_id, xP1_id, yP0_id, yP1_id, zP0_id, zP1_id)`` (default is ``(None, None, None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The box-shaped region defined by the specified planes.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 6`` or any lower bound is not less than its upper bound.
        """
        assert len(ids_surface) == 6
        assert x0 < x1
        assert y0 < y1
        assert z0 < z1
        xP0 = openmc.XPlane(x0, surface_id=ids_surface[0])
        xP1 = openmc.XPlane(x1, surface_id=ids_surface[1])
        yP0 = openmc.YPlane(y0, surface_id=ids_surface[2])
        yP1 = openmc.YPlane(y1, surface_id=ids_surface[3])
        zP0 = openmc.ZPlane(z0, surface_id=ids_surface[4])
        zP1 = openmc.ZPlane(z1, surface_id=ids_surface[5])
        return +xP0 & -xP1 & +yP0 & -yP1 & +zP0 & -zP1

    @staticmethod
    def BoxParametric(
        xLength: float,
        yLength: float,
        zLength: float,
        origin: tuple = (0.,0.,0.),
        ids_surface=(None, None, None, None, None, None),
    ) -> openmc.Region:
        """
        Create a box-shaped region centered at ``origin`` given side lengths.

        Equivalent to :meth:`Box`, but specified via side lengths and a
        centre point instead of explicit min/max bounds.

        Parameters
        ----------
        xLength : float
            Full extent of the box along x.
        yLength : float
            Full extent of the box along y.
        zLength : float
            Full extent of the box along z.
        origin : tuple of three float, optional
            Centre of the box, ``(x, y, z)``. Defaults to ``(0., 0., 0.)``.
        ids_surface : tuple of six int or None, optional
            Surface IDs for the six planes, forwarded to :meth:`Box` (default
            is ``(None, None, None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The box-shaped region defined by the specified geometry.

        Raises
        ------
        AssertionError
            Propagated from :meth:`Box` if ``len(ids_surface) != 6`` or any
            length is non-positive.
        """
        x0 = origin[0] - xLength/2
        x1 = origin[0] + xLength/2
        y0 = origin[1] - yLength/2
        y1 = origin[1] + yLength/2
        z0 = origin[2] - zLength/2
        z1 = origin[2] + zLength/2
        return RegionGenerator.Box(x0, x1, y0, y1, z0, z1, ids_surface)

    @staticmethod
    def OptionalBox(
        x0: float | None = None,
        x1: float | None = None,
        y0: float | None = None,
        y1: float | None = None,
        z0: float | None = None,
        z1: float | None = None,
        ids_surface=(None, None, None, None, None, None),
    ) -> openmc.Region:
        """
        Create a box-shaped region defined by optional x-, y-, and z-planes. If planes are not provided, the box extend towards infinity.

        Parameters
        ----------
        x0 : float or None, optional
            Minimum x-coordinate of the box (default is None).
        x1 : float or None, optional
            Maximum x-coordinate of the box (default is None).
        y0 : float or None, optional
            Minimum y-coordinate of the box (default is None).
        y1 : float or None, optional
            Maximum y-coordinate of the box (default is None).
        z0 : float or None, optional
            Minimum z-coordinate of the box (default is None).
        z1 : float or None, optional
            Maximum z-coordinate of the box (default is None).
        ids_surface : tuple of six int or None, optional
            Surface IDs for the six planes in the order
            ``(xP0_id, xP1_id, yP0_id, yP1_id, zP0_id, zP1_id)`` (default is ``(None, None, None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The box-shaped region defined by the specified planes.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 6`` or any lower bound is not less than its upper bound.
        """
        if x0 is not None and x1 is not None:
            assert x0 < x1
        if y0 is not None and y1 is not None:
            assert y0 < y1
        if z0 is not None and z1 is not None:
            assert z0 < z1
        xP0 = openmc.XPlane(x0, surface_id=ids_surface[0]) if x0 is not None else None
        xP1 = openmc.XPlane(x1, surface_id=ids_surface[1]) if x1 is not None else None
        yP0 = openmc.YPlane(y0, surface_id=ids_surface[2]) if y0 is not None else None
        yP1 = openmc.YPlane(y1, surface_id=ids_surface[3]) if y1 is not None else None
        zP0 = openmc.ZPlane(z0, surface_id=ids_surface[4]) if z0 is not None else None
        zP1 = openmc.ZPlane(z1, surface_id=ids_surface[5]) if z1 is not None else None
        region = None
        for posPlane in [xP0, yP0, zP0]:
            if posPlane is not None:
                region = +posPlane if region is None else region & +posPlane
        for negPlane in [xP1, yP1, zP1]:
            if negPlane is not None:
                region = -negPlane if region is None else region & -negPlane
        return region

    @staticmethod
    def XLayer(x0: float, x1: float, ids_surface=(None, None)) -> openmc.Region:
        """
        Create a layer region along the x-axis defined by two x-planes.

        Parameters
        ----------
        x0 : float
            Minimum x-coordinate of the layer.
        x1 : float
            Maximum x-coordinate of the layer.
        ids_surface : tuple of two int or None, optional
            Surface IDs for the two planes in the order ``(xP0_id, xP1_id)`` (default is ``(None, None)``).

        Returns
        -------
        openmc.Region
            The layer region defined by the specified x-planes.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 2`` or ``x0 >= x1``.
        """
        assert len(ids_surface) == 2
        assert x0 < x1
        xP0 = openmc.XPlane(x0, surface_id=ids_surface[0])
        xP1 = openmc.XPlane(x1, surface_id=ids_surface[1])
        return +xP0 & -xP1

    @staticmethod
    def YLayer(y0: float, y1: float, ids_surface=(None, None)) -> openmc.Region:
        """
        Create a layer region along the y-axis defined by two y-planes.

        Parameters
        ----------
        y0 : float
            Minimum y-coordinate of the layer.
        y1 : float
            Maximum y-coordinate of the layer.
        ids_surface : tuple of two int or None, optional
            Surface IDs for the two planes in the order ``(yP0_id, yP1_id)`` (default is ``(None, None)``).

        Returns
        -------
        openmc.Region
            The layer region defined by the specified y-planes.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 2`` or ``y0 >= y1``.
        """
        assert len(ids_surface) == 2
        assert y0 < y1
        yP0 = openmc.YPlane(y0, surface_id=ids_surface[0])
        yP1 = openmc.YPlane(y1, surface_id=ids_surface[1])
        return +yP0 & -yP1

    @staticmethod
    def ZLayer(z0: float, z1: float, ids_surface=(None, None)) -> openmc.Region:
        """
        Create a layer region along the z-axis defined by two z-planes.

        Parameters
        ----------
        z0 : float
            Minimum z-coordinate of the layer.
        z1 : float
            Maximum z-coordinate of the layer.
        ids_surface : tuple of two int or None, optional
            Surface IDs for the two planes in the order ``(zP0_id, zP1_id)`` (default is ``(None, None)``).

        Returns
        -------
        openmc.Region
            The layer region defined by the specified z-planes.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 2`` or ``z0 >= z1``.
        """
        assert len(ids_surface) == 2
        assert z0 < z1
        zP0 = openmc.ZPlane(z0, surface_id=ids_surface[0])
        zP1 = openmc.ZPlane(z1, surface_id=ids_surface[1])
        return +zP0 & -zP1

    @staticmethod
    def XRod(
        y0: float = 0.0,
        z0: float = 0.0,
        r: float = 1.0,
        x0: float = -1.0,
        x1: float = 1.0,
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a cylindrical rod aligned along the x-axis.

        Parameters
        ----------
        y0 : float, optional
            y-coordinate of the cylinder axis (default ``0.0``).
        z0 : float, optional
            z-coordinate of the cylinder axis (default ``0.0``).
        r : float, optional
            Cylinder radius; must be positive (default ``1.0``).
        x0 : float, optional
            Minimum x-coordinate of the rod (default ``-1.0``).
        x1 : float, optional
            Maximum x-coordinate of the rod (default ``1.0``).
        ids_surface : tuple of three int or None, optional
            Surface IDs for the two end planes and the cylinder
            ``(xP0_id, xP1_id, cyl_id)`` (default ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the cylindrical rod.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 3``, ``r <= 0`` or ``x0 >= x1``.
        """
        assert len(ids_surface) == 3
        assert r > 0.0
        assert x0 < x1
        xP0 = openmc.XPlane(x0, surface_id=ids_surface[0])
        xP1 = openmc.XPlane(x1, surface_id=ids_surface[1])
        cylinder = openmc.XCylinder(y0=y0, z0=z0, r=r, surface_id=ids_surface[2])
        return -cylinder & +xP0 & -xP1

    @staticmethod
    def YRod(
        x0: float = 0.0,
        z0: float = 0.0,
        r: float = 1.0,
        y0: float = -1.0,
        y1: float = 1.0,
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a cylindrical rod aligned along the y-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the cylinder axis (default ``0.0``).
        z0 : float, optional
            z-coordinate of the cylinder axis (default ``0.0``).
        r : float, optional
            Cylinder radius; must be positive (default ``1.0``).
        y0 : float, optional
            Minimum y-coordinate of the rod (default ``-1.0``).
        y1 : float, optional
            Maximum y-coordinate of the rod (default ``1.0``).
        ids_surface : tuple of three int or None, optional
            Surface IDs for the two end planes and the cylinder
            ``(yP0_id, yP1_id, cyl_id)`` (default ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the cylindrical rod.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 3``, ``r <= 0`` or ``y0 >= y1``.
        """
        assert len(ids_surface) == 3
        assert r > 0.0
        assert y0 < y1
        yP0 = openmc.YPlane(y0, surface_id=ids_surface[0])
        yP1 = openmc.YPlane(y1, surface_id=ids_surface[1])
        cylinder = openmc.YCylinder(x0=x0, z0=z0, r=r, surface_id=ids_surface[2])
        return -cylinder & +yP0 & -yP1

    @staticmethod
    def ZRod(
        x0: float = 0.0,
        y0: float = 0.0,
        r: float = 1.0,
        z0: float = -1.0,
        z1: float = 1.0,
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a cylindrical rod aligned along the z-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the cylinder axis (default ``0.0``).
        y0 : float, optional
            y-coordinate of the cylinder axis (default ``0.0``).
        r : float, optional
            Cylinder radius; must be positive (default ``1.0``).
        z0 : float, optional
            Minimum z-coordinate of the rod (default ``-1.0``).
        z1 : float, optional
            Maximum z-coordinate of the rod (default ``1.0``).
        ids_surface : tuple of three int or None, optional
            Surface IDs for the two end planes and the cylinder
            ``(zP0_id, zP1_id, cyl_id)`` (default ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the cylindrical rod.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 3``, ``r <= 0`` or ``z0 >= z1``.
        """
        assert len(ids_surface) == 3
        assert r > 0.0
        assert z0 < z1
        zP0 = openmc.ZPlane(z0, surface_id=ids_surface[0])
        zP1 = openmc.ZPlane(z1, surface_id=ids_surface[1])
        cylinder = openmc.ZCylinder(x0=x0, y0=y0, r=r, surface_id=ids_surface[2])
        return -cylinder & +zP0 & -zP1

    @staticmethod
    def XRodParametric(
        r: float = 1.0,
        xLength: float = 2.0,
        origin: tuple = (0.,0.,0.),
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a cylindrical rod aligned along the x-axis, centered at ``origin``.

        Equivalent to :meth:`XRod`, but specified via total length and a
        centre point instead of explicit min/max x-bounds.

        Parameters
        ----------
        r : float, optional
            Cylinder radius; must be positive (default ``1.0``).
        xLength : float, optional
            Full extent of the rod along x (default ``2.0``).
        origin : tuple of three float, optional
            Centre of the rod, ``(x, y, z)``. Defaults to ``(0., 0., 0.)``.
        ids_surface : tuple of three int or None, optional
            Surface IDs, forwarded to :meth:`XRod` (default
            ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the cylindrical rod.

        Raises
        ------
        AssertionError
            Propagated from :meth:`XRod` if ``len(ids_surface) != 3``,
            ``r <= 0`` or ``xLength <= 0``.
        """
        x0 = origin[0] - xLength/2
        x1 = origin[0] + xLength/2
        y0 = origin[1]
        z0 = origin[2]
        return RegionGenerator.XRod(y0, z0, r, x0, x1, ids_surface)

    @staticmethod
    def YRodParametric(
        r: float = 1.0,
        yLength: float = 2.0,
        origin: tuple = (0.,0.,0.),
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a cylindrical rod aligned along the y-axis, centered at ``origin``.

        Equivalent to :meth:`YRod`, but specified via total length and a
        centre point instead of explicit min/max y-bounds.

        Parameters
        ----------
        r : float, optional
            Cylinder radius; must be positive (default ``1.0``).
        yLength : float, optional
            Full extent of the rod along y (default ``2.0``).
        origin : tuple of three float, optional
            Centre of the rod, ``(x, y, z)``. Defaults to ``(0., 0., 0.)``.
        ids_surface : tuple of three int or None, optional
            Surface IDs, forwarded to :meth:`YRod` (default
            ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the cylindrical rod.

        Raises
        ------
        AssertionError
            Propagated from :meth:`YRod` if ``len(ids_surface) != 3``,
            ``r <= 0`` or ``yLength <= 0``.
        """
        x0 = origin[0]
        y0 = origin[1] - yLength/2
        y1 = origin[1] + yLength/2
        z0 = origin[2]
        return RegionGenerator.YRod(x0, z0, r, y0, y1, ids_surface)

    @staticmethod
    def ZRodParametric(
        r: float = 1.0,
        zLength: float = 2.0,
        origin: tuple = (0.,0.,0.),
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a cylindrical rod aligned along the z-axis, centered at ``origin``.

        Equivalent to :meth:`ZRod`, but specified via total length and a
        centre point instead of explicit min/max z-bounds.

        Parameters
        ----------
        r : float, optional
            Cylinder radius; must be positive (default ``1.0``).
        zLength : float, optional
            Full extent of the rod along z (default ``2.0``).
        origin : tuple of three float, optional
            Centre of the rod, ``(x, y, z)``. Defaults to ``(0., 0., 0.)``.
        ids_surface : tuple of three int or None, optional
            Surface IDs, forwarded to :meth:`ZRod` (default
            ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the cylindrical rod.

        Raises
        ------
        AssertionError
            Propagated from :meth:`ZRod` if ``len(ids_surface) != 3``,
            ``r <= 0`` or ``zLength <= 0``.
        """
        x0 = origin[0] 
        y0 = origin[1]
        z0 = origin[2] - zLength/2
        z1 = origin[2] + zLength/2
        return RegionGenerator.ZRod(x0, y0, r, z0, z1, ids_surface)

    @staticmethod
    def Rod(
        x0: float = 0.0,
        y0: float = 0.0,
        z0: float = 0.0,
        vx: float = 0.0,
        vy: float = 0.0,
        vz: float = 1.0,
        r: float = 1.0,
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a cylindrical rod aligned along an arbitrary vector.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the cylinder base point (default ``0.0``).
        y0 : float, optional
            y-coordinate of the cylinder base point (default ``0.0``).
        z0 : float, optional
            z-coordinate of the cylinder base point (default ``0.0``).
        vx : float, optional
            x-component of the cylinder axis (default ``0.0``).
        vy : float, optional
            y-component of the cylinder axis (default ``0.0``).
        vz : float, optional
            z-component of the cylinder axis (default ``1.0``).
        r : float, optional
            Cylinder radius; must be positive (default ``1.0``).
        ids_surface : tuple of three int or None, optional
            Surface IDs for the planes and cylinder (default ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the arbitrarily oriented cylindrical rod.

        Raises
        ------
        AssertionError
            If ``r <= 0`` or if the axis vector ``(vx, vy, vz)`` has zero length.
        """
        assert r > 0.0
        h = (vx**2 + vy**2 + vz**2) ** 0.5
        assert h > 0.0, "Axis vector must have non-zero length."
        region = RegionGenerator.ZRod(0.0, 0.0, r, 0.0, h, ids_surface)
        alpha = np.degrees(np.arccos(vz / h))
        if vz == h:
            beta = 0.0
        else:
            beta = np.degrees(np.arccos((vx / h) / (1 - (vz / h) ** 2) ** 0.5))
        if vy < 0.0:
            beta = -beta
        rotated_region = region.rotate((0.0, alpha, beta), order="xyz")
        translated_region = rotated_region.translate((x0, y0, z0))
        return translated_region

    @staticmethod
    def XRodHollow(
        y0: float = 0.0,
        z0: float = 0.0,
        r0: float = 0.5,
        r1: float = 1.0,
        x0: float = -1.0,
        x1: float = 1.0,
        ids_surface=(None, None, None, None),
    ) -> openmc.Region:
        """
        Create a hollow cylindrical rod aligned along the x-axis.

        Parameters
        ----------
        y0 : float, optional
            y-coordinate of the cylinder axis (default ``0.0``).
        z0 : float, optional
            z-coordinate of the cylinder axis (default ``0.0``).
        r0 : float, optional
            Inner radius; must be less than ``r1`` (default ``0.5``).
        r1 : float, optional
            Outer radius; must be greater than ``r0`` (default ``1.0``).
        x0 : float, optional
            Minimum x-coordinate of the rod (default ``-1.0``).
        x1 : float, optional
            Maximum x-coordinate of the rod (default ``1.0``).
        ids_surface : tuple of four int or None, optional
            Surface IDs for the two end planes and the two cylinders
            ``(xP0_id, xP1_id, inner_cyl_id, outer_cyl_id)`` (default ``(None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the hollow cylindrical rod.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 4``, ``r0 >= r1`` or ``x0 >= x1``.
        """
        assert len(ids_surface) == 4
        assert r0 < r1
        assert x0 < x1
        xP0 = openmc.XPlane(x0, surface_id=ids_surface[0])
        xP1 = openmc.XPlane(x1, surface_id=ids_surface[1])
        cylinder0 = openmc.XCylinder(y0=y0, z0=z0, r=r0, surface_id=ids_surface[2])
        cylinder1 = openmc.XCylinder(y0=y0, z0=z0, r=r1, surface_id=ids_surface[3])
        return +cylinder0 & -cylinder1 & +xP0 & -xP1

    @staticmethod
    def YRodHollow(
        x0: float = 0.0,
        z0: float = 0.0,
        r0: float = 0.5,
        r1: float = 1.0,
        y0: float = -1.0,
        y1: float = 1.0,
        ids_surface=(None, None, None, None),
    ) -> openmc.Region:
        """
        Create a hollow cylindrical rod aligned along the y-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the cylinder axis (default ``0.0``).
        z0 : float, optional
            z-coordinate of the cylinder axis (default ``0.0``).
        r0 : float, optional
            Inner radius; must be less than ``r1`` (default ``0.5``).
        r1 : float, optional
            Outer radius; must be greater than ``r0`` (default ``1.0``).
        y0 : float, optional
            Minimum y-coordinate of the rod (default ``-1.0``).
        y1 : float, optional
            Maximum y-coordinate of the rod (default ``1.0``).
        ids_surface : tuple of four int or None, optional
            Surface IDs for the two end planes and the two cylinders
            ``(yP0_id, yP1_id, inner_cyl_id, outer_cyl_id)`` (default ``(None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the hollow cylindrical rod.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 4``, ``r0 >= r1`` or ``y0 >= y1``.
        """
        assert len(ids_surface) == 4
        assert r0 < r1
        assert y0 < y1
        yP0 = openmc.YPlane(y0, surface_id=ids_surface[0])
        yP1 = openmc.YPlane(y1, surface_id=ids_surface[1])
        cylinder0 = openmc.YCylinder(x0=x0, z0=z0, r=r0, surface_id=ids_surface[2])
        cylinder1 = openmc.YCylinder(x0=x0, z0=z0, r=r1, surface_id=ids_surface[3])
        return +cylinder0 & -cylinder1 & +yP0 & -yP1

    @staticmethod
    def ZRodHollow(
        x0: float = 0.0,
        y0: float = 0.0,
        r0: float = 0.5,
        r1: float = 1.0,
        z0: float = -1.0,
        z1: float = 1.0,
        ids_surface=(None, None, None, None),
    ) -> openmc.Region:
        """
        Create a hollow cylindrical rod aligned along the z-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the cylinder axis (default ``0.0``).
        y0 : float, optional
            y-coordinate of the cylinder axis (default ``0.0``).
        r0 : float, optional
            Inner radius; must be less than ``r1`` (default ``0.5``).
        r1 : float, optional
            Outer radius; must be greater than ``r0`` (default ``1.0``).
        z0 : float, optional
            Minimum z-coordinate of the rod (default ``-1.0``).
        z1 : float, optional
            Maximum z-coordinate of the rod (default ``1.0``).
        ids_surface : tuple of four int or None, optional
            Surface IDs for the two end planes and the two cylinders
            ``(zP0_id, zP1_id, inner_cyl_id, outer_cyl_id)`` (default ``(None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the hollow cylindrical rod.

        Raises
        ------
        AssertionError
            If ``len(ids_surface) != 4``, ``r0 >= r1`` or ``z0 >= z1``.
        """
        assert len(ids_surface) == 4
        assert r0 < r1
        assert z0 < z1
        zP0 = openmc.ZPlane(z0, surface_id=ids_surface[0])
        zP1 = openmc.ZPlane(z1, surface_id=ids_surface[1])
        cylinder0 = openmc.ZCylinder(x0=x0, y0=y0, r=r0, surface_id=ids_surface[2])
        cylinder1 = openmc.ZCylinder(x0=x0, y0=y0, r=r1, surface_id=ids_surface[3])
        return +cylinder0 & -cylinder1 & +zP0 & -zP1

    @staticmethod
    def XStitchedRods(
        y0: float = 0.0,
        z0: float = 0.0,
        rs: list[float] = [1.0],
        xs: list[float] = [-1.0, +1.0],
        ids_surface=[],
    ) -> openmc.Region:
        """
        Create stitched cylindrical rods aligned along the x-axis.

        Parameters
        ----------
        y0 : float, optional
            y-coordinate of the cylinder axes (default ``0.0``).
        z0 : float, optional
            z-coordinate of the cylinder axes (default ``0.0``).
        rs : list of float, optional
            Radii of the individual cylinders (default ``[1.0]``).
        xs : list of float, optional
            x-coordinates of the delimiting planes; length must be ``len(rs) + 1``
            (default ``[-1.0, +1.0]``).
        ids_surface : list of int or None, optional
            Surface IDs for the planes and cylinders. Length must be ``0`` or
            ``len(xs) + len(rs)`` (default empty list).

        Returns
        -------
        openmc.Region
            The region representing the stitched cylindrical rods.

        Raises
        ------
        AssertionError
            If ``len(xs) != len(rs) + 1``, if ``ids_surface`` has an invalid length,
            or if any entry in ``xs`` is not strictly increasing.
        """
        assert len(xs) == len(rs) + 1
        assert len(ids_surface) == 0 or len(ids_surface) == len(xs) + len(rs)
        for i in range(0, len(xs)):
            if i > 0:
                assert (
                    xs[i] > xs[i - 1]
                ), f"{xs[i]} is smaller than {xs[i-1]}, but is placed before in the list."
        # Create planes
        xPlanes, rPlanes = [], []
        for i, x in enumerate(xs):
            id_surface = ids_surface[i] if len(ids_surface) > 0 else None
            plane = openmc.XPlane(x0=x, surface_id=id_surface)
            xPlanes.append(plane)
        for i, r in enumerate(rs):
            id_surface = ids_surface[i + len(xs)] if len(ids_surface) > 0 else None
            plane = openmc.XCylinder(y0=y0, z0=z0, r=r, surface_id=id_surface)
            rPlanes.append(plane)
        # Stitch regions
        rgStiched = None
        for i in range(0, len(rs)):
            cyl = rPlanes[i]
            x0 = xPlanes[i]
            x1 = xPlanes[i + 1]
            if rgStiched is None:
                rgStiched = +x0 & -x1 & -cyl
            else:
                rgStiched = rgStiched | (+x0 & -x1 & -cyl)
        return rgStiched

    @staticmethod
    def YStitchedRods(
        x0: float = 0.0,
        z0: float = 0.0,
        rs: list[float] = [1.0],
        ys: list[float] = [-1.0, +1.0],
        ids_surface=[],
    ) -> openmc.Region:
        """
        Create stitched cylindrical rods aligned along the y-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the cylinder axes (default ``0.0``).
        z0 : float, optional
            z-coordinate of the cylinder axes (default ``0.0``).
        rs : list of float, optional
            Radii of the individual cylinders (default ``[1.0]``).
        ys : list of float, optional
            y-coordinates of the delimiting planes; length must be ``len(rs) + 1``
            (default ``[-1.0, +1.0]``).
        ids_surface : list of int or None, optional
            Surface IDs for the planes and cylinders. Length must be ``0`` or
            ``len(ys) + len(rs)`` (default empty list).

        Returns
        -------
        openmc.Region
            The region representing the stitched cylindrical rods.

        Raises
        ------
        AssertionError
            If ``len(ys) != len(rs) + 1``, if ``ids_surface`` has an invalid length,
            or if any entry in ``ys`` is not strictly increasing.
        """
        assert len(ys) == len(rs) + 1
        assert len(ids_surface) == 0 or len(ids_surface) == len(ys) + len(rs)
        for i in range(0, len(ys)):
            if i > 0:
                assert (
                    ys[i] > ys[i - 1]
                ), f"{ys[i]} is smaller than {ys[i-1]}, but is placed before in the list."
        # Create planes
        yPlanes, rPlanes = [], []
        for i, y in enumerate(ys):
            id_surface = ids_surface[i] if len(ids_surface) > 0 else None
            plane = openmc.YPlane(y0=y, surface_id=id_surface)
            yPlanes.append(plane)
        for i, r in enumerate(rs):
            id_surface = ids_surface[i + len(ys)] if len(ids_surface) > 0 else None
            plane = openmc.YCylinder(x0=x0, z0=z0, r=r, surface_id=id_surface)
            rPlanes.append(plane)
        # Stitch regions
        rgStiched = None
        for i in range(0, len(rs)):
            cyl = rPlanes[i]
            y0 = yPlanes[i]
            y1 = yPlanes[i + 1]
            if rgStiched is None:
                rgStiched = +y0 & -y1 & -cyl
            else:
                rgStiched = rgStiched | (+y0 & -y1 & -cyl)
        return rgStiched

    @staticmethod
    def ZStitchedRods(
        x0: float = 0.0,
        y0: float = 0.0,
        rs: list[float] = [1.0],
        zs: list[float] = [-1.0, +1.0],
        ids_surface=[],
    ) -> openmc.Region:
        """
        Create stitched cylindrical rods aligned along the z-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the cylinder axes (default ``0.0``).
        y0 : float, optional
            y-coordinate of the cylinder axes (default ``0.0``).
        rs : list of float, optional
            Radii of the individual cylinders (default ``[1.0]``).
        zs : list of float, optional
            z-coordinates of the delimiting planes; length must be ``len(rs) + 1``
            (default ``[-1.0, +1.0]``).
        ids_surface : list of int or None, optional
            Surface IDs for the planes and cylinders. Length must be ``0`` or
            ``len(zs) + len(rs)`` (default empty list).

        Returns
        -------
        openmc.Region
            The region representing the stitched cylindrical rods.

        Raises
        ------
        AssertionError
            If ``len(zs) != len(rs) + 1``, if ``ids_surface`` has an invalid length,
            or if any entry in ``zs`` is not strictly increasing.
        """
        assert len(zs) == len(rs) + 1
        assert len(ids_surface) == 0 or len(ids_surface) == len(zs) + len(rs)
        for i in range(0, len(zs)):
            if i > 0:
                assert (
                    zs[i] > zs[i - 1]
                ), f"{zs[i]} is smaller than {zs[i-1]}, but is placed before in the list."
        # Create planes
        zPlanes, rPlanes = [], []
        for i, z in enumerate(zs):
            id_surface = ids_surface[i] if len(ids_surface) > 0 else None
            plane = openmc.ZPlane(z0=z, surface_id=id_surface)
            zPlanes.append(plane)
        for i, r in enumerate(rs):
            id_surface = ids_surface[i + len(zs)] if len(ids_surface) > 0 else None
            plane = openmc.ZCylinder(x0=x0, y0=y0, r=r, surface_id=id_surface)
            rPlanes.append(plane)
        # Stitch regions
        rgStiched = None
        for i in range(0, len(rs)):
            cyl = rPlanes[i]
            z0 = zPlanes[i]
            z1 = zPlanes[i + 1]
            if rgStiched is None:
                rgStiched = +z0 & -z1 & -cyl
            else:
                rgStiched = rgStiched | (+z0 & -z1 & -cyl)
        return rgStiched

    @staticmethod
    def XTruncatedCone(
        y0: float = 0.0,
        z0: float = 0.0,
        r0: float = 1.0,
        r1: float = 1.1,
        x0: float = -1.0,
        x1: float = 1.0,
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a truncated cone region aligned along the x-axis.

        Parameters
        ----------
        y0 : float, optional
            y-coordinate of the cone apex (default ``0.0``).
        z0 : float, optional
            z-coordinate of the cone apex (default ``0.0``).
        r0 : float, optional
            Radius at ``x0`` (default ``1.0``).
        r1 : float, optional
            Radius at ``x1`` (default ``1.1``).
        x0 : float, optional
            Starting x-coordinate (default ``-1.0``).
        x1 : float, optional
            Ending x-coordinate (default ``1.0``).
        ids_surface : tuple of three int or None, optional
            Surface IDs for the two end planes and the cone
            ``(xP0_id, xP1_id, cone_id)`` (default ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the truncated cone.

        Raises
        ------
        AssertionError
            If ``r0 <= 0``, ``r1 <= 0``, ``r0 == r1``, or ``x0 >= x1``.
        """
        assert r1 != r0
        assert r0 > 0.0 and r1 > 0.0
        assert x0 < x1
        xref = (x0 * r1 - x1 * r0) / (r1 - r0)
        tan2 = (r1 / (x1 - xref)) ** 2
        xP0 = openmc.XPlane(x0=x0, surface_id=ids_surface[0])
        xP1 = openmc.XPlane(x0=x1, surface_id=ids_surface[1])
        cone = openmc.XCone(x0=xref, y0=y0, z0=z0, r2=tan2, surface_id=ids_surface[2])
        return -cone & +xP0 & -xP1

    @staticmethod
    def YTruncatedCone(
        x0: float = 0.0,
        z0: float = 0.0,
        r0: float = 1.0,
        r1: float = 1.1,
        y0: float = -1.0,
        y1: float = 1.0,
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a truncated cone region aligned along the y-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the cone apex (default ``0.0``).
        z0 : float, optional
            z-coordinate of the cone apex (default ``0.0``).
        r0 : float, optional
            Radius at ``y0`` (default ``1.0``).
        r1 : float, optional
            Radius at ``y1`` (default ``1.1``).
        y0 : float, optional
            Starting y-coordinate (default ``-1.0``).
        y1 : float, optional
            Ending y-coordinate (default ``1.0``).
        ids_surface : tuple of three int or None, optional
            Surface IDs for the two end planes and the cone
            ``(yP0_id, yP1_id, cone_id)`` (default ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the truncated cone.

        Raises
        ------
        AssertionError
            If ``r0 <= 0``, ``r1 <= 0``, ``r0 == r1`` or ``y0 >= y1``.
        """
        assert r1 != r0
        assert r0 > 0.0 and r1 > 0.0
        assert y0 < y1
        yref = (y0 * r1 - y1 * r0) / (r1 - r0)
        tan2 = (r1 / (y1 - yref)) ** 2
        yP0 = openmc.YPlane(y0=y0, surface_id=ids_surface[0])
        yP1 = openmc.YPlane(y0=y1, surface_id=ids_surface[1])
        cone = openmc.YCone(x0=x0, y0=yref, z0=z0, r2=tan2, surface_id=ids_surface[2])
        return -cone & +yP0 & -yP1

    @staticmethod
    def ZTruncatedCone(
        x0: float = 0.0,
        y0: float = 0.0,
        r0: float = 1.0,
        r1: float = 1.1,
        z0: float = -1.0,
        z1: float = 1.0,
        ids_surface=(None, None, None),
    ) -> openmc.Region:
        """
        Create a truncated cone region aligned along the z-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the cone apex (default ``0.0``).
        y0 : float, optional
            y-coordinate of the cone apex (default ``0.0``).
        r0 : float, optional
            Radius at ``z0`` (default ``1.0``).
        r1 : float, optional
            Radius at ``z1`` (default ``1.1``).
        z0 : float, optional
            Starting z-coordinate (default ``-1.0``).
        z1 : float, optional
            Ending z-coordinate (default ``1.0``).
        ids_surface : tuple of three int or None, optional
            Surface IDs for the two end planes and the cone
            ``(zP0_id, zP1_id, cone_id)`` (default ``(None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the truncated cone.

        Raises
        ------
        AssertionError
            If ``r0 <= 0``, ``r1 <= 0``, ``r0 == r1`` or ``z0 >= z1``.
        """
        assert r1 != r0
        assert r0 > 0.0 and r1 > 0.0
        assert z0 < z1
        zref = (z0 * r1 - z1 * r0) / (r1 - r0)
        tan2 = (r1 / (z1 - zref)) ** 2
        zP0 = openmc.ZPlane(z0=z0, surface_id=ids_surface[0])
        zP1 = openmc.ZPlane(z0=z1, surface_id=ids_surface[1])
        cone = openmc.ZCone(x0=x0, y0=y0, z0=zref, r2=tan2, surface_id=ids_surface[2])
        return -cone & +zP0 & -zP1

    @staticmethod
    def XHexagon(
        y0: float = 0.0,
        z0: float = 0.0,
        d: float = 1.0,
        ids_surface=(None, None, None, None, None, None),
    ) -> openmc.Region:
        """
        Generate a hexagonal region with its normal parallel to the x-axis.

        Parameters
        ----------
        y0 : float, optional
            y-coordinate shift of the hexagon centre (default ``0.0``).
        z0 : float, optional
            z-coordinate shift of the hexagon centre (default ``0.0``).
        d : float, optional
            Distance from the origin to each side (default ``1.0``).
        ids_surface : tuple of six int or None, optional
            Surface IDs for the six bounding planes
            ``(NE, E, SE, SW, W, NW)`` (default ``(None, None, None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the hexagon.

        Raises
        ------
        AssertionError
            If ``d <= 0``.
        """
        assert d > 0.0
        planeNE = openmc.Plane(
            a=0.0,
            b=+0.5,
            c=+(3**0.5) / 2,
            d=d + 0.5 * y0 + z0 * 3**0.5 / 2,
            surface_id=ids_surface[0],
        )
        planeE = openmc.Plane(a=0.0, b=+1.0, c=0.0, d=d + y0, surface_id=ids_surface[1])
        planeSE = openmc.Plane(
            a=0.0,
            b=+0.5,
            c=-(3**0.5) / 2,
            d=d + 0.5 * y0 - z0 * 3**0.5 / 2,
            surface_id=ids_surface[2],
        )
        planeSW = openmc.Plane(
            a=0.0,
            b=-0.5,
            c=-(3**0.5) / 2,
            d=d - 0.5 * y0 - z0 * 3**0.5 / 2,
            surface_id=ids_surface[3],
        )
        planeW = openmc.Plane(a=0.0, b=-1.0, c=0.0, d=d - y0, surface_id=ids_surface[4])
        planeNW = openmc.Plane(
            a=0.0,
            b=-0.5,
            c=+(3**0.5) / 2,
            d=d - 0.5 * y0 + z0 * 3**0.5 / 2,
            surface_id=ids_surface[5],
        )
        return -planeNE & -planeE & -planeSE & -planeSW & -planeW & -planeNW

    @staticmethod
    def YHexagon(
        x0: float = 0.0,
        z0: float = 0.0,
        d: float = 1.0,
        ids_surface=(None, None, None, None, None, None),
    ) -> openmc.Region:
        """
        Generate a hexagonal region with its normal parallel to the y-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate shift of the hexagon centre (default ``0.0``).
        z0 : float, optional
            z-coordinate shift of the hexagon centre (default ``0.0``).
        d : float, optional
            Distance from the origin to each side (default ``1.0``).
        ids_surface : tuple of six int or None, optional
            Surface IDs for the six bounding planes
            ``(NE, E, SE, SW, W, NW)`` (default ``(None, None, None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the hexagon.

        Raises
        ------
        AssertionError
            If ``d <= 0``.
        """
        assert d > 0.0
        planeNE = openmc.Plane(
            a=+0.5,
            b=0.0,
            c=+(3**0.5) / 2,
            d=d + 0.5 * x0 + z0 * 3**0.5 / 2,
            surface_id=ids_surface[0],
        )
        planeE = openmc.Plane(a=+1.0, b=0.0, c=0.0, d=d + x0, surface_id=ids_surface[1])
        planeSE = openmc.Plane(
            a=+0.5,
            b=0.0,
            c=-(3**0.5) / 2,
            d=d + 0.5 * x0 - z0 * 3**0.5 / 2,
            surface_id=ids_surface[2],
        )
        planeSW = openmc.Plane(
            a=-0.5,
            b=0.0,
            c=-(3**0.5) / 2,
            d=d - 0.5 * x0 - z0 * 3**0.5 / 2,
            surface_id=ids_surface[3],
        )
        planeW = openmc.Plane(a=-1.0, b=0.0, c=0.0, d=d - x0, surface_id=ids_surface[4])
        planeNW = openmc.Plane(
            a=-0.5,
            b=0.0,
            c=+(3**0.5) / 2,
            d=d - 0.5 * x0 + z0 * 3**0.5 / 2,
            surface_id=ids_surface[5],
        )
        return -planeNE & -planeE & -planeSE & -planeSW & -planeW & -planeNW

    @staticmethod
    def ZHexagon(
        x0: float = 0.0,
        y0: float = 0.0,
        d: float = 1.0,
        ids_surface=(None, None, None, None, None, None),
    ) -> openmc.Region:
        """
        Generate a hexagonal region with its normal parallel to the z-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate shift of the hexagon centre (default ``0.0``).
        y0 : float, optional
            y-coordinate shift of the hexagon centre (default ``0.0``).
        d : float, optional
            Distance from the origin to each side (default ``1.0``).
        ids_surface : tuple of six int or None, optional
            Surface IDs for the six bounding planes
            ``(NE, E, SE, SW, W, NW)`` (default ``(None, None, None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The region representing the hexagon.

        Raises
        ------
        AssertionError
            If ``d <= 0``.
        """
        assert d > 0.0
        planeNE = openmc.Plane(
            a=+0.5,
            b=+(3**0.5) / 2,
            c=0.0,
            d=d + 0.5 * x0 + y0 * 3**0.5 / 2,
            surface_id=ids_surface[0],
        )
        planeE = openmc.Plane(a=+1.0, b=0.0, c=0.0, d=d + x0, surface_id=ids_surface[1])
        planeSE = openmc.Plane(
            a=+0.5,
            b=-(3**0.5) / 2,
            c=0.0,
            d=d + 0.5 * x0 - y0 * 3**0.5 / 2,
            surface_id=ids_surface[2],
        )
        planeSW = openmc.Plane(
            a=-0.5,
            b=-(3**0.5) / 2,
            c=0.0,
            d=d - 0.5 * x0 - y0 * 3**0.5 / 2,
            surface_id=ids_surface[3],
        )
        planeW = openmc.Plane(a=-1.0, b=0.0, c=0.0, d=d - x0, surface_id=ids_surface[4])
        planeNW = openmc.Plane(
            a=-0.5,
            b=+(3**0.5) / 2,
            c=0.0,
            d=d - 0.5 * x0 + y0 * 3**0.5 / 2,
            surface_id=ids_surface[5],
        )
        return -planeNE & -planeE & -planeSE & -planeSW & -planeW & -planeNW

    @staticmethod
    def XHexagonExtruded(
        y0: float = 0.0,
        z0: float = 0.0,
        d: float = 1.0,
        x0: float = -1.0,
        x1: float = +1.0,
        ids_surface=(None, None, None, None, None, None, None, None),
    ) -> openmc.Region:
        """
        Generate an extruded hexagonal region with its normal parallel to the x-axis.

        Parameters
        ----------
        y0 : float, optional
            y-coordinate shift of the hexagon centre (default ``0.0``).
        z0 : float, optional
            z-coordinate shift of the hexagon centre (default ``0.0``).
        d : float, optional
            Distance from the origin to each side (default ``1.0``).
        x0 : float, optional
            Starting x-coordinate for extrusion (default ``-1.0``).
        x1 : float, optional
            Ending x-coordinate for extrusion (default ``+1.0``).
        ids_surface : tuple of eight int or None, optional
            Surface IDs for the six hexagon planes followed by the two extrusion planes
            ``(NE, E, SE, SW, W, NW, xP0, xP1)`` (default ``(None, None, None, None, None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The extruded hexagonal region.

        Raises
        ------
        AssertionError
            If ``d <= 0`` or ``x0 >= x1``.
        """
        assert d > 0.0
        assert x0 < x1
        planeNE = openmc.Plane(
            a=0.0,
            b=+0.5,
            c=+(3**0.5) / 2,
            d=d + 0.5 * y0 + z0 * 3**0.5 / 2,
            surface_id=ids_surface[0],
        )
        planeE = openmc.Plane(a=0.0, b=+1.0, c=0.0, d=d + y0, surface_id=ids_surface[1])
        planeSE = openmc.Plane(
            a=0.0,
            b=+0.5,
            c=-(3**0.5) / 2,
            d=d + 0.5 * y0 - z0 * 3**0.5 / 2,
            surface_id=ids_surface[2],
        )
        planeSW = openmc.Plane(
            a=0.0,
            b=-0.5,
            c=-(3**0.5) / 2,
            d=d - 0.5 * y0 - z0 * 3**0.5 / 2,
            surface_id=ids_surface[3],
        )
        planeW = openmc.Plane(a=0.0, b=-1.0, c=0.0, d=d - y0, surface_id=ids_surface[4])
        planeNW = openmc.Plane(
            a=0.0,
            b=-0.5,
            c=+(3**0.5) / 2,
            d=d - 0.5 * y0 + z0 * 3**0.5 / 2,
            surface_id=ids_surface[5],
        )
        xP0 = openmc.XPlane(x0, surface_id=ids_surface[6])
        xP1 = openmc.XPlane(x1, surface_id=ids_surface[7])
        return (
            -planeNE & -planeE & -planeSE & -planeSW & -planeW & -planeNW & +xP0 & -xP1
        )

    @staticmethod
    def YHexagonExtruded(
        x0: float = 0.0,
        z0: float = 0.0,
        d: float = 1.0,
        y0: float = -1.0,
        y1: float = +1.0,
        ids_surface=(None, None, None, None, None, None, None, None),
    ) -> openmc.Region:
        """
        Generate an extruded hexagonal region with its normal parallel to the y-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate shift of the hexagon centre (default ``0.0``).
        z0 : float, optional
            z-coordinate shift of the hexagon centre (default ``0.0``).
        d : float, optional
            Distance from the origin to each side (default ``1.0``).
        y0 : float, optional
            Starting y-coordinate for extrusion (default ``-1.0``).
        y1 : float, optional
            Ending y-coordinate for extrusion (default ``+1.0``).
        ids_surface : tuple of eight int or None, optional
            Surface IDs for the six hexagon planes followed by the two extrusion planes
            ``(NE, E, SE, SW, W, NW, yP0, yP1)`` (default ``(None, None, None, None, None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The extruded hexagonal region.

        Raises
        ------
        AssertionError
            If ``d <= 0`` or ``y0 >= y1``.
        """
        assert d > 0.0
        assert y0 < y1
        planeNE = openmc.Plane(
            a=+0.5,
            b=0.0,
            c=+(3**0.5) / 2,
            d=d + 0.5 * x0 + z0 * 3**0.5 / 2,
            surface_id=ids_surface[0],
        )
        planeE = openmc.Plane(a=+1.0, b=0.0, c=0.0, d=d + x0, surface_id=ids_surface[1])
        planeSE = openmc.Plane(
            a=+0.5,
            b=0.0,
            c=-(3**0.5) / 2,
            d=d + 0.5 * x0 - z0 * 3**0.5 / 2,
            surface_id=ids_surface[2],
        )
        planeSW = openmc.Plane(
            a=-0.5,
            b=0.0,
            c=-(3**0.5) / 2,
            d=d - 0.5 * x0 - z0 * 3**0.5 / 2,
            surface_id=ids_surface[3],
        )
        planeW = openmc.Plane(a=-1.0, b=0.0, c=0.0, d=d - x0, surface_id=ids_surface[4])
        planeNW = openmc.Plane(
            a=-0.5,
            b=0.0,
            c=+(3**0.5) / 2,
            d=d - 0.5 * x0 + z0 * 3**0.5 / 2,
            surface_id=ids_surface[5],
        )
        yP0 = openmc.YPlane(y0, surface_id=ids_surface[6])
        yP1 = openmc.YPlane(y1, surface_id=ids_surface[7])
        return (
            -planeNE & -planeE & -planeSE & -planeSW & -planeW & -planeNW & +yP0 & -yP1
        )

    @staticmethod
    def ZHexagonExtruded(
        x0: float = 0.0,
        y0: float = 0.0,
        d: float = 1.0,
        z0: float = -1.0,
        z1: float = +1.0,
        ids_surface=(None, None, None, None, None, None, None, None),
    ) -> openmc.Region:
        """
        Generate an extruded hexagonal region with its normal parallel to the z-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate shift of the hexagon centre (default ``0.0``).
        y0 : float, optional
            y-coordinate shift of the hexagon centre (default ``0.0``).
        d : float, optional
            Distance from the origin to each side (default ``1.0``).
        z0 : float, optional
            Starting z-coordinate for extrusion (default ``-1.0``).
        z1 : float, optional
            Ending z-coordinate for extrusion (default ``+1.0``).
        ids_surface : tuple of eight int or None, optional
            Surface IDs for the six hexagon planes followed by the two extrusion planes
            ``(NE, E, SE, SW, W, NW, zP0, zP1)`` (default ``(None, None, None, None, None, None, None, None)``).

        Returns
        -------
        openmc.Region
            The extruded hexagonal region.

        Raises
        ------
        AssertionError
            If ``d <= 0`` or ``z0 >= z1``.
        """
        assert d > 0.0
        assert z0 < z1
        planeNE = openmc.Plane(
            a=+0.5,
            b=+(3**0.5) / 2,
            c=0.0,
            d=d + 0.5 * x0 + y0 * 3**0.5 / 2,
            surface_id=ids_surface[0],
        )
        planeE = openmc.Plane(a=+1.0, b=0.0, c=0.0, d=d + x0, surface_id=ids_surface[1])
        planeSE = openmc.Plane(
            a=+0.5,
            b=-(3**0.5) / 2,
            c=0.0,
            d=d + 0.5 * x0 - y0 * 3**0.5 / 2,
            surface_id=ids_surface[2],
        )
        planeSW = openmc.Plane(
            a=-0.5,
            b=-(3**0.5) / 2,
            c=0.0,
            d=d - 0.5 * x0 - y0 * 3**0.5 / 2,
            surface_id=ids_surface[3],
        )
        planeW = openmc.Plane(a=-1.0, b=0.0, c=0.0, d=d - x0, surface_id=ids_surface[4])
        planeNW = openmc.Plane(
            a=-0.5,
            b=+(3**0.5) / 2,
            c=0.0,
            d=d - 0.5 * x0 + y0 * 3**0.5 / 2,
            surface_id=ids_surface[5],
        )
        zP0 = openmc.ZPlane(z0, surface_id=ids_surface[6])
        zP1 = openmc.ZPlane(z1, surface_id=ids_surface[7])
        return (
            -planeNE & -planeE & -planeSE & -planeSW & -planeW & -planeNW & +zP0 & -zP1
        )

    @staticmethod
    def XOctagon(
        y0: float = 0.0,
        z0: float = 0.0,
        d1: float = 1.0,
        d2: float = 1.1,
        ids_surface=(
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            None,
        ),
    ) -> openmc.Region:
        """
        Create an octagonal region aligned along the x-axis.

        Parameters
        ----------
        y0 : float, optional
            y-coordinate of the octagon centre (default ``0.0``).
        z0 : float, optional
            z-coordinate of the octagon centre (default ``0.0``).
        d1 : float, optional
            Distance from centre to the middle of the sides (default ``1.0``).
        d2 : float, optional
            Distance from centre to the corners (default ``1.1``).
        ids_surface : tuple of eight int or None, optional
            Surface IDs for the eight planes in the order
            ``(N, NE, E, SE, S, SW, W, NW)`` (default ``(None, ...)``).

        Returns
        -------
        openmc.Region
            The region representing the octagon.

        Raises
        ------
        AssertionError
            If ``d1 <= 0`` or ``d2 / sqrt(2)`` is not between ``0.5 * d1`` and ``d1``.
        """
        assert d1 > 0.0
        assert d2 / 2**0.5 > 0.5 * d1
        assert d2 / 2**0.5 < d1
        planeN = openmc.Plane(
            a=+0.0, b=+0.0, c=+1.0, d=+z0 + d1, surface_id=ids_surface[0]
        )
        planeNE = openmc.Plane(
            a=+0.0, b=+1.0, c=+1.0, d=+y0 + z0 + d2 * 2**0.5, surface_id=ids_surface[1]
        )
        planeE = openmc.Plane(
            a=+0.0, b=+1.0, c=+0.0, d=+y0 + d1, surface_id=ids_surface[2]
        )
        planeSE = openmc.Plane(
            a=+0.0, b=+1.0, c=-1.0, d=+y0 - z0 + d2 * 2**0.5, surface_id=ids_surface[3]
        )
        planeS = openmc.Plane(
            a=+0.0, b=+0.0, c=-1.0, d=-z0 + d1, surface_id=ids_surface[4]
        )
        planeSW = openmc.Plane(
            a=+0.0, b=-1.0, c=-1.0, d=-y0 - z0 + d2 * 2**0.5, surface_id=ids_surface[5]
        )
        planeW = openmc.Plane(
            a=+0.0, b=-1.0, c=+0.0, d=-y0 + d1, surface_id=ids_surface[6]
        )
        planeNW = openmc.Plane(
            a=+0.0, b=-1.0, c=+1.0, d=-y0 + z0 + d2 * 2**0.5, surface_id=ids_surface[7]
        )
        return (
            -planeN
            & -planeNE
            & -planeE
            & -planeSE
            & -planeS
            & -planeSW
            & -planeW
            & -planeNW
        )

    @staticmethod
    def YOctagon(
        x0: float = 0.0,
        z0: float = 0.0,
        d1: float = 1.0,
        d2: float = 1.1,
        ids_surface=(
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            None,
        ),
    ) -> openmc.Region:
        """
        Create an octagonal region aligned along the y-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the octagon centre (default ``0.0``).
        z0 : float, optional
            z-coordinate of the octagon centre (default ``0.0``).
        d1 : float, optional
            Distance from centre to the middle of the sides (default ``1.0``).
        d2 : float, optional
            Distance from centre to the corners (default ``1.1``).
        ids_surface : tuple of eight int or None, optional
            Surface IDs for the eight planes in the order
            ``(N, NE, E, SE, S, SW, W, NW)`` (default ``(None, ...)``).

        Returns
        -------
        openmc.Region
            The region representing the octagon.

        Raises
        ------
        AssertionError
            If ``d1 <= 0`` or ``d2 / sqrt(2)`` is not between ``0.5 * d1`` and ``d1``.
        """
        assert d1 > 0.0
        assert d2 / 2**0.5 > 0.5 * d1
        assert d2 / 2**0.5 < d1
        planeN = openmc.Plane(
            a=+0.0, b=+0.0, c=+1.0, d=+z0 + d1, surface_id=ids_surface[0]
        )
        planeNE = openmc.Plane(
            a=+1.0, b=+0.0, c=+1.0, d=+x0 + z0 + d2 * 2**0.5, surface_id=ids_surface[1]
        )
        planeE = openmc.Plane(
            a=+1.0, b=+0.0, c=+0.0, d=+x0 + d1, surface_id=ids_surface[2]
        )
        planeSE = openmc.Plane(
            a=+1.0, b=+0.0, c=-1.0, d=+x0 - z0 + d2 * 2**0.5, surface_id=ids_surface[3]
        )
        planeS = openmc.Plane(
            a=+0.0, b=+0.0, c=-1.0, d=-z0 + d1, surface_id=ids_surface[4]
        )
        planeSW = openmc.Plane(
            a=-1.0, b=+0.0, c=-1.0, d=-x0 - z0 + d2 * 2**0.5, surface_id=ids_surface[5]
        )
        planeW = openmc.Plane(
            a=-1.0, b=+0.0, c=+0.0, d=-x0 + d1, surface_id=ids_surface[6]
        )
        planeNW = openmc.Plane(
            a=-1.0, b=+0.0, c=+1.0, d=-x0 + z0 + d2 * 2**0.5, surface_id=ids_surface[7]
        )
        return (
            -planeN
            & -planeNE
            & -planeE
            & -planeSE
            & -planeS
            & -planeSW
            & -planeW
            & -planeNW
        )

    @staticmethod
    def ZOctagon(
        x0: float = 0.0,
        y0: float = 0.0,
        d1: float = 1.0,
        d2: float = 1.1,
        ids_surface=(
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            None,
        ),
    ) -> openmc.Region:
        """
        Create an octagonal region aligned along the z-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the octagon centre (default ``0.0``).
        y0 : float, optional
            y-coordinate of the octagon centre (default ``0.0``).
        d1 : float, optional
            Distance from centre to the middle of the sides (default ``1.0``).
        d2 : float, optional
            Distance from centre to the corners (default ``1.1``).
        ids_surface : tuple of eight int or None, optional
            Surface IDs for the eight planes in the order
            ``(N, NE, E, SE, S, SW, W, NW)`` (default ``(None, ...)``).

        Returns
        -------
        openmc.Region
            The region representing the octagon.

        Raises
        ------
        AssertionError
            If ``d1 <= 0`` or ``d2 / sqrt(2)`` is not between ``0.5 * d1`` and ``d1``.
        """
        assert d1 > 0.0
        assert d2 / 2**0.5 > 0.5 * d1
        assert d2 / 2**0.5 < d1
        planeN = openmc.Plane(
            a=+0.0, b=+1.0, c=+0.0, d=+y0 + d1, surface_id=ids_surface[0]
        )
        planeNE = openmc.Plane(
            a=+1.0, b=+1.0, c=+0.0, d=+x0 + y0 + d2 * 2**0.5, surface_id=ids_surface[1]
        )
        planeE = openmc.Plane(
            a=+1.0, b=+0.0, c=+0.0, d=+x0 + d1, surface_id=ids_surface[2]
        )
        planeSE = openmc.Plane(
            a=+1.0, b=-1.0, c=+0.0, d=+x0 - y0 + d2 * 2**0.5, surface_id=ids_surface[3]
        )
        planeS = openmc.Plane(
            a=+0.0, b=-1.0, c=+0.0, d=-y0 + d1, surface_id=ids_surface[4]
        )
        planeSW = openmc.Plane(
            a=-1.0, b=-1.0, c=+0.0, d=-x0 - y0 + d2 * 2**0.5, surface_id=ids_surface[5]
        )
        planeW = openmc.Plane(
            a=-1.0, b=+0.0, c=+0.0, d=-x0 + d1, surface_id=ids_surface[6]
        )
        planeNW = openmc.Plane(
            a=-1.0, b=+1.0, c=+0.0, d=-x0 + y0 + d2 * 2**0.5, surface_id=ids_surface[7]
        )
        return (
            -planeN
            & -planeNE
            & -planeE
            & -planeSE
            & -planeS
            & -planeSW
            & -planeW
            & -planeNW
        )

    @staticmethod
    def XOctagonExtruded(
        y0: float = 0.0,
        z0: float = 0.0,
        d1: float = 1.0,
        d2: float = 1.1,
        x0: float = -1.0,
        x1: float = 1.0,
        ids_surface=(
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            None,
        ),
    ) -> openmc.Region:
        """
        Create an extruded octagonal region aligned along the x-axis.

        Parameters
        ----------
        y0 : float, optional
            y-coordinate of the octagon centre (default ``0.0``).
        z0 : float, optional
            z-coordinate of the octagon centre (default ``0.0``).
        d1 : float, optional
            Distance from centre to the middle of the sides (default ``1.0``).
        d2 : float, optional
            Distance from centre to the corners (default ``1.1``).
        x0 : float, optional
            Starting x-coordinate for extrusion (default ``-1.0``).
        x1 : float, optional
            Ending x-coordinate for extrusion (default ``1.0``).
        ids_surface : tuple of ten int or None, optional
            Surface IDs for the eight octagon planes followed by the two extrusion planes
            ``(N, NE, E, SE, S, SW, W, NW, xP0, xP1)`` (default ``(None, ...)``).

        Returns
        -------
        openmc.Region
            The extruded octagonal region.

        Raises
        ------
        AssertionError
            If ``d1 <= 0``, ``d2 / sqrt(2)`` is not between ``0.5 * d1`` and ``d1``,
            or ``x0 >= x1``.
        """
        assert d1 > 0.0
        assert d2 / 2**0.5 > 0.5 * d1
        assert d2 / 2**0.5 < d1
        assert x0 < x1
        planeN = openmc.Plane(
            a=+0.0, b=+0.0, c=+1.0, d=+z0 + d1, surface_id=ids_surface[0]
        )
        planeNE = openmc.Plane(
            a=+0.0, b=+1.0, c=+1.0, d=+y0 + z0 + d2 * 2**0.5, surface_id=ids_surface[1]
        )
        planeE = openmc.Plane(
            a=+0.0, b=+1.0, c=+0.0, d=+y0 + d1, surface_id=ids_surface[2]
        )
        planeSE = openmc.Plane(
            a=+0.0, b=+1.0, c=-1.0, d=+y0 - z0 + d2 * 2**0.5, surface_id=ids_surface[3]
        )
        planeS = openmc.Plane(
            a=+0.0, b=+0.0, c=-1.0, d=-z0 + d1, surface_id=ids_surface[4]
        )
        planeSW = openmc.Plane(
            a=+0.0, b=-1.0, c=-1.0, d=-y0 - z0 + d2 * 2**0.5, surface_id=ids_surface[5]
        )
        planeW = openmc.Plane(
            a=+0.0, b=-1.0, c=+0.0, d=-y0 + d1, surface_id=ids_surface[6]
        )
        planeNW = openmc.Plane(
            a=+0.0, b=-1.0, c=+1.0, d=-y0 + z0 + d2 * 2**0.5, surface_id=ids_surface[7]
        )
        xP0 = openmc.XPlane(x0, surface_id=ids_surface[8])
        xP1 = openmc.XPlane(x1, surface_id=ids_surface[9])
        return (
            -planeN
            & -planeNE
            & -planeE
            & -planeSE
            & -planeS
            & -planeSW
            & -planeW
            & -planeNW
            & +xP0
            & -xP1
        )

    @staticmethod
    def YOctagonExtruded(
        x0: float = 0.0,
        z0: float = 0.0,
        d1: float = 1.0,
        d2: float = 1.1,
        y0: float = -1.0,
        y1: float = 1.0,
        ids_surface=(
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            None,
        ),
    ) -> openmc.Region:
        """
        Create an extruded octagonal region aligned along the y-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the octagon centre (default ``0.0``).
        z0 : float, optional
            z-coordinate of the octagon centre (default ``0.0``).
        d1 : float, optional
            Distance from centre to the middle of the sides (default ``1.0``).
        d2 : float, optional
            Distance from centre to the corners (default ``1.1``).
        y0 : float, optional
            Starting y-coordinate for extrusion (default ``-1.0``).
        y1 : float, optional
            Ending y-coordinate for extrusion (default ``1.0``).
        ids_surface : tuple of ten int or None, optional
            Surface IDs for the eight octagon planes followed by the two extrusion planes
            ``(N, NE, E, SE, S, SW, W, NW, yP0, yP1)`` (default ``(None, ...)``).

        Returns
        -------
        openmc.Region
            The extruded octagonal region.

        Raises
        ------
        AssertionError
            If ``d1 <= 0``, ``d2 / sqrt(2)`` is not between ``0.5 * d1`` and ``d1``,
            or ``y0 >= y1``.
        """
        assert d1 > 0.0
        assert d2 / 2**0.5 > 0.5 * d1
        assert d2 / 2**0.5 < d1
        assert y0 < y1
        planeN = openmc.Plane(
            a=+0.0, b=+0.0, c=+1.0, d=+z0 + d1, surface_id=ids_surface[0]
        )
        planeNE = openmc.Plane(
            a=+1.0, b=+0.0, c=+1.0, d=+x0 + z0 + d2 * 2**0.5, surface_id=ids_surface[1]
        )
        planeE = openmc.Plane(
            a=+1.0, b=+0.0, c=+0.0, d=+x0 + d1, surface_id=ids_surface[2]
        )
        planeSE = openmc.Plane(
            a=+1.0, b=+0.0, c=-1.0, d=+x0 - z0 + d2 * 2**0.5, surface_id=ids_surface[3]
        )
        planeS = openmc.Plane(
            a=+0.0, b=+0.0, c=-1.0, d=-z0 + d1, surface_id=ids_surface[4]
        )
        planeSW = openmc.Plane(
            a=-1.0, b=+0.0, c=-1.0, d=-x0 - z0 + d2 * 2**0.5, surface_id=ids_surface[5]
        )
        planeW = openmc.Plane(
            a=-1.0, b=+0.0, c=+0.0, d=-x0 + d1, surface_id=ids_surface[6]
        )
        planeNW = openmc.Plane(
            a=-1.0, b=+0.0, c=+1.0, d=-x0 + z0 + d2 * 2**0.5, surface_id=ids_surface[7]
        )
        yP0 = openmc.YPlane(y0, surface_id=ids_surface[8])
        yP1 = openmc.YPlane(y1, surface_id=ids_surface[9])
        return (
            -planeN
            & -planeNE
            & -planeE
            & -planeSE
            & -planeS
            & -planeSW
            & -planeW
            & -planeNW
            & +yP0
            & -yP1
        )

    @staticmethod
    def ZOctagonExtruded(
        x0: float = 0.0,
        y0: float = 0.0,
        d1: float = 1.0,
        d2: float = 1.1,
        z0: float = -1.0,
        z1: float = 1.0,
        ids_surface=(
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            None,
        ),
    ) -> openmc.Region:
        """
        Create an extruded octagonal region aligned along the z-axis.

        Parameters
        ----------
        x0 : float, optional
            x-coordinate of the octagon centre (default ``0.0``).
        y0 : float, optional
            y-coordinate of the octagon centre (default ``0.0``).
        d1 : float, optional
            Distance from centre to the middle of the sides (default ``1.0``).
        d2 : float, optional
            Distance from centre to the corners (default ``1.1``).
        z0 : float, optional
            Starting z-coordinate for extrusion (default ``-1.0``).
        z1 : float, optional
            Ending z-coordinate for extrusion (default ``1.0``).
        ids_surface : tuple of ten int or None, optional
            Surface IDs for the eight octagon planes followed by the two extrusion planes
            ``(N, NE, E, SE, S, SW, W, NW, zP0, zP1)`` (default ``(None, ...)``).

        Returns
        -------
        openmc.Region
            The extruded octagonal region.

        Raises
        ------
        AssertionError
            If ``d1 <= 0``, ``d2 / sqrt(2)`` is not between ``0.5 * d1`` and ``d1``,
            or ``z0 >= z1``.
        """
        assert d1 > 0.0
        assert d2 / 2**0.5 > 0.5 * d1
        assert d2 / 2**0.5 < d1
        assert z0 < z1
        planeN = openmc.Plane(
            a=+0.0, b=+1.0, c=+0.0, d=+y0 + d1, surface_id=ids_surface[0]
        )
        planeNE = openmc.Plane(
            a=+1.0, b=+1.0, c=+0.0, d=+x0 + y0 + d2 * 2**0.5, surface_id=ids_surface[1]
        )
        planeE = openmc.Plane(
            a=+1.0, b=+0.0, c=+0.0, d=+x0 + d1, surface_id=ids_surface[2]
        )
        planeSE = openmc.Plane(
            a=+1.0, b=-1.0, c=+0.0, d=+x0 - y0 + d2 * 2**0.5, surface_id=ids_surface[3]
        )
        planeS = openmc.Plane(
            a=+0.0, b=-1.0, c=+0.0, d=-y0 + d1, surface_id=ids_surface[4]
        )
        planeSW = openmc.Plane(
            a=-1.0, b=-1.0, c=+0.0, d=-x0 - y0 + d2 * 2**0.5, surface_id=ids_surface[5]
        )
        planeW = openmc.Plane(
            a=-1.0, b=+0.0, c=+0.0, d=-x0 + d1, surface_id=ids_surface[6]
        )
        planeNW = openmc.Plane(
            a=-1.0, b=+1.0, c=+0.0, d=-x0 + y0 + d2 * 2**0.5, surface_id=ids_surface[7]
        )
        zP0 = openmc.ZPlane(z0, surface_id=ids_surface[8])
        zP1 = openmc.ZPlane(z1, surface_id=ids_surface[9])
        return (
            -planeN
            & -planeNE
            & -planeE
            & -planeSE
            & -planeS
            & -planeSW
            & -planeW
            & -planeNW
            & +zP0
            & -zP1
        )

    @staticmethod
    def ConvexHull(
        xCoordinates: list[float], yCoordinates: list[float], zCoordinates: list[float]
    ) -> openmc.Region:
        """
        Create a convex-hull region from a set of 3-D points.

        Parameters
        ----------
        xCoordinates : list of float
            x-coordinates of the points defining the hull.
        yCoordinates : list of float
            y-coordinates of the points defining the hull.
        zCoordinates : list of float
            z-coordinates of the points defining the hull.

        Returns
        -------
        openmc.Region
            The region representing the convex hull.

        Raises
        ------
        AssertionError
            If the three coordinate lists have mismatched lengths or contain fewer than four points.
        ValueError
            If a point is supplied more than once.
        """

        def _remove_redundant_points(points: list):
            newPoints = []
            for point in points:
                if point in newPoints:
                    raise ValueError(
                        f"Point: {point} has been provided twice to 'ConvexHull'."
                    )
                else:
                    newPoints.append(point)
            return newPoints

        def _is_coplanar(p1, p2, p3, planes: list[openmc.Plane]):
            x1, y1, z1 = p1
            x2, y2, z2 = p2
            x3, y3, z3 = p3
            for plane in planes:
                a, b, c, d = plane.a, plane.b, plane.c, plane.d
                eval1 = a * x1 + b * y1 + c * z1 - d
                eval2 = a * x2 + b * y2 + c * z2 - d
                eval3 = a * x3 + b * y3 + c * z3 - d
                p1OnPlane = np.isclose(eval1, 0.0, rtol=0.0, atol=1.0e-12)
                p2OnPlane = np.isclose(eval2, 0.0, rtol=0.0, atol=1.0e-12)
                p3OnPlane = np.isclose(eval3, 0.0, rtol=0.0, atol=1.0e-12)
                if p1OnPlane and p2OnPlane and p3OnPlane:
                    return True
            return False

        def _is_plane_right_side(plane: openmc.Plane, points):
            a, b, c, d = plane.a, plane.b, plane.c, plane.d
            isPlaneRight = True
            for point in points:
                x, y, z = point
                evaluation = a * x + b * y + c * z - d
                if (
                    not np.isclose(evaluation, 0.0, rtol=0.0, atol=1.0e-12)
                    and evaluation > 0.0
                ):
                    isPlaneRight = False
            return isPlaneRight

        def _from_point(p1, p2, p3):
            x1, y1, z1 = p1
            x2, y2, z2 = p2
            x3, y3, z3 = p3
            ux, uy, uz = x2 - x1, y2 - y1, z2 - z1
            vx, vy, vz = x3 - x1, y3 - y1, z3 - z1
            nx = uy * vz - vy * uz
            ny = uz * vx - vz * ux
            nz = ux * vy - vx * uy
            norm = nx**2 + ny**2 + nz**2
            a = nx / norm**0.5
            b = ny / norm**0.5
            c = nz / norm**0.5
            d = a * x1 + b * y1 + c * z1
            return openmc.Plane(a, b, c, d)

        assert len(xCoordinates) >= 4
        assert len(xCoordinates) == len(yCoordinates)
        assert len(xCoordinates) == len(zCoordinates)
        points = np.vstack((xCoordinates, yCoordinates, zCoordinates)).T
        points = _remove_redundant_points(points.tolist())
        hull = scipy.spatial.ConvexHull(points)
        planes = []
        region = None
        for simplice in hull.simplices:
            p1 = hull.points[simplice[0], :]
            p2 = hull.points[simplice[1], :]
            p3 = hull.points[simplice[2], :]
            if not _is_coplanar(p1, p2, p3, planes):
                plane = _from_point(
                    p1,
                    p2,
                    p3,
                )
                planes.append(plane)
                planeSide = _is_plane_right_side(plane, hull.points)
                if planeSide:
                    region = -plane if region is None else region & -plane
                else:
                    region = +plane if region is None else region & +plane
        return region