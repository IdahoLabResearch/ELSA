# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import elsa

# ************************************************************* Helper functions


def is_in_region(point, region: elsa.openmc.Region, onRegion=True):
    if isinstance(region, elsa.openmc.Halfspace):
        surface = region.surface
        evaluation = surface.evaluate(point)
        side = region.side
        if onRegion:
            return (evaluation >= 0.0 and side == "+") or (
                evaluation <= 0.0 and side == "-"
            )
        else:
            return (evaluation > 0.0 and side == "+") or (
                evaluation < 0.0 and side == "-"
            )
    elif isinstance(region, elsa.openmc.Complement):
        node = region.node
        return not is_in_region(point, node, not onRegion)
    elif isinstance(region, elsa.openmc.Intersection):
        nodes = region._nodes
        inRegion = True
        for node in nodes:
            inNode = is_in_region(point, node, onRegion)
            if not inNode:
                inRegion = False
        return inRegion
    elif isinstance(region, elsa.openmc.Union):
        nodes = region._nodes
        inRegion = False
        for node in nodes:
            inNode = is_in_region(point, node, onRegion)
            if inNode:
                inRegion = True
        return inRegion


def assert_origin(region, expected_outcome=True):
    assert is_in_region((0.0, 0.0, 0.0), region) == expected_outcome


def assert_monovectors(
    region, vlength=1.0, expected_outcome=[True, True, True, True, True, True]
):
    d = vlength
    assert is_in_region((-d, 0.0, 0.0), region) == expected_outcome[0]
    assert is_in_region((+d, 0.0, 0.0), region) == expected_outcome[1]
    assert is_in_region((0.0, -d, 0.0), region) == expected_outcome[2]
    assert is_in_region((0.0, +d, 0.0), region) == expected_outcome[3]
    assert is_in_region((0.0, 0.0, -d), region) == expected_outcome[4]
    assert is_in_region((0.0, 0.0, +d), region) == expected_outcome[5]


def assert_XYvectors(region, vlength=1.0, expected_outcome=[True, True, True, True]):
    d = vlength
    assert is_in_region((-d, -d, 0.0), region) == expected_outcome[0]
    assert is_in_region((+d, -d, 0.0), region) == expected_outcome[1]
    assert is_in_region((-d, +d, 0.0), region) == expected_outcome[2]
    assert is_in_region((+d, +d, 0.0), region) == expected_outcome[3]


def assert_XZvectors(region, vlength=1.0, expected_outcome=[True, True, True, True]):
    d = vlength
    assert is_in_region((-d, 0.0, -d), region) == expected_outcome[0]
    assert is_in_region((+d, 0.0, -d), region) == expected_outcome[1]
    assert is_in_region((-d, 0.0, +d), region) == expected_outcome[2]
    assert is_in_region((+d, 0.0, +d), region) == expected_outcome[3]


def assert_YZvectors(region, vlength=1.0, expected_outcome=[True, True, True, True]):
    d = vlength
    assert is_in_region((0.0, -d, -d), region) == expected_outcome[0]
    assert is_in_region((0.0, +d, -d), region) == expected_outcome[1]
    assert is_in_region((0.0, -d, +d), region) == expected_outcome[2]
    assert is_in_region((0.0, +d, +d), region) == expected_outcome[3]


def assert_XYZvectors(
    region,
    vlength=1.0,
    expected_outcome=[True, True, True, True, True, True, True, True],
):
    d = vlength
    assert is_in_region((-d, -d, -d), region) == expected_outcome[0]
    assert is_in_region((+d, -d, -d), region) == expected_outcome[1]
    assert is_in_region((-d, +d, -d), region) == expected_outcome[2]
    assert is_in_region((+d, +d, -d), region) == expected_outcome[3]
    assert is_in_region((-d, -d, +d), region) == expected_outcome[4]
    assert is_in_region((+d, -d, +d), region) == expected_outcome[5]
    assert is_in_region((-d, +d, +d), region) == expected_outcome[6]
    assert is_in_region((+d, +d, +d), region) == expected_outcome[7]
