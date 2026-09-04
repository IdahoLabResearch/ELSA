# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import pytest
import elsa
import numpy as np
import h5py

# ********************************************************************* Fixtures
@pytest.fixture
def emgxs():
    return elsa.EMGXS.from_hdf5("tests/unit_tests/mgxs.h5")

# ************************************************************************ Tests

def test_from_hdf5(emgxs):
    assert set(emgxs.keys()) == {"attrs", "dome_air", "dome_hd_concrete", "dome_water"}
    assert "order" in emgxs["dome_air"]["attrs"].keys()

def test_export_to_hdf5(emgxs, tmp_path):
    emgxs.export_to_hdf5(f"{tmp_path}/tmp_mgxs.h5")
    assert (tmp_path / "tmp_mgxs.h5").exists()


def test_from_hdf5_against_raw(emgxs):
    def _compare_attrs(emgxs_attrs: dict, h5_obj):
        assert set(emgxs_attrs.keys()) == set(h5_obj.attrs.keys())
        for key in h5_obj.attrs:
            np.testing.assert_array_equal(emgxs_attrs[key], h5_obj.attrs[key])
    def _compare(emgxs_node: dict, h5_obj):
        _compare_attrs(emgxs_node["attrs"], h5_obj)
        assert set(emgxs_node.keys()) - {"attrs"} == set(h5_obj.keys())

        for key in h5_obj.keys():
            if isinstance(h5_obj[key], h5py.Group):
                assert isinstance(emgxs_node[key], dict)
                _compare(emgxs_node[key], h5_obj[key])
            elif isinstance(h5_obj[key], h5py.Dataset):
                assert isinstance(emgxs_node[key], dict)
                assert "value" in emgxs_node[key]
                np.testing.assert_array_equal(emgxs_node[key]["value"], h5_obj[key][()])
                _compare_attrs(emgxs_node[key]["attrs"], h5_obj[key])

    with h5py.File("tests/unit_tests/mgxs.h5", "r") as f:
        _compare(emgxs, f)

def test_roundtrip_hdf5(emgxs, tmp_path):
    def _compare(original, exported):
        def _compare_attrs(orig_attrs, exp_attrs):
            assert set(orig_attrs.keys()) == set(exp_attrs.keys())
            for key in orig_attrs:
                np.testing.assert_array_equal(orig_attrs[key], exp_attrs[key])
        # Compare attrs first
        _compare_attrs(original.attrs, exported.attrs)
        assert set(original.keys()) == set(exported.keys())
        # Loop on keys
        for key in original.keys():
            if isinstance(original[key], h5py.Group):
                _compare(original[key], exported[key])
            elif isinstance(original[key], h5py.Dataset):
                np.testing.assert_array_equal(original[key][()], exported[key][()])
                _compare_attrs(original[key].attrs, exported[key].attrs)

    export_path = f"{tmp_path}/tmp_mgxs.h5"
    emgxs.export_to_hdf5(export_path)

    with h5py.File("tests/unit_tests/mgxs.h5", "r") as original, \
         h5py.File(export_path, "r") as exported:
        _compare(original, exported)

def test_total_correction(emgxs):
    name        = "dome_water"
    temperature = "294K"
    node        = emgxs[name][temperature]

    # ── Snapshot before correction ────────────────────────────────────────────
    total_before      = node["total"]["value"].copy()
    absorption_before = node["absorption"]["value"].copy()
    scatter_before    = node["scatter_data"]["scatter_matrix"]["value"].copy()
    order             = emgxs[name]["attrs"]["order"]

    # ── Apply correction ──────────────────────────────────────────────────────
    factor           = 0.9
    correctionVector = np.full(len(total_before), factor)
    emgxs.total_correction(name, correctionVector, temperature)

    total_after   = node["total"]["value"]
    scatter_after = node["scatter_data"]["scatter_matrix"]["value"]

    # ── Total XS checks ───────────────────────────────────────────────────────
    # Total XS scaled by 0.9 everywhere (flip of uniform vector is itself)
    np.testing.assert_array_almost_equal(total_after, total_before * factor)
    # Absorption must be unchanged
    np.testing.assert_array_equal(node["absorption"]["value"], absorption_before)
    # Corrected total must be strictly lower than original
    assert np.all(total_after < total_before)

    # ── Scatter matrix checks ─────────────────────────────────────────────────
    # Higher order moments (i > 0) must be unchanged
    for i in range(1, order + 1):
        np.testing.assert_array_equal(
            scatter_after[i::order+1], scatter_before[i::order+1]
        )
    # Total scatter (sum of l=0 moments) must have decreased
    assert np.sum(scatter_after[0::order+1]) < np.sum(scatter_before[0::order+1])
    # Total must remain non-negative everywhere
    assert np.all(total_after >= 0)

def test_replace(emgxs):
    name        = "dome_hd_concrete"
    temperature = "294K"

    # ── Build a source EMGXS with modified data ───────────────────────────────
    source = elsa.EMGXS.from_hdf5("tests/unit_tests/mgxs.h5")
    factor = 0.9
    correctionVector = np.full(len(source[name][temperature]["total"]["value"]), factor)
    source.total_correction(name, correctionVector, temperature)

    # ── Snapshot before replace ───────────────────────────────────────────────
    total_before = emgxs[name][temperature]["total"]["value"].copy()

    # ── Apply replace ─────────────────────────────────────────────────────────
    emgxs.replace(name, source)

    # ── Check replaced material matches source ────────────────────────────────
    np.testing.assert_array_equal(
        emgxs[name][temperature]["total"]["value"],
        source[name][temperature]["total"]["value"]
    )
    np.testing.assert_array_equal(
        emgxs[name][temperature]["scatter_data"]["scatter_matrix"]["value"],
        source[name][temperature]["scatter_data"]["scatter_matrix"]["value"]
    )

    # ── Check other materials are untouched ───────────────────────────────────
    for other in ["dome_air", "dome_water"]:
        np.testing.assert_array_equal(
            emgxs[other][temperature]["total"]["value"],
            source[other][temperature]["total"]["value"]
        )

    # ── Check the replace actually changed something ──────────────────────────
    assert not np.array_equal(emgxs[name][temperature]["total"]["value"], total_before)