# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utilities for manipulating and combine OpenMC regions to generate list of regions.

The :class:`MultiCombineGenerator` class provides static convenience methods that
apply the additive or subtractive region operations defined in
:class:`~.combineRegionGenerator.CombineRegionGenerator` to one or many
:class:`openmc.Region` objects.  Internally, each method forwards the call to
:class:`~.multiCallWrapper.MultiCallWrapper` which handles broadcasting of
single objects to lists and returns a list of resulting regions.
"""

import openmc
from .combineRegionGenerator import CombineRegionGenerator
from .multiCallWrapper import MultiCallWrapper


class MultiCombineGenerator:
    """
    Utilities for manipulating and combine OpenMC regions to generate list of regions.

    This class does not maintain state; it only groups together two static
    methods that delegate to :class:`CombineRegionGenerator` via
    :class:`MultiCallWrapper`.  Both methods accept either a single
    :class:`openmc.Region` or a list of regions for the *base* argument, and
    similarly for the region(s) to be added or removed.  The result is always
    returned as a list of :class:`openmc.Region` objects, one for each input
    ``base`` element.
    """

    @staticmethod
    def Adds(
        base: openmc.Region | list, part_to_add: openmc.Region | list
    ) -> list[openmc.Region]:
        """
        Add one or more regions to one or more base regions.

        Parameters
        ----------
        base : openmc.Region or list of openmc.Region
            The region(s) to which ``part_to_add`` will be added.  If a single
            region is supplied it is internally promoted to a one-element list.
        part_to_add : openmc.Region or list of openmc.Region
            The region(s) to be added to each element of ``base``.  When a
            list is supplied, it must be broadcastable to the length of
            ``base`` (i.e., either a single element or a list of the same length).

        Returns
        -------
        list of openmc.Region
            A list containing the resulting regions after the addition operation.
            The list length matches the length of the broadcasted ``base`` input.

        Raises
        ------
        TypeError
            If ``base`` or ``part_to_add`` are not ``openmc.Region`` instances
            or lists thereof.
        ValueError
            If the provided lists cannot be broadcast together (e.g., mismatched
            lengths).
        """
        return MultiCallWrapper.CallGenerator(
            CombineRegionGenerator.Add, base=base, part_to_add=part_to_add
        )

    @staticmethod
    def Removes(
        base: openmc.Region | list, part_to_remove: openmc.Region | list
    ) -> list[openmc.Region]:
        """
        Remove one or more regions from one or more base regions.

        Parameters
        ----------
        base : openmc.Region or list of openmc.Region
            The region(s) from which ``part_to_remove`` will be subtracted.
        part_to_remove : openmc.Region or list of openmc.Region
            The region(s) to remove from each element of ``base``.  As with
            :meth:`Adds`, the argument may be a single region or a broadcastable
            list.

        Returns
        -------
        list of openmc.Region
            A list containing the resulting regions after the removal operation.
            The length corresponds to the broadcasted ``base`` input.

        Raises
        ------
        TypeError
            If ``base`` or ``part_to_remove`` are not ``openmc.Region`` instances
            or lists thereof.
        ValueError
            If the input lists cannot be broadcast together.
        """
        return MultiCallWrapper.CallGenerator(
            CombineRegionGenerator.Remove, base=base, part_to_remove=part_to_remove
        )
