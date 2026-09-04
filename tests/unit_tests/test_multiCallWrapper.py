# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
from _misc import *
import elsa.multiCallWrapper

# ************************************************************************ Tests


def test_CallSurfacePlus():
    regions = elsa.multiCallWrapper.MultiCallWrapper.CallSurfacePlus(
        elsa.openmc.ZCylinder, x0=0.0, y0=0.0, r=[1.0, 2.0]
    )
    assert len(regions) == 2


def test_CallSurfacePlus_nolist():
    regions = elsa.multiCallWrapper.MultiCallWrapper.CallSurfacePlus(
        elsa.openmc.ZCylinder, x0=0.0, y0=0.0, r=1.0
    )
    assert len(regions) == 1


def test_CallSurfacePlus_error():
    with pytest.raises(AssertionError):
        elsa.multiCallWrapper.MultiCallWrapper.CallSurfacePlus(
            elsa.openmc.ZCylinder, x0=[0.0], y0=0.0, r=[1.0, 2.0]
        )


def test_CallSurfaceMinus():
    regions = elsa.multiCallWrapper.MultiCallWrapper.CallSurfaceMinus(
        elsa.openmc.ZCylinder, x0=0.0, y0=0.0, r=[1.0, 2.0]
    )
    assert len(regions) == 2


def test_CallSurfaceMinus_error():
    with pytest.raises(AssertionError):
        elsa.multiCallWrapper.MultiCallWrapper.CallSurfaceMinus(
            elsa.openmc.ZCylinder, x0=[0.0], y0=0.0, r=[1.0, 2.0]
        )


def test_CallGenerator():
    regions = elsa.multiCallWrapper.MultiCallWrapper.CallGenerator(
        elsa.MultiRegionGenerator.Boxes,
        x0=[-1.0, -2.0],
        x1=+1.0,
        y0=-1.0,
        y1=+1.0,
        z0=-1.0,
        z1=+1.0,
    )
    assert len(regions) == 2


def test_CallGenerator_error():
    with pytest.raises(AssertionError):
        elsa.multiCallWrapper.MultiCallWrapper.CallGenerator(
            elsa.MultiRegionGenerator.Boxes,
            x0=[-1.0, -2.0],
            x1=[+1.0],
            y0=-1.0,
            y1=+1.0,
            z0=-1.0,
            z1=+1.0,
        )
