# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
Utility module that provides factory methods for creating :class:`openmc.Tally` objects
with common filter configurations.

The functions return ready-to-use ``openmc.Tally`` instances; the caller may further
customise the tally (e.g., set estimator, add user-defined bins) before adding it to
an :class:`openmc.Model`.
"""
import numpy as np
import pandas as pds
import openmc
import openmc.model

class TrisoManager:

    @staticmethod
    def create_centers(radius:float, region:openmc.Region, packing_fraction:float=0.40, path:str = None, cell_id:int=None, **kwargs):
        """
        Generate randomly packed, non-overlapping sphere centers within a region.

        Parameters
        ----------
        radius : float
            Radius of the spheres to pack.
        region : openmc.Region
            Container region in which the spheres are packed.
        packing_fraction : float, optional
            Target packing fraction, forwarded to ``openmc.model.pack_spheres``
            as ``pf``. Defaults to ``0.40``.
        path : str or None, optional
            If provided, write the generated centers (plus ``radius`` and
            ``cell_id``) to this CSV path (space-separated, no header).
            Defaults to ``None`` (no file written).
        cell_id : int, optional
            Cell ID to record alongside each center in the output CSV.
            Required whenever ``path`` is provided.
        **kwargs
            Additional keyword arguments forwarded to
            ``openmc.model.pack_spheres`` (e.g. ``seed``, ``initial_pf``).

        Returns
        -------
        numpy.ndarray
            Array of shape ``(n, 3)`` with the generated sphere centers.

        Raises
        ------
        ValueError
            If ``path`` is provided but ``cell_id`` is ``None``.
        """
        centers = openmc.model.pack_spheres(radius, region, pf=packing_fraction, **kwargs)
        if path is not None:
            if cell_id is None:
                raise ValueError(
                    "'cell_id' must be provided when 'path' is set, so it can "
                    "be recorded in the output CSV."
                )
            radii = np.full_like(centers[:,0], radius)
            ids = np.full_like(centers[:,0], cell_id)
            df = pds.DataFrame.from_dict({0:centers[:,0], 1:centers[:,1], 2:centers[:,2], 3:radii, 4:ids})
            df.to_csv(path, sep=" ", header=False, index=False)
        return centers

    @staticmethod
    def load_centers(path:str):
        """
        Load sphere centers previously written by :meth:`create_centers`.

        Parameters
        ----------
        path : str
            Path to the space-separated CSV file (no header) written by
            :meth:`create_centers`. Only the first three columns (x, y, z)
            are read; radius and cell_id columns are ignored.

        Returns
        -------
        list of tuple
            List of ``(x, y, z)`` center coordinates.
        """
        df = pds.read_csv(path, sep=" ", header=None)
        centers = []
        xarray = df[0].to_numpy()
        yarray = df[1].to_numpy()
        zarray = df[2].to_numpy()
        for i in range(len(xarray)):
            centers.append((xarray[i], yarray[i], zarray[i]))
        return centers

    @staticmethod
    def create_lattice(radius:float, universe:openmc.Universe, centers:list, background:openmc.Material | openmc.Universe | openmc.Lattice, region:openmc.Region, pitch:float):
        """
        Place TRISO particles at the given centers into a lattice for
        optimized tracking.

        The lattice shape (cell count per axis) is derived from ``region``'s
        bounding box and ``pitch``, rounded up so the lattice fully covers
        the bounding box (it may extend slightly beyond it by up to one
        ``pitch`` per axis when the extent divides ``pitch`` exactly).

        Parameters
        ----------
        radius : float
            Radius of each TRISO particle.
        universe : openmc.Universe
            Universe used to fill each TRISO particle.
        centers : list
            List of ``(x, y, z)`` center coordinates for the particles,
            e.g. as returned by :meth:`create_centers` or :meth:`load_centers`.
        background : openmc.Material or openmc.Universe or openmc.Lattice
            Fill used anywhere within the lattice outside of a TRISO particle.
        region : openmc.Region
            Region whose bounding box defines the lattice's extent.
        pitch : float
            Lattice cell pitch (same value used in x, y, and z).

        Returns
        -------
        openmc.RectLattice
            Lattice containing the TRISO particles.
        """
        trisos = [openmc.model.TRISO(radius, universe, center) for center in centers]
        lower_left, upper_right = region.bounding_box
        shape = [int(i+1) for i in (upper_right - lower_left)/pitch]
        triso_lattice = openmc.model.create_triso_lattice(
            trisos=trisos,
            lower_left=lower_left,
            pitch=(pitch, pitch, pitch),
            shape=shape,
            background=background)
        return triso_lattice