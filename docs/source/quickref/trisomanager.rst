.. _trisomanager:

===============
TRISO Particles
===============

ELSA has the :class:`TrisoManager` class for packing TRISO particle centers within a region and placing the resulting particles into a lattice for efficient tracking. This complements the shell geometry of a single TRISO particle, which can be built with an :class:`OnionSubmodel` (see :ref:`Create Universes<generateuniverse>`): :class:`OnionSubmodel` defines the layered universe of one particle, while :class:`TrisoManager` distributes many copies of it through space.

-------------------
Pack Sphere Centers
-------------------

The ``create_centers`` function randomly packs non-overlapping sphere centers within a region, using ``openmc.model.pack_spheres``.

.. code-block:: python

    centers = elsa.TrisoManager.create_centers(radius=0.02, region=rgCompact, packing_fraction=0.30)

If ``path`` is provided, the centers are also written to a space-separated CSV file (alongside the particle radius and a ``cell_id``), so they can be reused across runs without repeating the packing calculation. When ``path`` is set, ``cell_id`` must be provided as well.

.. code-block:: python

    centers = elsa.TrisoManager.create_centers(
        radius=0.02, region=rgCompact, packing_fraction=0.30,
        path="centers.csv", cell_id=compact_cell.id,
    )

The centers can later be reloaded with ``load_centers``, without needing to run the packing algorithm again:

.. code-block:: python

    centers = elsa.TrisoManager.load_centers("centers.csv")

.. note::

    Any additional keyword arguments (e.g. ``seed``, ``num_spheres``, ``initial_pf``) are forwarded directly to ``openmc.model.pack_spheres``.

---------------
Build a Lattice
---------------

Once the particle centers are known, ``create_lattice`` places a TRISO particle universe at each center and returns an ``openmc.RectLattice`` covering a given region, filled with a background material, universe, or lattice everywhere outside of a particle.

.. code-block:: python

    triso_universe = elsa.OnionSubmodel(fills, regions, "TRISO particle").universe

    lattice = elsa.TrisoManager.create_lattice(
        radius=0.02,
        universe=triso_universe,
        centers=centers,
        background=graphite,
        region=rgCompact,
        pitch=0.05,
    )

.. note::

    The lattice's shape (number of cells per axis) is derived from ``region``'s bounding box and ``pitch``, rounded up so the lattice fully covers the bounding box. When the bounding box extent divides ``pitch`` exactly, the lattice may extend by up to one extra ``pitch`` per axis beyond the bounding box; this is harmless since the enclosing cell's own region still constrains the visible geometry.