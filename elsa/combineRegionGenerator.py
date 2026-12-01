# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utilities for manipulating and combine OpenMC regions to generate region.
"""

import openmc


class CombineRegionGenerator:
    """
    Utilities for manipulating and combine OpenMC regions to generate region.
    """

    @staticmethod
    def Add(
        base: openmc.Region = None, part_to_add: openmc.Halfspace = None
    ) -> openmc.Halfspace:
        """
        Add a region or halfspace to a base region.

        Parameters
        ----------
        base : openmc.Region, optional
            The base region to which a halfspace will be added. If not provided, the part_to_add will be returned.
        part_to_add : openmc.Halfspace, optional
            The halfspace to add to the base region. If not provided, the base region will be returned.

        Returns
        -------
        openmc.Halfspace
            The resulting region after adding the part_to_add to the base region. If both base and part_to_add are provided, the union of both will be returned.
        """
        newRegion = None
        if base is None:
            newRegion = part_to_add
        elif part_to_add is None:
            newRegion = base
        else:
            newRegion = base | part_to_add
        return newRegion

    @staticmethod
    def Remove(
        base: openmc.Region = None, part_to_remove: openmc.Halfspace = None
    ) -> openmc.Halfspace:
        """
        Remove a halfspace from a base region.

        Parameters
        ----------
        base : openmc.Region, optional
            The base region from which a halfspace will be removed. If not provided and part_to_remove is provided, the complement of the part_to_remove will be returned.
        part_to_remove : openmc.Halfspace, optional
            The halfspace to remove from the base region. If not provided, the base region will be returned.

        Returns
        -------
        openmc.Halfspace
            The resulting region after removing the part_to_remove from the base region. If base is None and part_to_remove is provided, the complement of part_to_remove will be returned. If both are provided, the intersection of the base and the complement of part_to_remove will be returned.
        """
        newRegion = None
        if base is None and part_to_remove is not None:
            newRegion = ~part_to_remove
        elif base is None:
            newRegion = None
        elif part_to_remove is None:
            newRegion = base
        else:
            newRegion = base & ~part_to_remove
        return newRegion

    @staticmethod
    def Merge(regions: list[openmc.Region]) -> openmc.Region:
        """
        Merge a list of regions into a single region.

        Parameters
        ----------
        regions : list of openmc.Region
            A list of regions to be merged into a single region.

        Returns
        -------
        openmc.Region
            The resulting region after merging all provided regions. If the list is empty, None will be returned.
        """
        newRegion = None
        for region in regions:
            newRegion = region if newRegion is None else region | newRegion
        return newRegion

    @staticmethod
    def AddMerge(base, regions) -> openmc.Region:
        """
        Add a base region to the merged result of a list of regions.

        Parameters
        ----------
        base : openmc.Region
            The base region to which the merged regions will be added.
        regions : list of openmc.Region
            A list of regions to be merged and then added to the base region.

        Returns
        -------
        openmc.Region
            The resulting region after adding the base region to the merged regions.
        """
        return CombineRegionGenerator.Add(base, CombineRegionGenerator.Merge(regions))

    @staticmethod
    def RemoveMerge(base, regions) -> openmc.Region:
        """
        Remove the merged result of a list of regions from a base region.

        Parameters
        ----------
        base : openmc.Region
            The base region from which the merged regions will be removed.
        regions : list of openmc.Region
            A list of regions to be merged and then removed from the base region.

        Returns
        -------
        openmc.Region
            The resulting region after removing the merged regions from the base region.
        """
        return CombineRegionGenerator.Remove(
            base, CombineRegionGenerator.Merge(regions)
        )
