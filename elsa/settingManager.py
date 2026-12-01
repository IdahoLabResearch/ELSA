# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

"""
settingManager Module

This module defines the SettingsManager class, which provides methods for creating and managing
settings for OpenMC simulations.

Classes:
    SettingsManager: A class with static methods for creating and managing OpenMC simulation settings.

"""

import openmc
import openmc.stats


class SettingsManager:
    """A class with static methods for creating and managing OpenMC simulation settings."""

    @staticmethod
    def quick_settings(
        particles=1000,
        batches=500,
        inactive=10,
        sourcepoint=(0.0, 0.0, 0.0),
        run_mode="eigenvalue",
    ):
        """
        Quickly creates a basic set of OpenMC simulation settings with specified parameters.

        Parameters
        ----------
        particles : int, optional
            Number of particles per batch. Default is 1000.
        batches : int, optional
            Number of batches to run. Default is 500.
        inactive : int, optional
            Number of inactive batches. Default is 10.
        sourcepoint : tuple of float, optional
            Coordinates of the source point in the format (x, y, z). Default is (0., 0., 0.).
        rune_mode : str, optional
            The run mode of the calculation. Default is "eigenvalue".

        Returns
        -------
        settings : openmc.Settings
            The created OpenMC Settings object with the specified parameters.

        """
        point = openmc.stats.Point(sourcepoint)
        source = openmc.IndependentSource(space=point)
        settings = openmc.Settings()
        settings.inactive = inactive
        settings.batches = batches
        settings.particles = particles
        settings.source = source
        settings.run_mode = run_mode
        return settings

    @staticmethod
    def materials_volume_calculation(
        materials,
        samples=100000,
        xlim=(-1.0, +1.0),
        ylim=(-1.0, +1.0),
        zlim=(-1.0, +1.0),
    ):
        """
        Creates a volume calculation object for the provided materials within the specified spatial limits.

        Parameters
        ----------
        materials : list of openmc.Material
            List of OpenMC Material objects for which the volume calculation is to be performed.
        samples : int, optional
            Number of samples to use for the volume calculation. Default is 100000.
        xlim : tuple of float, optional
            The lower and upper limits of the x-axis for the volume calculation. Default is (-1.0, +1.0).
        ylim : tuple of float, optional
            The lower and upper limits of the y-axis for the volume calculation. Default is (-1.0, +1.0).
        zlim : tuple of float, optional
            The lower and upper limits of the z-axis for the volume calculation. Default is (-1.0, +1.0).

        Returns
        -------
        openmc.VolumeCalculation
            The created OpenMC VolumeCalculation object configured with the specified parameters.

        """
        lower_left = (xlim[0], ylim[0], zlim[0])
        upper_right = (xlim[1], ylim[1], zlim[1])
        return openmc.VolumeCalculation(materials, samples, lower_left, upper_right)
