# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import warnings

import numpy as np
import pandas as pds
import pytest
import openmc
import openmc.model

from elsa import TrisoManager

def _box_region(half_width):
    """A cube of side 2*half_width centered at the origin."""
    xl = openmc.XPlane(-half_width, boundary_type="vacuum")
    xr = openmc.XPlane(half_width, boundary_type="vacuum")
    yl = openmc.YPlane(-half_width, boundary_type="vacuum")
    yr = openmc.YPlane(half_width, boundary_type="vacuum")
    zl = openmc.ZPlane(-half_width, boundary_type="vacuum")
    zr = openmc.ZPlane(half_width, boundary_type="vacuum")
    return +xl & -xr & +yl & -yr & +zl & -zr

# ---------------------------------------------------------------------------
# create_centers
# ---------------------------------------------------------------------------

def test_create_centers_returns_valid_shape():
    """Basic packing returns an (n, 3) numpy array with n >= 1."""
    region = _box_region(5.0)
    centers = TrisoManager.create_centers(radius=0.5, region=region, packing_fraction=0.1)
    assert isinstance(centers, np.ndarray)
    assert centers.ndim == 2
    assert centers.shape[1] == 3
    assert centers.shape[0] >= 1


def test_create_centers_no_overlap():
    """No two returned spheres overlap (pairwise distance >= 2*radius)."""
    radius = 0.5
    region = _box_region(5.0)
    centers = TrisoManager.create_centers(radius=radius, region=region, packing_fraction=0.1)
    diffs = centers[:, None, :] - centers[None, :, :]
    dist = np.sqrt((diffs ** 2).sum(axis=-1))
    np.fill_diagonal(dist, np.inf)
    assert dist.min() >= 2 * radius - 1e-6


def test_create_centers_within_region():
    """Every returned center lies inside the packing region."""
    region = _box_region(5.0)
    centers = TrisoManager.create_centers(radius=0.5, region=region, packing_fraction=0.1)
    for center in centers:
        assert tuple(center) in region


def test_create_centers_pf_monotonic():
    """A higher packing_fraction yields more spheres than a lower one."""
    region = _box_region(5.0)
    centers_low = TrisoManager.create_centers(
        radius=0.5, region=region, packing_fraction=0.05, seed=1
    )
    centers_high = TrisoManager.create_centers(
        radius=0.5, region=region, packing_fraction=0.2, seed=1
    )
    assert centers_high.shape[0] > centers_low.shape[0]


def test_create_centers_writes_valid_csv(tmp_path):
    """path + cell_id writes a CSV whose columns match radius/cell_id/coords."""
    region = _box_region(5.0)
    radius = 0.5
    cell_id = 42
    csv_path = tmp_path / "centers.csv"
    centers = TrisoManager.create_centers(
        radius=radius, region=region, packing_fraction=0.1,
        path=str(csv_path), cell_id=cell_id,
    )
    df = pds.read_csv(csv_path, sep=" ", header=None)
    assert len(df) == centers.shape[0]
    np.testing.assert_allclose(df[0].to_numpy(), centers[:, 0])
    np.testing.assert_allclose(df[1].to_numpy(), centers[:, 1])
    np.testing.assert_allclose(df[2].to_numpy(), centers[:, 2])
    assert (df[3] == radius).all()
    assert (df[4] == cell_id).all()


def test_create_centers_missing_cell_id_raises(tmp_path):
    """path without cell_id raises ValueError (regression test for the fix)."""
    region = _box_region(5.0)
    csv_path = tmp_path / "centers.csv"
    with pytest.raises(ValueError):
        TrisoManager.create_centers(
            radius=0.5, region=region, packing_fraction=0.1, path=str(csv_path)
        )
    assert not csv_path.exists()


def test_create_centers_works_via_instance():
    """
    Calling create_centers via an *instance* must behave identically to
    calling it via the class -- regression test for the missing
    @staticmethod fix.
    """
    region = _box_region(5.0)
    instance = TrisoManager()
    centers = instance.create_centers(radius=0.5, region=region, packing_fraction=0.1)
    assert isinstance(centers, np.ndarray)
    assert centers.shape[1] == 3
    assert centers.shape[0] >= 1


def test_create_centers_seed_determinism():
    """Same seed -> identical centers; different seed -> different centers."""
    region = _box_region(5.0)
    centers_a = TrisoManager.create_centers(radius=0.5, region=region, packing_fraction=0.1, seed=7)
    centers_b = TrisoManager.create_centers(radius=0.5, region=region, packing_fraction=0.1, seed=7)
    centers_c = TrisoManager.create_centers(radius=0.5, region=region, packing_fraction=0.1, seed=99)

    np.testing.assert_array_equal(centers_a, centers_b)
    assert centers_a.shape != centers_c.shape or not np.array_equal(centers_a, centers_c)


def test_create_centers_small_region_single_sphere():
    """
    A region sized for exactly one sphere, requested via num_spheres
    (passed through **kwargs, with packing_fraction explicitly set to None
    so 'pf' does not take precedence over 'num_spheres').
    """
    radius = 0.5
    region = _box_region(3 * radius)
    centers = TrisoManager.create_centers(
        radius=radius, region=region, packing_fraction=None, num_spheres=1
    )
    assert centers.shape == (1, 3)


# ---------------------------------------------------------------------------
# load_centers
# ---------------------------------------------------------------------------

def test_load_centers_round_trip_with_create_centers(tmp_path):
    """Centers written by create_centers are recovered unchanged by load_centers."""
    region = _box_region(5.0)
    csv_path = tmp_path / "centers.csv"
    written = TrisoManager.create_centers(
        radius=0.5, region=region, packing_fraction=0.1,
        path=str(csv_path), cell_id=1,
    )
    loaded = TrisoManager.load_centers(str(csv_path))
    assert len(loaded) == written.shape[0]
    for (x, y, z), row in zip(loaded, written):
        assert x == pytest.approx(row[0])
        assert y == pytest.approx(row[1])
        assert z == pytest.approx(row[2])


def test_load_centers_return_type(tmp_path):
    """Result is a list of length-3 tuples."""
    csv_path = tmp_path / "centers.csv"
    csv_path.write_text("0.1 0.2 0.3 99.0 555.0\n1.1 1.2 1.3 99.0 555.0\n")
    centers = TrisoManager.load_centers(str(csv_path))
    assert isinstance(centers, list)
    assert all(isinstance(c, tuple) and len(c) == 3 for c in centers)


def test_load_centers_column_order(tmp_path):
    """x, y, z are read from columns 0, 1, 2 specifically, not radius/cell_id."""
    csv_path = tmp_path / "centers.csv"
    csv_path.write_text("0.1 0.2 0.3 99.0 555.0\n")
    centers = TrisoManager.load_centers(str(csv_path))
    assert centers == [(0.1, 0.2, 0.3)]


def test_load_centers_single_row(tmp_path):
    """A one-row file returns a length-1 list (no off-by-one in the loop)."""
    csv_path = tmp_path / "centers.csv"
    csv_path.write_text("1.0 2.0 3.0 0.5 1.0\n")
    centers = TrisoManager.load_centers(str(csv_path))
    assert len(centers) == 1


def test_load_centers_empty_file_raises(tmp_path):
    """
    An empty file raises pandas.errors.EmptyDataError (this is pandas'
    actual behavior, not a graceful empty-list return -- confirmed
    locally against real pandas).
    """
    csv_path = tmp_path / "centers.csv"
    csv_path.write_text("")
    with pytest.raises(pds.errors.EmptyDataError):
        TrisoManager.load_centers(str(csv_path))


# ---------------------------------------------------------------------------
# create_lattice
# ---------------------------------------------------------------------------

@pytest.fixture
def triso_universe():
    fuel = openmc.Material(name="fuel")
    fuel.add_nuclide("U235", 1.0, "ao")
    fuel.set_density("g/cm3", 10.5)
    sphere = openmc.Sphere(r=0.5)
    cell = openmc.Cell(fill=fuel, region=-sphere)
    return openmc.Universe(cells=[cell])


@pytest.fixture
def background_material():
    graphite = openmc.Material(name="graphite")
    graphite.add_nuclide("C0", 1.0, "ao")
    graphite.set_density("g/cm3", 1.8)
    return graphite


def test_create_lattice_returns_rect_lattice(triso_universe, background_material):
    """Valid inputs return an openmc.RectLattice with the given pitch and lower_left."""
    radius = 0.5
    pitch = 2.0
    region = _box_region(5.0)
    centers = [(0.0, 0.0, 0.0), (2.0, 0.0, 0.0), (0.0, 2.0, 0.0)]

    lattice = TrisoManager.create_lattice(
        radius, triso_universe, centers, background_material, region, pitch
    )
    lower_left, _ = region.bounding_box
    assert isinstance(lattice, openmc.RectLattice)
    assert tuple(lattice.pitch) == (pitch, pitch, pitch)
    np.testing.assert_allclose(lattice.lower_left, lower_left)


def test_create_lattice_no_particles_dropped(triso_universe, background_material):
    """
    All given centers must fall within the constructed lattice's shape --
    verified via the UserWarning openmc.model.create_triso_lattice emits
    for any particle that falls partially/completely outside the lattice.
    """
    radius = 0.5
    pitch = 2.0
    region = _box_region(5.0)
    centers = [(x, y, z) for x in (-4.0, 0.0, 4.0) for y in (-4.0, 0.0, 4.0) for z in (-4.0, 0.0, 4.0)]

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        TrisoManager.create_lattice(
            radius, triso_universe, centers, background_material, region, pitch
        )
    outside_warnings = [w for w in caught if "outside of the lattice" in str(w.message)]
    assert not outside_warnings


def test_create_lattice_shape_rounding_when_extent_divides_pitch_exactly(
    triso_universe, background_material
):
    """
    Regression/documentation test: when the bounding-box extent divides
    pitch exactly, the lattice shape is one cell larger per axis than the
    minimal ceil(extent/pitch).
    """
    pitch = 2.0
    half_width = 4.0  # extent = 8.0, exactly divisible by pitch=2.0 -> minimal shape would be 4
    region = _box_region(half_width)
    centers = [(0.0, 0.0, 0.0)]

    lattice = TrisoManager.create_lattice(
        0.5, triso_universe, centers, background_material, region, pitch
    )
    minimal_shape = int((2 * half_width) / pitch)  # ceil, exact division -> 4
    actual_shape = np.array(lattice.universes).shape[::-1]  # universes stored (z,y,x)
    assert actual_shape[0] == minimal_shape + 1


def test_create_lattice_empty_centers(triso_universe, background_material):
    """centers=[] still produces a valid lattice (pure background, no TRISO)."""
    region = _box_region(5.0)
    lattice = TrisoManager.create_lattice(
        0.5, triso_universe, [], background_material, region, 2.0
    )
    assert isinstance(lattice, openmc.RectLattice)


def test_create_lattice_non_cubic_region(triso_universe, background_material):
    """A region with different extents per axis gives a correspondingly different shape."""
    pitch = 1.0
    xl = openmc.XPlane(-2.0, boundary_type="vacuum")
    xr = openmc.XPlane(2.0, boundary_type="vacuum")
    yl = openmc.YPlane(-5.0, boundary_type="vacuum")
    yr = openmc.YPlane(5.0, boundary_type="vacuum")
    zl = openmc.ZPlane(-1.0, boundary_type="vacuum")
    zr = openmc.ZPlane(1.0, boundary_type="vacuum")
    region = +xl & -xr & +yl & -yr & +zl & -zr

    lattice = TrisoManager.create_lattice(
        0.3, triso_universe, [(0.0, 0.0, 0.0)], background_material, region, pitch
    )
    shape = np.array(lattice.universes).shape[::-1]  # (x, y, z)
    assert shape[1] > shape[0]  # y extent (10) >> x extent (4)
    assert shape[0] > shape[2]  # x extent (4) > z extent (2)