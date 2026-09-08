.. _generatelattices:

=================
Generate Lattices
=================

The :class:`LatticeManager` class has functions to generate lattices easily. Instead of providing a list of lists of universes, the user provides a string that corresponds to a map of the universe using integers. The user also provides a list of universes or a dictionary where the corresponding integers match the universes used to fill the lattice.

.. table:: Available functions to generate lattices.

    +---------------------------+-------------------------------------------------------------------------------+
    | Function                  | Description                                                                   |
    +===========================+===============================================================================+
    | ``RectLattice2D``         | Create a 2D square lattice from a rectangular universe map.                   |
    +---------------------------+-------------------------------------------------------------------------------+
    | ``RectLattice2DExtruded`` | Create a 3D square lattice by repeating a 2D universe map across a given      |
    |                           | number of axial layers.                                                       |
    +---------------------------+-------------------------------------------------------------------------------+
    | ``HexLattice2D``          | Create a 2D hexagonal lattice from a hexagonal (diamond-shaped) universe map. |
    +---------------------------+-------------------------------------------------------------------------------+

.. note::

    ``HexLattice2D`` expects ``universe_map`` in the same diamond-shaped, whitespace-separated layout that OpenMC itself prints for a hexagonal lattice (i.e. what ``print(a_hex_lattice)`` shows, or the ``<universes>`` text OpenMC writes to a geometry XML file) -- rows of varying length, read top-to-bottom and left-to-right. A map in any other shape or order will silently produce an incorrect lattice.