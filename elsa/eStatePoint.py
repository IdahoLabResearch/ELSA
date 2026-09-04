# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utilities for extracting and processing tally data from an OpenMC state point.

This module defines :class:`EStatePoint`, a thin wrapper around :class:`openmc.StatePoint`
that adds convenient methods for printing tally information and retrieving tally
results as NumPy arrays.  The class is intended for interactive analysis of
Monte-Carlo simulation output.
"""

import numpy as np
import openmc
import warnings


class EStatePoint(openmc.StatePoint):
    """
    Extended OpenMC :class:`~openmc.StatePoint` with helper methods for tally analysis.

    The class inherits all functionality of :class:`openmc.StatePoint` and provides
    additional convenience methods to:

    * Print a concise overview of all tallies contained in the state point.
    * Extract energy-dependent tally results, optionally normalised by energy or
      lethargy.
    * Retrieve the mesh associated with a mesh-filtered tally.
    * Extract mesh-filtered tally results as 3-D NumPy arrays.

    Parameters
    ----------
    filepath : str
        Path to the state point file to be loaded.
    autolink : bool, optional
        If ``True`` (default), automatically link the state point to the source
        simulation input file.

    Raises
    ------
    FileNotFoundError
        If ``filepath`` does not exist.
    openmc.StatePointError
        If the file cannot be interpreted as a valid OpenMC state point.
    """

    def __init__(self, filepath, autolink=True):
        """
        Initialise the extended state point.

        Parameters
        ----------
        filepath : str
            Path to the OpenMC state point file.
        autolink : bool, optional
            When ``True`` (default) the state point will automatically attempt to link
            to its corresponding input file.

        Raises
        ------
        FileNotFoundError
            If ``filepath`` does not point to an existing file.
        openmc.StatePointError
            If the file cannot be parsed as a state point.
        """
        super().__init__(filepath, autolink)

    def print_tallies_infos(self):
        """
        Print a short summary of each tally stored in the state point.

        For every tally, the method outputs the tally identifier, its name, the list
        of filter types applied, and the associated scores.  The output is directed to
        print and is primarily intended for interactive inspection.

        Raises
        ------
        AttributeError
            If the state point does not contain a ``tallies`` attribute (unlikely as
            it is provided by :class:`openmc.StatePoint`).
        """
        for id, tally in self.tallies.items():
            print(
                f"{id:4d} - {tally.name:30s} : {[type(element) for element in tally.filters]} {tally.scores}"
            )

    def get_scalar_value(self, tally_index: int) -> dict:
        """
        Retrieve the mean and standard deviation of a scalar (single-bin) tally.
 
        Intended for tallies with no filters (or filters/nuclides/scores that
        collapse to exactly one row), e.g. a single reaction rate or flux
        integral. For tallies with multiple bins (energy, mesh, multiple
        nuclides/scores, etc.), use :meth:`get_energy_values` or
        :meth:`get_mesh_values` instead.
 
        Parameters
        ----------
        tally_index : int
            The identifier of the tally (as used in ``self.tallies``).
 
        Returns
        -------
        dict
            Dictionary with keys ``'mean'`` and ``'std. dev.'``.
 
        Raises
        ------
        KeyError
            If ``tally_index`` does not correspond to an existing tally.
        AssertionError
            If the tally does not resolve to exactly one row (i.e. it is not
            actually scalar).
        """
        tally:openmc.Tally = self.tallies[tally_index]
        df = tally.get_pandas_dataframe()
        assert len(df) == 1, (
            f"Tally {tally_index} has {len(df)} rows; get_scalar_value() "
            "expects a scalar (single-row) tally."
        )
        result = {}
        # Bracket indexing (rather than .at) transparently handles both
        # flat columns and the MultiIndex columns get_pandas_dataframe()
        # produces when filters/nuclides/scores are present.
        result["mean"] = df["mean"].iloc[0]
        result["std. dev."] = df["std. dev."].iloc[0]
        return result

    def get_energy_values(self, tally_index: int, normalisation=None):
        """
        Retrieve energy-dependent data from a specified tally.

        The method extracts the low and high energy bounds, mean values, and
        standard deviations for the selected tally and groups the results according
        to any non-energy filters that are present.  Optionally, the results can be
        normalised by the width of the energy or lethargy bins.

        Parameters
        ----------
        tally_index : int
            The identifier of the tally (as used in ``self.tallies``) from which to
            extract data.
        normalisation : {None, 'energy', 'lethargy'}, optional
            If ``'energy'``, the mean and standard deviation are divided by the
            energy bin width (eV).  If ``'lethargy'``, they are divided by the
            lethargy bin width.  If ``None`` (default), no normalisation is applied.

        Returns
        -------
        list of dict
            A list where each entry corresponds to a unique combination of the
            non-energy filters.  Each dictionary contains:

            * ``'filters'``: ``dict`` mapping filter names to their values for the
              specific group.
            * ``'energies'``: ``np.ndarray`` of shape ``(n_bins + 1,)`` containing the
              lower and upper bounds of each energy bin (in eV).
            * ``'mean'``: ``np.ndarray`` of shape ``(n_bins,)`` with the mean tally
              values for each bin (optionally normalised).
            * ``'std. dev.'``: ``np.ndarray`` of shape ``(n_bins,)`` with the standard
              deviation for each bin (optionally normalised).

        Raises
        ------
        AssertionError
            If ``normalisation`` is not one of ``None``, ``'lethargy'`` or ``'energy'``.
        KeyError
            If ``tally_index`` does not correspond to an existing tally in the state
            point.
        """
        assert normalisation in [None, "lethargy", "energy"]
        tally:openmc.Tally = self.tallies[tally_index]
        df = tally.get_pandas_dataframe()
        other_filters = [
            column
            for column in list(df.columns)
            if column
            not in ["energy low [eV]", "energy high [eV]", "mean", "std. dev."]
        ]
        # List the number of different results in the score
        results_filters = []
        for i in df.index:
            filter_values = {}
            for other_filter in other_filters:
                filter_values[other_filter] = df.at[i, other_filter]
            if filter_values not in results_filters:
                results_filters.append(filter_values)
        # Load results
        results = []
        for rfilter in results_filters:
            # Process filters
            subDf = df
            for key, value in rfilter.items():
                truthDf = subDf[key] == value
                subDf = subDf[truthDf]
            # Process columns
            energies = np.array(list(subDf["energy low [eV]"]) + [subDf.iat[-1, 1]])
            mean = subDf["mean"].to_numpy()
            stdDev = subDf["std. dev."].to_numpy()
            if normalisation == "energy":
                energyBins = energies[1:] - energies[:-1]
                mean = mean / energyBins
                stdDev = stdDev / energyBins
            elif normalisation == "lethargy":
                lethargyBins = np.log(energies[1:]) - np.log(energies[:-1])
                mean = mean / lethargyBins
                stdDev = stdDev / lethargyBins
            # Fill result dictionnary
            result = {}
            result["filters"] = rfilter
            result["energies"] = energies
            result["mean"] = mean
            result["std. dev."] = stdDev
            results.append(result)
        return results

    def get_mesh(self, tally_index: int):
        """
        Return the :class:`openmc.Mesh` associated with a mesh-filtered tally.

        The method searches the filters of the specified tally for an instance of
        :class:`openmc.MeshFilter` and returns the underlying mesh object.  If no
        mesh filter is present, a warning is issued and ``None`` is returned.

        Parameters
        ----------
        tally_index : int
            Identifier of the tally whose mesh is to be retrieved.

        Returns
        -------
        openmc.Mesh or None
            The mesh linked to the tally, or ``None`` if the tally does not contain a
            :class:`openmc.MeshFilter`.

        Raises
        ------
        KeyError
            If ``tally_index`` is not a valid key in ``self.tallies``.
        """
        tally = self.tallies[tally_index]
        for tFilter in tally.filters:
            if isinstance(tFilter, openmc.MeshFilter):
                return tFilter._mesh
        warnings.warn(f"No MeshFilter found. Will return 'None'.")
        return None

    def get_mesh_values(self, tally_index: int):
        """
        Extract mesh-filtered tally results as NumPy arrays.

        For a tally that uses a mesh filter, this method reconstructs the three-dimensional
        arrays of mean values and standard deviations on the mesh.  Results are grouped
        by any additional (non-mesh) filters present on the tally.

        Parameters
        ----------
        tally_index : int
            Identifier of the mesh-filtered tally to process.

        Returns
        -------
        list of dict
            Each dictionary corresponds to a unique combination of the non-mesh filters
            and contains:

            * ``'filters'``: ``dict`` mapping filter names to their values for the
              specific group.
            * ``'mean'``: ``np.ndarray`` of shape ``(n_x, n_y, n_z)`` with the mean
              tally values on the mesh.
            * ``'std. dev.'``: ``np.ndarray`` of shape ``(n_x, n_y, n_z)`` with the
              standard deviation on the mesh.

        Raises
        ------
        KeyError
            If ``tally_index`` does not correspond to an existing tally.
        ValueError
            If the tally does not contain mesh filter columns ``('x',)``, ``('y',)``,
            and ``('z',)`` required to rebuild the mesh arrays.
        """
        tally = self.tallies[tally_index]
        df = tally.get_pandas_dataframe()
        other_filters = []
        xfilter, yfilter, zfilter = None, None, None
        for column in list(df.columns):
            if column[1] == "x":
                xfilter = column
            elif column[1] == "y":
                yfilter = column
            elif column[1] == "z":
                zfilter = column
            elif column[0] not in ["mean", "std. dev."]:
                other_filters.append(column)
        # List the number of different results in the score and get the size fo the mesh
        results_filters = []
        nX, nY, nZ = 0, 0, 0
        for i in df.index:
            nX = max(nX, df.at[i, xfilter])
            nY = max(nY, df.at[i, yfilter])
            nZ = max(nZ, df.at[i, zfilter])
            filter_values = {}
            for other_filter in other_filters:
                filter_values[other_filter] = df.at[i, other_filter]
            if filter_values not in results_filters:
                results_filters.append(filter_values)
        # Load results
        results = []
        for rfilter in results_filters:
            # Process filters
            subDf = df
            for key, value in rfilter.items():
                truthDf = subDf[key] == value
                subDf = subDf[truthDf]
            # Process columns
            mean = np.zeros((nX, nY, nZ))
            stdDev = np.zeros((nX, nY, nZ))
            for i in subDf.index:
                x = int(subDf.at[i, xfilter]) - 1
                y = int(subDf.at[i, yfilter]) - 1
                z = int(subDf.at[i, zfilter]) - 1
                mean[x, y, z] = float(subDf.at[i, ("mean", "")])
                stdDev[x, y, z] = float(subDf.at[i, ("std. dev.", "")])
            # update rfilter
            ufilter = {}
            for key, value in rfilter.items():
                ufilter[key[0]] = value
            # Fill result dictionnary
            result = {}
            result["mesh"] = self.get_mesh(tally_index)
            result["filters"] = ufilter
            result["mean"] = mean
            result["std. dev."] = stdDev
            results.append(result)
        return results
