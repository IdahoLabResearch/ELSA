.. _generatelattices:

=================
Generate Lattices
=================

The :class:`LatticeManager` class has functions to generate lattices easily. Instead of providing a list of lists of universes, the user provides a string that corresponds to a map of the universe using integers. The user also provides a list of universes or a dictionary where the corresponding integers match the universes used to fill the lattice.

For now, only the ``RectLattice2D`` function is available. It allows the creation of a 2D square lattice.