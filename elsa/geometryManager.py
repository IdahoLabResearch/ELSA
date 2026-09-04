# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

from .eGeometry import EGeometry
import openmc


class GeometryManager:
    """
    Static helper methods for constructing :class:`EGeometry` instances from
    an existing universe.
    """

    @staticmethod
    def from_universe_and_region(
        universe, boundary_region, merge_surfaces=True
    ) -> EGeometry:
        """
        Build an :class:`EGeometry` by wrapping a universe in a single root
        cell bounded by the given region.
 
        A root cell is created with ``fill=universe`` and ``region=boundary_region``,
        and used as the sole cell of the geometry's implicit root universe.
        Use this when ``universe`` does not already define its own outer
        boundary and needs to be enclosed within ``boundary_region``.
 
        Parameters
        ----------
        universe : openmc.UniverseBase
            The universe to place inside the root cell.
        boundary_region : openmc.Region
            The region defining the outer boundary of the geometry. Its
            surfaces should carry the desired ``boundary_type`` (e.g.
            ``'vacuum'``).
        merge_surfaces : bool, optional
            Whether to merge identical surfaces when the geometry is
            exported. Defaults to True.
 
        Returns
        -------
        EGeometry
 
        Raises
        ------
        TypeError
            If ``universe`` or ``boundary_region`` is None.
        """
        if universe is None:
            raise TypeError("universe should not be None")
        if boundary_region is None:
            raise TypeError("boundary_region should not be None")
        root = openmc.Cell(fill=universe, region=boundary_region)
        geometry = EGeometry(root=[root])
        geometry.merge_surfaces = merge_surfaces
        return geometry

    @staticmethod
    def universe_only(universe, merge_surfaces=True) -> EGeometry:
        """
        Build an :class:`EGeometry` using the given universe directly as the
        root universe.
 
        Use this when ``universe`` is already self-contained, i.e. it defines
        its own outer boundary cells/surfaces. For a universe that needs to
        be enclosed within an additional bounding region, use
        :meth:`from_universe_and_region` instead.
 
        Parameters
        ----------
        universe : openmc.UniverseBase
            The universe to use as the geometry's root universe.
        merge_surfaces : bool, optional
            Whether to merge identical surfaces when the geometry is
            exported. Defaults to True.
 
        Returns
        -------
        EGeometry
 
        Raises
        ------
        TypeError
            If ``universe`` is None.
        """
        if universe is None:
            raise TypeError("universe should not be None")
        geometry = EGeometry(root=universe)
        geometry.merge_surfaces = merge_surfaces
        return geometry
