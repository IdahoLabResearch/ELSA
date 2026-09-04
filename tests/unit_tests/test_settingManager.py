# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa


# ********************************************************************* Fixtures
@pytest.fixture
def quick_settings_init():
    settings = elsa.SettingsManager.quick_settings(1000, 100, 10)
    return settings


@pytest.fixture
def materials_volume_calculation_init(materials_init):
    settings = elsa.SettingsManager.materials_volume_calculation(materials_init)
    return settings


# ************************************************************************ Tests


def test_quick_settings(quick_settings_init):
    assert isinstance(quick_settings_init, elsa.openmc.Settings)
    assert quick_settings_init.particles == 1000
    assert quick_settings_init.batches == 100
    assert quick_settings_init.inactive == 10


def test_materials_volume_calculation(materials_volume_calculation_init):
    assert isinstance(materials_volume_calculation_init, elsa.openmc.VolumeCalculation)
