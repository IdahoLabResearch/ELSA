# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utility module that provides factory methods for creating :class:`openmc.Tally` objects
with common filter configurations.

The functions return ready-to-use ``openmc.Tally`` instances; the caller may further
customise the tally (e.g., set estimator, add user-defined bins) before adding it to
an :class:`openmc.Model`.
"""

import numpy as np
import openmc
from .energyGroups import EnergyGroups


class TallyManager:
    """
    Collection of static factory methods for constructing :class:`openmc.Tally` objects.

    Each method creates a new ``openmc.Tally`` and attaches a specific set of
    filters (energy, cell, mesh, etc.) together with the desired scores.  The returned
    tally is **not** automatically added to any model - the user must do so
    explicitly.

    The class does not maintain any internal state; all methods are ``@staticmethod``.
    """

    @staticmethod
    def CustomFiltersTally(scores=["flux"], filters=[]) -> openmc.Tally:
        """
        Create a tally that uses an arbitrary list of filters.

        Parameters
        ----------
        scores : list of str, optional
            Scoring functions to be tallied (e.g., ``["flux"]``).  Defaults to
            ``["flux"]``.
        filters : list of :class:`openmc.Filter`, optional
            List of OpenMC filters to attach to the tally.  The list may be empty.

        Returns
        -------
        openmc.Tally
            A tally whose ``filters`` attribute contains the supplied filters and
            whose ``scores`` attribute is set to ``scores``.

        Raises
        ------
        TypeError
            If any element of ``filters`` is not an instance of ``openmc.Filter``.
        """
        tally = openmc.Tally()
        tally.filters = [*filters]
        tally.scores = scores
        return tally

    @staticmethod
    def EnergyTally(
        scores=["flux"], energyGroups=EnergyGroups.default, additional_filters=[]
    ) -> openmc.Tally:
        """
        Create a tally filtered by energy groups.

        Parameters
        ----------
        scores : list of str, optional
            Scoring functions to be tallied.  Defaults to ``["flux"]``.
        energyGroups : array_like, optional
            Sequence defining the energy bin boundaries (in eV).  If omitted,
            :data:`EnergyGroups.default` is used.
        additional_filters : list of :class:`openmc.Filter`, optional
            Extra filters to apply in addition to the energy filter.

        Returns
        -------
        openmc.Tally
            Tally with an :class:`openmc.EnergyFilter` configured with the supplied
            ``energyGroups`` and any ``additional_filters`` attached.

        Raises
        ------
        ValueError
            If ``energyGroups`` does not contain at least two values.
        """
        tally = openmc.Tally()
        energyFilter = openmc.EnergyFilter(energyGroups)
        tally.filters = [energyFilter, *additional_filters]
        tally.scores = scores
        return tally

    @staticmethod
    def CellTally(scores=["flux"], cell=None, additional_filters=[]) -> openmc.Tally:
        """
        Create a tally that is filtered by a specific cell.

        Parameters
        ----------
        scores : list of str, optional
            Scoring functions to be tallied.  Defaults to ``["flux"]``.
        cell : :class:`openmc.Cell` or int, optional
            The cell (or cell ID) to which the tally will be limited.  This argument
            must be provided; otherwise ``openmc.CellFilter`` will raise an error.
        additional_filters : list of :class:`openmc.Filter`, optional
            Extra filters to attach in addition to the cell filter.

        Returns
        -------
        openmc.Tally
            Tally with a :class:`openmc.CellFilter` for the specified ``cell`` and any
            ``additional_filters`` attached.

        Raises
        ------
        TypeError
            If ``cell`` is ``None`` or not a valid ``openmc.Cell`` / integer ID.
        """
        tally = openmc.Tally()
        cellFilter = openmc.CellFilter(cell)
        tally.filters = [cellFilter, *additional_filters]
        tally.scores = scores
        return tally

    @staticmethod
    def RectilinearMeshTally(
        scores=["flux"],
        x_grid=[-1.0, 1.0],
        y_grid=[-1.0, 1.0],
        z_grid=[-1.0, 1.0],
        additional_filters=[],
    ) -> openmc.Tally:
        """
        Create a tally that records results on a user-defined rectilinear mesh.

        Parameters
        ----------
        scores : list of str, optional
            Scoring functions to be tallied.  Defaults to ``["flux"]``.
        x_grid, y_grid, z_grid : array_like, optional
            Sequences of coordinate boundaries defining the mesh in each dimension.
            The arrays must be monotonic.  Defaults create a single cell spanning
            ``[-1, 1]`` in each direction.
        additional_filters : list of :class:`openmc.Filter`, optional
            Extra filters to attach to the tally.

        Returns
        -------
        openmc.Tally
            Tally with a :class:`openmc.MeshFilter` based on a rectilinear mesh built
            from the supplied grids.

        Raises
        ------
        ValueError
            If any of the grid arrays contain fewer than two points.
        """
        mesh = openmc.RectilinearMesh()
        mesh.x_grid = np.array(x_grid)
        mesh.y_grid = np.array(y_grid)
        mesh.z_grid = np.array(z_grid)
        meshFilter = openmc.MeshFilter(mesh)
        tally = openmc.Tally()
        tally.filters = [meshFilter, *additional_filters]
        tally.scores = scores
        return tally

    @staticmethod
    def RegularRectilinearMeshTally(
        scores=["flux"],
        xlim=(-5.0, 5.0),
        ylim=(-5.0, 5.0),
        zlim=(-5.0, 5.0),
        shape=(10, 10, 10),
        additional_filters=[],
    ) -> openmc.Tally:
        """
        Convenience wrapper that creates a regular rectilinear mesh tally.

        The mesh bounds are defined by ``xlim``, ``ylim`` and ``zlim`` and are divided
        evenly according to ``shape``.

        Parameters
        ----------
        scores : list of str, optional
            Scoring functions to be tallied.  Defaults to ``["flux"]``.
        xlim, ylim, zlim : tuple of float, optional
            Lower and upper bounds for each coordinate direction.
        shape : tuple of int, optional
            Number of mesh voxels in ``(x, y, z)``.  The number of grid points in each
            direction is ``shape[i] + 1``.
        additional_filters : list of :class:`openmc.Filter`, optional
            Extra filters to attach.

        Returns
        -------
        openmc.Tally
            Tally constructed via :meth:`RectilinearMeshTally` using the generated
            equally-spaced grids.

        Raises
        ------
        ValueError
            If any component of ``shape`` is non-positive.
        """
        x_grid = np.linspace(xlim[0], xlim[-1], shape[0] + 1)
        y_grid = np.linspace(ylim[0], ylim[-1], shape[1] + 1)
        z_grid = np.linspace(zlim[0], zlim[-1], shape[2] + 1)
        return TallyManager.RectilinearMeshTally(
            scores, x_grid, y_grid, z_grid, additional_filters
        )

    @staticmethod
    def CylindricalMeshTally(
        scores=["flux"],
        r_grid=[0.0, 1.0],
        phi_grid=[0.0, +np.pi],
        z_grid=[-1.0, 1.0],
        additional_filters=[],
    ) -> openmc.Tally:
        """
        Create a tally that records results on a cylindrical mesh.

        Parameters
        ----------
        scores : list of str, optional
            Scoring functions to be tallied.  Defaults to ``["flux"]``.
        r_grid : array_like, optional
            Radial bin boundaries (in cm).  Must contain at least two monotonic
            values.  Default creates a single radial bin from 0 to 1 cm.
        phi_grid : array_like, optional
            Azimuthal bin boundaries (in radians).  Default spans half a circle
            (0 to pi).
        z_grid : array_like, optional
            Axial bin boundaries (in cm).  Default creates a single bin from -1 to 1 cm.
        additional_filters : list of :class:`openmc.Filter`, optional
            Extra filters to attach.

        Returns
        -------
        openmc.Tally
            Tally with a :class:`openmc.MeshFilter` based on a cylindrical mesh defined
            by the supplied grids.

        Raises
        ------
        ValueError
            If any of the grids contain fewer than two points or are not monotonic.
        """
        mesh = openmc.CylindricalMesh(
            np.array(r_grid), np.array(z_grid), np.array(phi_grid)
        )
        meshFilter = openmc.MeshFilter(mesh)
        tally = openmc.Tally()
        tally.filters = [meshFilter, *additional_filters]
        tally.scores = scores
        return tally

    @staticmethod
    def EnergyAndCellTally(
        scores=["flux"], energyGroups=EnergyGroups.default, cell=None, additional_filters=[],
    ):
        """
        Create a tally filtered by both energy groups and a specific cell.
 
        Combines :meth:`EnergyTally` and :meth:`CellTally` into a single
        tally with both an energy filter and a cell filter attached.
 
        Parameters
        ----------
        scores : list of str, optional
            Scoring functions to be tallied.  Defaults to ``["flux"]``.
        energyGroups : array_like, optional
            Sequence defining the energy bin boundaries (in eV).  If omitted,
            :data:`EnergyGroups.default` is used.
        cell : :class:`openmc.Cell` or int, optional
            The cell (or cell ID) to which the tally will be limited.  This
            argument must be provided; otherwise ``openmc.CellFilter`` will
            raise an error.
        additional_filters : list of :class:`openmc.Filter`, optional
            Extra filters to attach in addition to the energy and cell filters.
 
        Returns
        -------
        openmc.Tally
            Tally with an :class:`openmc.CellFilter` for the specified ``cell``,
            an :class:`openmc.EnergyFilter` configured with the supplied
            ``energyGroups``, and any ``additional_filters`` attached.
 
        Raises
        ------
        TypeError
            If ``cell`` is ``None`` or not a valid ``openmc.Cell`` / integer ID.
        ValueError
            If ``energyGroups`` does not contain at least two values.
        """
        tally = openmc.Tally()
        cellFilter = openmc.CellFilter(cell)
        energyFilter = openmc.EnergyFilter(energyGroups)
        tally.filters = [cellFilter, energyFilter, *additional_filters]
        tally.scores = scores
        return tally