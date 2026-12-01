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
