# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utilities for generating collections of OpenMC list of regions.
"""

import openmc
from .regionGenerator import RegionGenerator
from .multiCallWrapper import MultiCallWrapper


class MultiRegionGenerator:
    """
    Utilities for generating collections of OpenMC list of regions.

    Each method creates one or more OpenMC :class:`~openmc.Surface` objects and
    combines them into :class:`~openmc.Region` objects using Boolean
    operations. The returned value is always a list of regions, allowing the
    caller to index or iterate over the generated geometry components.
    """

    @staticmethod
    def XSlices(xs: list[float], ids_surface=[]) -> list[openmc.Region]:
        """
        Generate a series of regions delimited by X-planes.

        Parameters
        ----------
        xs : list[float]
            Sorted X-coordinates at which to place the separating planes.
        ids_surface : list[int] or list[None], optional
            Optional list of surface identifiers matching ``xs``.  If supplied,
            each X-plane will be created with the corresponding ``surface_id``.
            The length must be equal to ``len(xs)``; an empty list disables
            explicit surface IDs.

        Returns
        -------
        list[openmc.Region]
            ``len(xs) + 1`` regions.  The first region lies to the left of the
            first plane, the last region lies to the right of the last plane,
            and intermediate regions are bounded by two consecutive planes.

        Raises
        ------
        AssertionError
            If ``ids_surface`` is non-empty and its length does not match
            ``len(xs)``.
        """
        nRegion = len(xs) + 1
        assert len(xs) == ids_surface or len(ids_surface) == 0
        xPlanes = []
        for i in range(0, len(xs)):
            surface_id = None if len(ids_surface) == 0 else ids_surface[i]
            xPlanes.append(openmc.XPlane(x0=xs[i], surface_id=surface_id))
        regions = []
        for i in range(0, nRegion):
            if i == 0:
                regions.append(-xPlanes[0])
            elif i == len(xs):
                regions.append(+xPlanes[-1])
            else:
                regions.append(-xPlanes[i] & +xPlanes[i - 1])
        return regions

    @staticmethod
    def YSlices(ys: list[float], ids_surface=[]) -> list[openmc.Region]:
        """
        Generate a series of regions delimited by Y-planes.

        Parameters
        ----------
        ys : list[float]
            Sorted Y-coordinates at which to place the separating planes.
        ids_surface : list[int] or list[None], optional
            Optional surface IDs matching ``ys``.  Empty list disables explicit
            IDs.  Length must equal ``len(ys)`` when supplied.

        Returns
        -------
        list[openmc.Region]
            ``len(ys) + 1`` regions bounded by the Y-planes.

        Raises
        ------
        AssertionError
            If ``ids_surface`` is non-empty and its length does not match
            ``len(ys)``.
        """
        nRegion = len(ys) + 1
        assert len(ys) == ids_surface or len(ids_surface) == 0
        yPlanes = []
        for i in range(0, len(ys)):
            surface_id = None if len(ids_surface) == 0 else ids_surface[i]
            yPlanes.append(openmc.YPlane(y0=ys[i], surface_id=surface_id))
        regions = []
        for i in range(0, nRegion):
            if i == 0:
                regions.append(-yPlanes[0])
            elif i == len(ys):
                regions.append(+yPlanes[-1])
            else:
                regions.append(-yPlanes[i] & +yPlanes[i - 1])
        return regions

    @staticmethod
    def ZSlices(zs: list[float], ids_surface=[]) -> list[openmc.Region]:
        """
        Generate a series of regions delimited by Z-planes.

        Parameters
        ----------
        zs : list[float]
            Sorted Z-coordinates at which to place the separating planes.
        ids_surface : list[int] or list[None], optional
            Optional surface IDs for each plane.  Empty list disables explicit
            IDs.  Length must equal ``len(zs)`` when supplied.

        Returns
        -------
        list[openmc.Region]
            ``len(zs) + 1`` regions bounded by the Z-planes.

        Raises
        ------
        AssertionError
            * If ``ids_surface`` length does not match ``len(zs)`` when non-empty.
            * If the values in ``zs`` are not strictly increasing.
        """
        nRegion = len(zs) + 1
        assert len(zs) == ids_surface or len(ids_surface) == 0
        zPlanes = []
        for i in range(0, len(zs)):
            if i > 0:
                assert (
                    zs[i] > zs[i - 1]
                ), f"{zs[i]} is smaller than {zs[i-1]}, but is placed before in the list."
            surface_id = None if len(ids_surface) == 0 else ids_surface[i]
            zPlanes.append(openmc.ZPlane(z0=zs[i], surface_id=surface_id))
        regions = []
        for i in range(0, nRegion):
            if i == 0:
                regions.append(-zPlanes[0])
            elif i == len(zs):
                regions.append(+zPlanes[-1])
            else:
                regions.append(-zPlanes[i] & +zPlanes[i - 1])
        return regions

    @staticmethod
    def XRectangles(
        y0: float | list,
        y1: float | list,
        z0: float | list,
        z1: float | list,
        ids_surface=(None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate rectangular regions orthogonal to the X-axis.

        Parameters
        ----------
        y0, y1 : float or list of float
            Lower and upper Y-bounds of each rectangle.
        z0, z1 : float or list of float
            Lower and upper Z-bounds of each rectangle.
        ids_surface : tuple of four elements, optional
            Surface IDs for the four bounding planes in the order
            (y-low, y-high, z-low, z-high).  ``None`` indicates that the surface
            will be created without an explicit identifier.

        Returns
        -------
        list[openmc.Region]
            One region per rectangle defined by the supplied bounds.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.XRectangle,
            y0=y0,
            y1=y1,
            z0=z0,
            z1=z1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def YRectangles(
        x0: float | list,
        x1: float | list,
        z0: float | list,
        z1: float | list,
        ids_surface=(None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate rectangular regions orthogonal to the Y-axis.

        Parameters
        ----------
        x0, x1 : float or list of float
            Lower and upper X-bounds of each rectangle.
        z0, z1 : float or list of float
            Lower and upper Z-bounds of each rectangle.
        ids_surface : tuple of four elements, optional
            Surface IDs for (x-low, x-high, z-low, z-high).  ``None`` leaves the
            surface identifier unspecified.

        Returns
        -------
        list[openmc.Region]
            One region per rectangle defined by the supplied bounds.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.YRectangle,
            x0=x0,
            x1=x1,
            z0=z0,
            z1=z1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def ZRectangles(
        x0: float | list,
        x1: float | list,
        y0: float | list,
        y1: float | list,
        ids_surface=(None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate rectangular regions orthogonal to the Z-axis.

        Parameters
        ----------
        x0, x1 : float or list of float
            Lower and upper X-bounds of each rectangle.
        y0, y1 : float or list of float
            Lower and upper Y-bounds of each rectangle.
        ids_surface : tuple of four elements, optional
            Surface IDs for (x-low, x-high, y-low, y-high).  ``None`` means no
            explicit identifier.

        Returns
        -------
        list[openmc.Region]
            One region per rectangle defined by the supplied bounds.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.ZRectangle,
            x0=x0,
            x1=x1,
            y0=y0,
            y1=y1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def Boxes(
        x0: float | list,
        x1: float | list,
        y0: float | list,
        y1: float | list,
        z0: float | list,
        z1: float | list,
        ids_surface=(None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate rectangular prisms (boxes).

        Parameters
        ----------
        x0, x1 : float or list of float
            Lower and upper X-bounds.
        y0, y1 : float or list of float
            Lower and upper Y-bounds.
        z0, z1 : float or list of float
            Lower and upper Z-bounds.
        ids_surface : tuple of six elements, optional
            Surface IDs for the six bounding planes in the order
            (x-low, x-high, y-low, y-high, z-low, z-high).  ``None`` leaves the
            identifier unspecified.

        Returns
        -------
        list[openmc.Region]
            One region per box defined by the supplied bounds.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.Box,
            x0=x0,
            x1=x1,
            y0=y0,
            y1=y1,
            z0=z0,
            z1=z1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def OptionalBoxes(
        x0: float | list | None = None,
        x1: float | list | None = None,
        y0: float | list | None = None,
        y1: float | list | None = None,
        z0: float | list | None = None,
        z1: float | list | None = None,
        ids_surface=(None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate rectangular prisms (boxes) but the bounds are optional. In case a bound is not provided, the boxes extend to infinity in that direction.

        Parameters
        ----------
        x0, x1 : float or list of float or None
            Lower and upper X-bounds.
        y0, y1 : float or list of float or None
            Lower and upper Y-bounds.
        z0, z1 : float or list of float or None
            Lower and upper Z-bounds.
        ids_surface : tuple of six elements, optional
            Surface IDs for the six bounding planes in the order
            (x-low, x-high, y-low, y-high, z-low, z-high).  ``None`` leaves the
            identifier unspecified.

        Returns
        -------
        list[openmc.Region]
            One region per box defined by the supplied optional bounds.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.OptionalBox,
            x0=x0,
            x1=x1,
            y0=y0,
            y1=y1,
            z0=z0,
            z1=z1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def Spheres(
        x0: float | list = 0.0,
        y0: float | list = 0.0,
        z0: float | list = 0.0,
        r: float | list = 1.0,
        surface_id=None,
    ) -> list[openmc.Region]:
        """
        Generate spherical regions.

        Parameters
        ----------
        x0, y0, z0 : float or list of float, optional
            Coordinates of the sphere centre(s).  Default is the origin.
        r : float or list of float, optional
            Radii of the spheres.  Default is ``1.0``.
        surface_id : int or None, optional
            Optional identifier for the underlying ``openmc.Sphere`` surface.

        Returns
        -------
        list[openmc.Region]
            One region per sphere; each region corresponds to the interior of the
            sphere (i.e., ``-sphere``).
        """
        return MultiCallWrapper.CallSurfaceMinus(
            openmc.Sphere, x0=x0, y0=y0, z0=z0, r=r, surface_id=surface_id
        )

    @staticmethod
    def XLayers(
        x0: float | list = 0.0, x1: float | list = 1.0, ids_surface=(None, None)
    ) -> list[openmc.Region]:
        """
        Generate slab-like regions bounded by two X-planes.

        Parameters
        ----------
        x0, x1 : float or list of float, optional
            Lower and upper X-coordinates of each slab.  Defaults create a slab
            from ``0.0`` to ``1.0``.
        ids_surface : tuple of two elements, optional
            Surface IDs for the lower and upper X-planes.  ``None`` disables an
            explicit identifier.

        Returns
        -------
        list[openmc.Region]
            One region per slab.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.XLayer, x0=x0, x1=x1, ids_surface=ids_surface
        )

    @staticmethod
    def YLayers(
        y0: float | list = 0.0, y1: float | list = 1.0, ids_surface=(None, None)
    ) -> list[openmc.Region]:
        """
        Generate slab-like regions bounded by two Y-planes.

        Parameters
        ----------
        y0, y1 : float or list of float, optional
            Lower and upper Y-coordinates of each slab.
        ids_surface : tuple of two elements, optional
            Surface IDs for the lower and upper Y-planes.

        Returns
        -------
        list[openmc.Region]
            One region per slab.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.YLayer, y0=y0, y1=y1, ids_surface=ids_surface
        )

    @staticmethod
    def ZLayers(
        z0: float | list = 0.0, z1: float | list = 1.0, ids_surface=(None, None)
    ) -> list[openmc.Region]:
        """
        Generate slab-like regions bounded by two Z-planes.

        Parameters
        ----------
        z0, z1 : float or list of float, optional
            Lower and upper Z-coordinates of each slab.
        ids_surface : tuple of two elements, optional
            Surface IDs for the lower and upper Z-planes.

        Returns
        -------
        list[openmc.Region]
            One region per slab.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.ZLayer, z0=z0, z1=z1, ids_surface=ids_surface
        )

    @staticmethod
    def XCylinders(
        y0: float | list = 0.0,
        z0: float | list = 0.0,
        r: float | list = 1.0,
        surface_id=None,
    ) -> list[openmc.Region]:
        """
        Generate cylindrical regions whose axes are parallel to the X-axis.

        Parameters
        ----------
        y0, z0 : float or list of float, optional
            Y and Z coordinates of the cylinder centre(s).  Defaults to the
            origin.
        r : float or list of float, optional
            Radii of the cylinders.  Default is ``1.0``.
        surface_id : int or None, optional
            Optional surface identifier for each ``openmc.XCylinder``.

        Returns
        -------
        list[openmc.Region]
            One region per cylinder (the interior of the cylinder).
        """
        return MultiCallWrapper.CallSurfaceMinus(
            openmc.XCylinder, y0=y0, z0=z0, r=r, surface_id=surface_id
        )

    @staticmethod
    def YCylinders(
        x0: float | list = 0.0,
        z0: float | list = 0.0,
        r: float | list = 1.0,
        surface_id=None,
    ) -> list[openmc.Region]:
        """
        Generate cylindrical regions whose axes are parallel to the Y-axis.

        Parameters
        ----------
        x0, z0 : float or list of float, optional
            X and Z coordinates of the cylinder centre(s).
        r : float or list of float, optional
            Radii of the cylinders.
        surface_id : int or None, optional
            Optional surface identifier for each ``openmc.YCylinder``.

        Returns
        -------
        list[openmc.Region]
            One region per cylinder (the interior of the cylinder).
        """
        return MultiCallWrapper.CallSurfaceMinus(
            openmc.YCylinder, x0=x0, z0=z0, r=r, surface_id=surface_id
        )

    @staticmethod
    def ZCylinders(
        x0: float | list = 0.0,
        y0: float | list = 0.0,
        r: float | list = 1.0,
        surface_id=None,
    ) -> list[openmc.Region]:
        """
        Generate cylindrical regions whose axes are parallel to the Z-axis.

        Parameters
        ----------
        x0, y0 : float or list of float, optional
            X and Y coordinates of the cylinder centre(s).
        r : float or list of float, optional
            Radii of the cylinders.
        surface_id : int or None, optional
            Optional surface identifier for each ``openmc.ZCylinder``.

        Returns
        -------
        list[openmc.Region]
            One region per cylinder (the interior of the cylinder).
        """
        return MultiCallWrapper.CallSurfaceMinus(
            openmc.ZCylinder, x0=x0, y0=y0, r=r, surface_id=surface_id
        )

    @staticmethod
    def XRods(
        y0: float | list = 0.0,
        z0: float | list = 0.0,
        r: float | list = 1.0,
        x0: float | list = -1.0,
        x1: float | list = +1.0,
        ids_surface=(None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate cylindrical rods extending in the X direction.

        Parameters
        ----------
        y0, z0 : float or list of float, optional
            Centre coordinates of the rod in the Y-Z plane.
        r : float or list of float, optional
            Radii of the rods.
        x0, x1 : float or list of float, optional
            Lower and upper X-bounds (length) of each rod.
        ids_surface : tuple of three elements, optional
            Surface IDs for the cylinder, the lower X-plane, and the upper X-plane.
            ``None`` indicates no explicit identifier.

        Returns
        -------
        list[openmc.Region]
            One region per rod, representing the solid volume of the rod.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.XRod,
            y0=y0,
            z0=z0,
            r=r,
            x0=x0,
            x1=x1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def YRods(
        x0: float | list = 0.0,
        z0: float | list = 0.0,
        r: float | list = 1.0,
        y0: float | list = -1.0,
        y1: float | list = +1.0,
        ids_surface=(None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate cylindrical rods extending in the Y direction.

        Parameters
        ----------
        x0, z0 : float or list of float, optional
            Centre coordinates of the rod in the X-Z plane.
        r : float or list of float, optional
            Radii of the rods.
        y0, y1 : float or list of float, optional
            Lower and upper Y-bounds of each rod.
        ids_surface : tuple of three elements, optional
            Surface IDs for the cylinder, the lower Y-plane, and the upper Y-plane.

        Returns
        -------
        list[openmc.Region]
            One region per rod.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.YRod,
            x0=x0,
            z0=z0,
            r=r,
            y0=y0,
            y1=y1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def ZRods(
        x0: float | list = 0.0,
        y0: float | list = 0.0,
        r: float | list = 1.0,
        z0: float | list = -1.0,
        z1: float | list = +1.0,
        ids_surface=(None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate cylindrical rods extending in the Z direction.

        Parameters
        ----------
        x0, y0 : float or list of float, optional
            Centre coordinates of the rod in the X-Y plane.
        r : float or list of float, optional
            Radii of the rods.
        z0, z1 : float or list of float, optional
            Lower and upper Z-bounds of each rod.
        ids_surface : tuple of three elements, optional
            Surface IDs for the cylinder, the lower Z-plane, and the upper Z-plane.

        Returns
        -------
        list[openmc.Region]
            One region per rod.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.ZRod,
            x0=x0,
            y0=y0,
            r=r,
            z0=z0,
            z1=z1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def Rods(x0, y0, z0, vx, vy, vz, r, ids_surface=(None, None, None)):
        """
        Generate arbitrarily oriented cylindrical rods.

        Parameters
        ----------
        x0, y0, z0 : float or list of float
            Coordinates of the rod centre.
        vx, vy, vz : float or list of float
            Direction cosines defining the rod axis.
        r : float or list of float
            Radius of each rod.
        ids_surface : tuple of three elements, optional
            Surface IDs for the cylinder surface and the two planar caps that
            truncate the rod.  ``None`` disables explicit identifiers.

        Returns
        -------
        list[openmc.Region]
            One region per rod, representing the solid volume.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.Rod,
            x0=x0,
            y0=y0,
            z0=z0,
            vx=vx,
            vy=vy,
            vz=vz,
            r=r,
            ids_surface=ids_surface,
        )

    @staticmethod
    def XRodsHollow(
        y0: float | list = 0.0,
        z0: float | list = 0.0,
        r0: float | list = 0.5,
        r1: float | list = 1.0,
        x0: float | list = -1.0,
        x1: float | list = 1.0,
        ids_surface=(None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate hollow cylindrical rods extending in the X direction.

        Parameters
        ----------
        y0, z0 : float or list of float, optional
            Centre coordinates of the rod in the Y-Z plane.
        r0 : float or list of float, optional
            Inner radius (void).
        r1 : float or list of float, optional
            Outer radius (material).
        x0, x1 : float or list of float, optional
            Lower and upper X-bounds of each rod.
        ids_surface : tuple of four elements, optional
            Surface IDs for the inner cylinder, outer cylinder, lower X-plane,
            and upper X-plane.

        Returns
        -------
        list[openmc.Region]
            One region per hollow rod (the material region between the two
            cylinders, bounded by the X-caps).
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.XRodHollow,
            y0=y0,
            z0=z0,
            r0=r0,
            r1=r1,
            x0=x0,
            x1=x1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def YRodsHollow(
        x0: float | list = 0.0,
        z0: float | list = 0.0,
        r0: float | list = 0.5,
        r1: float | list = 1.0,
        y0: float | list = -1.0,
        y1: float | list = 1.0,
        ids_surface=(None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate hollow cylindrical rods extending in the Y direction.

        Parameters
        ----------
        x0, z0 : float or list of float, optional
            Centre coordinates of the rod in the X-Z plane.
        r0 : float or list of float, optional
            Inner radius.
        r1 : float or list of float, optional
            Outer radius.
        y0, y1 : float or list of float, optional
            Lower and upper Y-bounds.
        ids_surface : tuple of four elements, optional
            Surface IDs for the inner cylinder, outer cylinder, lower Y-plane,
            and upper Y-plane.

        Returns
        -------
        list[openmc.Region]
            One region per hollow rod.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.YRodHollow,
            x0=x0,
            z0=z0,
            r0=r0,
            r1=r1,
            y0=y0,
            y1=y1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def ZRodsHollow(
        x0: float | list = 0.0,
        y0: float | list = 0.0,
        r0: float | list = 0.5,
        r1: float | list = 1.0,
        z0: float | list = -1.0,
        z1: float | list = +1.0,
        ids_surface=(None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate hollow cylindrical rods extending in the Z direction.

        Parameters
        ----------
        x0, y0 : float or list of float, optional
            Centre coordinates of the rod in the X-Y plane.
        r0 : float or list of float, optional
            Inner radius.
        r1 : float or list of float, optional
            Outer radius.
        z0, z1 : float or list of float, optional
            Lower and upper Z-bounds.
        ids_surface : tuple of four elements, optional
            Surface IDs for the inner cylinder, outer cylinder, lower Z-plane,
            and upper Z-plane.

        Returns
        -------
        list[openmc.Region]
            One region per hollow rod.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.ZRodHollow,
            x0=x0,
            y0=y0,
            r0=r0,
            r1=r1,
            z0=z0,
            z1=z1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def XCones(
        x0: float | list = 0.0,
        y0: float | list = 0.0,
        z0: float | list = 0.0,
        r2: float | list = 1.0,
        surface_id=None,
    ) -> list[openmc.Region]:
        """
        Generate conical regions whose axes are parallel to the X-axis.

        Parameters
        ----------
        x0, y0, z0 : float or list of float, optional
            Vertex of the cone.
        r2 : float or list of float, optional
            Square of the cone radius at a unit distance from the vertex (as used by
            OpenMC).  Default is ``1.0``.
        surface_id : int or None, optional
            Optional identifier for the cone surface.

        Returns
        -------
        list[openmc.Region]
            One region per cone (the interior of the cone).
        """
        return MultiCallWrapper.CallSurfaceMinus(
            openmc.XCone, x0=x0, y0=y0, z0=z0, r2=r2, surface_id=surface_id
        )

    @staticmethod
    def YCones(
        x0: float | list = 0.0,
        y0: float | list = 0.0,
        z0: float | list = 0.0,
        r2: float | list = 1.0,
        surface_id=None,
    ) -> list[openmc.Region]:
        """
        Generate conical regions whose axes are parallel to the Y-axis.

        Parameters
        ----------
        x0, y0, z0 : float or list of float, optional
            Vertex of the cone.
        r2 : float or list of float, optional
            Square of the cone radius at a unit distance from the vertex.
        surface_id : int or None, optional
            Optional identifier for the cone surface.

        Returns
        -------
        list[openmc.Region]
            One region per cone (the interior of the cone).
        """
        return MultiCallWrapper.CallSurfaceMinus(
            openmc.YCone, x0=x0, y0=y0, z0=z0, r2=r2, surface_id=surface_id
        )

    @staticmethod
    def ZCones(
        x0: float | list = 0.0,
        y0: float | list = 0.0,
        z0: float | list = 0.0,
        r2: float | list = 1.0,
        surface_id=None,
    ) -> list[openmc.Region]:
        """
        Generate conical regions whose axes are parallel to the Z-axis.

        Parameters
        ----------
        x0, y0, z0 : float or list of float, optional
            Vertex of the cone.
        r2 : float or list of float, optional
            Square of the cone radius at a unit distance from the vertex.
        surface_id : int or None, optional
            Optional identifier for the cone surface.

        Returns
        -------
        list[openmc.Region]
            One region per cone (the interior of the cone).
        """
        return MultiCallWrapper.CallSurfaceMinus(
            openmc.ZCone, x0=x0, y0=y0, z0=z0, r2=r2, surface_id=surface_id
        )

    @staticmethod
    def XTruncatedCones(
        y0: float = 0.0,
        z0: float = 0.0,
        r0: float = 1.0,
        r1: float = 1.1,
        x0: float = -1.0,
        x1: float = 1.0,
        ids_surface=(None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate cones truncated by two X-planes.

        Parameters
        ----------
        y0, z0 : float, optional
            Vertex location in the Y-Z plane.
        r0, r1 : float, optional
            Radii of the cone at the lower and upper X-planes.
        x0, x1 : float, optional
            X-coordinates of the truncating planes (lower and upper bounds).
        ids_surface : tuple of three elements, optional
            Surface IDs for the lower X-plane, upper X-plane, and the conical
            surface itself.

        Returns
        -------
        list[openmc.Region]
            One region per truncated cone.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.XTruncatedCone,
            y0=y0,
            z0=z0,
            r0=r0,
            r1=r1,
            x0=x0,
            x1=x1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def YTruncatedCones(
        x0: float = 0.0,
        z0: float = 0.0,
        r0: float = 1.0,
        r1: float = 1.1,
        y0: float = -1.0,
        y1: float = 1.0,
        ids_surface=(None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate cones truncated by two Y-planes.

        Parameters
        ----------
        x0, z0 : float, optional
            Vertex location in the X-Z plane.
        r0, r1 : float, optional
            Radii at the lower and upper Y-planes.
        y0, y1 : float, optional
            Y-coordinates of the truncating planes.
        ids_surface : tuple of three elements, optional
            Surface IDs for the lower Y-plane, upper Y-plane, and the conical
            surface.

        Returns
        -------
        list[openmc.Region]
            One region per truncated cone.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.YTruncatedCone,
            x0=x0,
            z0=z0,
            r0=r0,
            r1=r1,
            y0=y0,
            y1=y1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def ZTruncatedCones(
        x0: float = 0.0,
        y0: float = 0.0,
        r0: float = 1.0,
        r1: float = 1.1,
        z0: float = -1.0,
        z1: float = 1.0,
        ids_surface=(None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate cones truncated by two Z-planes.

        Parameters
        ----------
        x0, y0 : float, optional
            Vertex location in the X-Y plane.
        r0, r1 : float, optional
            Radii at the lower and upper Z-planes.
        z0, z1 : float, optional
            Z-coordinates of the truncating planes.
        ids_surface : tuple of three elements, optional
            Surface IDs for the lower Z-plane, upper Z-plane, and the conical
            surface.

        Returns
        -------
        list[openmc.Region]
            One region per truncated cone.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.ZTruncatedCone,
            x0=x0,
            y0=y0,
            r0=r0,
            r1=r1,
            z0=z0,
            z1=z1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def XHexagons(
        y0: float | list = 0.0,
        z0: float | list = 0.0,
        d: float | list = 1.0,
        ids_surface=(None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate regular hexagonal prisms whose axes are parallel to the X-axis.

        Parameters
        ----------
        y0, z0 : float or list of float, optional
            Centre coordinates of the hexagon in the Y-Z plane.
        d : float or list of float, optional
            Distance between opposite sides (the "flat-to-flat" width).
        ids_surface : tuple of six elements, optional
            Surface IDs for the six planar faces of the hexagon.

        Returns
        -------
        list[openmc.Region]
            One region per hexagon.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.XHexagon,
            y0=y0,
            z0=z0,
            d=d,
            ids_surface=ids_surface,
        )

    @staticmethod
    def YHexagons(
        x0: float | list = 0.0,
        z0: float | list = 0.0,
        d: float | list = 1.0,
        ids_surface=(None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate regular hexagonal prisms whose axes are parallel to the Y-axis.

        Parameters
        ----------
        x0, z0 : float or list of float, optional
            Centre coordinates in the X-Z plane.
        d : float or list of float, optional
            Flat-to-flat width of the hexagon.
        ids_surface : tuple of six elements, optional
            Surface IDs for the six faces.

        Returns
        -------
        list[openmc.Region]
            One region per hexagon.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.YHexagon,
            x0=x0,
            z0=z0,
            d=d,
            ids_surface=ids_surface,
        )

    @staticmethod
    def ZHexagons(
        x0: float | list = 0.0,
        y0: float | list = 0.0,
        d: float | list = 1.0,
        ids_surface=(None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate regular hexagonal prisms whose axes are parallel to the Z-axis.

        Parameters
        ----------
        x0, y0 : float or list of float, optional
            Centre coordinates in the X-Y plane.
        d : float or list of float, optional
            Flat-to-flat width.
        ids_surface : tuple of six elements, optional
            Surface IDs for the six planar faces.

        Returns
        -------
        list[openmc.Region]
            One region per hexagon.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.ZHexagon,
            x0=x0,
            y0=y0,
            d=d,
            ids_surface=ids_surface,
        )

    @staticmethod
    def XHexagonsExtruded(
        y0: float | list = 0.0,
        z0: float | list = 0.0,
        d: float | list = 1.0,
        x0: float | list = -1.0,
        x1: float | list = +1.0,
        ids_surface=(None, None, None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate extruded hexagonal prisms extending between two X-planes.

        Parameters
        ----------
        y0, z0 : float or list of float, optional
            Centre coordinates of the hexagonal cross-section.
        d : float or list of float, optional
            Flat-to-flat width of the hexagon.
        x0, x1 : float or list of float, optional
            Lower and upper X-bounds of the extrusion.
        ids_surface : tuple of eight elements, optional
            Surface IDs for the six side planes and the two X-caps.

        Returns
        -------
        list[openmc.Region]
            One region per extruded hexagon.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.XHexagonExtruded,
            y0=y0,
            z0=z0,
            d=d,
            x0=x0,
            x1=x1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def YHexagonsExtruded(
        x0: float | list = 0.0,
        z0: float | list = 0.0,
        d: float | list = 1.0,
        y0: float | list = -1.0,
        y1: float | list = +1.0,
        ids_surface=(None, None, None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate extruded hexagonal prisms extending between two Y-planes.

        Parameters
        ----------
        x0, z0 : float or list of float, optional
            Centre coordinates of the hexagonal cross-section.
        d : float or list of float, optional
            Flat-to-flat width.
        y0, y1 : float or list of float, optional
            Lower and upper Y-bounds of the extrusion.
        ids_surface : tuple of eight elements, optional
            Surface IDs for the six side planes and the two Y-caps.

        Returns
        -------
        list[openmc.Region]
            One region per extruded hexagon.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.YHexagonExtruded,
            x0=x0,
            z0=z0,
            d=d,
            y0=y0,
            y1=y1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def ZHexagonsExtruded(
        x0: float | list = 0.0,
        y0: float | list = 0.0,
        d: float | list = 1.0,
        z0: float | list = -1.0,
        z1: float | list = +1.0,
        ids_surface=(None, None, None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate extruded hexagonal prisms extending between two Z-planes.

        Parameters
        ----------
        x0, y0 : float or list of float, optional
            Centre coordinates of the hexagonal cross-section.
        d : float or list of float, optional
            Flat-to-flat width.
        z0, z1 : float or list of float, optional
            Lower and upper Z-bounds of the extrusion.
        ids_surface : tuple of eight elements, optional
            Surface IDs for the six side planes and the two Z-caps.

        Returns
        -------
        list[openmc.Region]
            One region per extruded hexagon.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.ZHexagonExtruded,
            x0=x0,
            y0=y0,
            d=d,
            z0=z0,
            z1=z1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def XOctagons(
        y0: float | list = 0.0,
        z0: float | list = 0.0,
        d1: float | list = 1.0,
        d2: float | list = 1.1,
        ids_surface=(None, None, None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate regular octagonal prisms whose axes are parallel to the X-axis.

        Parameters
        ----------
        y0, z0 : float or list of float, optional
            Centre coordinates of the octagon in the Y-Z plane.
        d1, d2 : float or list of float, optional
            Distances defining the octagon shape (see :class:`RegionGenerator.XOctagon`).
        ids_surface : tuple of eight elements, optional
            Surface IDs for the eight planar faces.

        Returns
        -------
        list[openmc.Region]
            One region per octagon.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.XOctagon,
            y0=y0,
            z0=z0,
            d1=d1,
            d2=d2,
            ids_surface=ids_surface,
        )

    @staticmethod
    def YOctagons(
        x0: float | list = 0.0,
        z0: float | list = 0.0,
        d1: float | list = 1.0,
        d2: float | list = 1.1,
        ids_surface=(None, None, None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate regular octagonal prisms whose axes are parallel to the Y-axis.

        Parameters
        ----------
        x0, z0 : float or list of float, optional
            Centre coordinates of the octagon in the X-Z plane.
        d1, d2 : float or list of float, optional
            Distances defining the octagon shape.
        ids_surface : tuple of eight elements, optional
            Surface IDs for the eight planar faces.

        Returns
        -------
        list[openmc.Region]
            One region per octagon.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.YOctagon,
            x0=x0,
            z0=z0,
            d1=d1,
            d2=d2,
            ids_surface=ids_surface,
        )

    @staticmethod
    def ZOctagons(
        x0: float | list = 0.0,
        y0: float | list = 0.0,
        d1: float | list = 1.0,
        d2: float | list = 1.1,
        ids_surface=(None, None, None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate regular octagonal prisms whose axes are parallel to the Z-axis.

        Parameters
        ----------
        x0, y0 : float or list of float, optional
            Centre coordinates of the octagon in the X-Y plane.
        d1, d2 : float or list of float, optional
            Distances defining the octagon shape.
        ids_surface : tuple of eight elements, optional
            Surface IDs for the eight planar faces.

        Returns
        -------
        list[openmc.Region]
            One region per octagon.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.ZOctagon,
            x0=x0,
            y0=y0,
            d1=d1,
            d2=d2,
            ids_surface=ids_surface,
        )

    @staticmethod
    def XOctagonsExtruded(
        y0: float | list = 0.0,
        z0: float | list = 0.0,
        d1: float | list = 1.0,
        d2: float | list = 1.1,
        x0: float | list = -1.0,
        x1: float | list = +1.0,
        ids_surface=(None, None, None, None, None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate extruded octagonal prisms extending between two X-planes.

        Parameters
        ----------
        y0, z0 : float or list of float, optional
            Centre coordinates of the octagonal cross-section.
        d1, d2 : float or list of float, optional
            Distances defining the octagon shape.
        x0, x1 : float or list of float, optional
            Lower and upper X-bounds of the extrusion.
        ids_surface : tuple of ten elements, optional
            Surface IDs for the eight side planes and the two X-caps.

        Returns
        -------
        list[openmc.Region]
            One region per extruded octagon.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.XOctagonExtruded,
            y0=y0,
            z0=z0,
            d1=d1,
            d2=d2,
            x0=x0,
            x1=x1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def YOctagonsExtruded(
        x0: float | list = 0.0,
        z0: float | list = 0.0,
        d1: float | list = 1.0,
        d2: float | list = 1.1,
        y0: float | list = -1.0,
        y1: float | list = +1.0,
        ids_surface=(None, None, None, None, None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate extruded octagonal prisms extending between two Y-planes.

        Parameters
        ----------
        x0, z0 : float or list of float, optional
            Centre coordinates of the octagonal cross-section.
        d1, d2 : float or list of float, optional
            Distances defining the octagon shape.
        y0, y1 : float or list of float, optional
            Lower and upper Y-bounds of the extrusion.
        ids_surface : tuple of ten elements, optional
            Surface IDs for the eight side planes and the two Y-caps.

        Returns
        -------
        list[openmc.Region]
            One region per extruded octagon.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.YOctagonExtruded,
            x0=x0,
            z0=z0,
            d1=d1,
            d2=d2,
            y0=y0,
            y1=y1,
            ids_surface=ids_surface,
        )

    @staticmethod
    def ZOctagonsExtruded(
        x0: float | list = 0.0,
        y0: float | list = 0.0,
        d1: float | list = 1.0,
        d2: float | list = 1.1,
        z0: float | list = -1.0,
        z1: float | list = +1.0,
        ids_surface=(None, None, None, None, None, None, None, None, None, None),
    ) -> list[openmc.Region]:
        """
        Generate extruded octagonal prisms extending between two Z-planes.

        Parameters
        ----------
        x0, y0 : float or list of float, optional
            Centre coordinates of the octagonal cross-section.
        d1, d2 : float or list of float, optional
            Distances defining the octagon shape.
        z0, z1 : float or list of float, optional
            Lower and upper Z-bounds of the extrusion.
        ids_surface : tuple of ten elements, optional
            Surface IDs for the eight side planes and the two Z-caps.

        Returns
        -------
        list[openmc.Region]
            One region per extruded octagon.
        """
        return MultiCallWrapper.CallGenerator(
            RegionGenerator.ZOctagonExtruded,
            x0=x0,
            y0=y0,
            d1=d1,
            d2=d2,
            z0=z0,
            z1=z1,
            ids_surface=ids_surface,
        )
