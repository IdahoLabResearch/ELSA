# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa

# ************************************************************************ Tests


def test_xy_plot(ematerials_init):
    colors = ematerials_init.get_colors()
    plot = elsa.PlotManager.xy_plot(colors, 0.0, 0.0, 0.0, overlap=True)
    assert isinstance(plot, elsa.openmc.Plot)
    assert plot.origin == (0.0, 0.0, 0.0)
    assert plot.basis == "xy"
    assert plot.width == (10, 10)


def test_z_plot(ematerials_init):
    colors = ematerials_init.get_colors()
    plot = elsa.PlotManager.z_plot(colors, 0.0)
    assert isinstance(plot, elsa.openmc.Plot)
    assert plot.origin == (0.0, 0.0, 0.0)
    assert plot.basis == "xy"
    assert plot.width == (10, 10)


def test_xz_plot(ematerials_init):
    colors = ematerials_init.get_colors()
    plot = elsa.PlotManager.xz_plot(colors, 0.0, 0.0, 0.0, overlap=True)
    assert isinstance(plot, elsa.openmc.Plot)
    assert plot.origin == (0.0, 0.0, 0.0)
    assert plot.basis == "xz"
    assert plot.width == (10, 10)


def test_y_plot(ematerials_init):
    colors = ematerials_init.get_colors()
    plot = elsa.PlotManager.y_plot(colors, 0.0)
    assert isinstance(plot, elsa.openmc.Plot)
    assert plot.origin == (0.0, 0.0, 0.0)
    assert plot.basis == "xz"
    assert plot.width == (10, 10)


def test_yz_plot(ematerials_init):
    colors = ematerials_init.get_colors()
    plot = elsa.PlotManager.yz_plot(colors, 0.0, 0.0, 0.0, overlap=True)
    assert isinstance(plot, elsa.openmc.Plot)
    assert plot.origin == (0.0, 0.0, 0.0)
    assert plot.basis == "yz"
    assert plot.width == (10, 10)


def test_x_plot(ematerials_init):
    colors = ematerials_init.get_colors()
    plot = elsa.PlotManager.x_plot(colors, 0.0)
    assert isinstance(plot, elsa.openmc.Plot)
    assert plot.origin == (0.0, 0.0, 0.0)
    assert plot.basis == "yz"
    assert plot.width == (10, 10)


def test_solid_plot(ematerials_init):
    colors = ematerials_init.get_colors()
    plot = elsa.PlotManager.solid_plot(colors, opaque_domains=None)
    assert isinstance(plot, elsa.openmc.SolidRayTracePlot)


def test_solid_plot_error(ematerials_init):
    colors = ematerials_init.get_colors()
    with pytest.raises(ValueError, match="diffuse_fraction must be between 0 and 1, got -1."):
        elsa.PlotManager.solid_plot(colors, diffuse_fraction=-1.)
