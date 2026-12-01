# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

from .eGeometry import EGeometry
import openmc


class GeometryManager:

    @staticmethod
    def from_universe_and_region(
        universe, boundary_region, merge_surfaces=True
    ) -> EGeometry:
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
        if universe is None:
            raise TypeError("universe should not be None")
        geometry = EGeometry(root=universe)
        geometry.merge_surfaces = merge_surfaces
        return geometry
