.. _talliesandstatepoint:

=======================
Tallies and State Point
=======================

ELSA has functions to generate the most common tallies in the :class:`TallyManager` class. ELSA also has the :class:`EStatePoint` class, which inherits from :class:`openmc.StatePoint`.

--------------
Create Tallies
--------------

The :class:`TallyManager` has functions to quickly create tallies that are designed to be easily recovered with the :class:`EStatePoint` class.

.. table:: Available functions to create plots.

    +---------------------------------+----------------------------------------------------------------------------------+
    | Function                        | Description                                                                      |
    +=================================+==================================================================================+
    | ``CustomFiltersTally``          | Create a tally with a custom list of filters.                                    |
    +---------------------------------+----------------------------------------------------------------------------------+
    | ``EnergyTally``                 | Create a tally with an energy filter based on provided energy groups.            |
    +---------------------------------+----------------------------------------------------------------------------------+
    | ``CellTally``                   | Create a tally with a cell filter based on a provided cell.                      |
    +---------------------------------+----------------------------------------------------------------------------------+
    | ``EnergyAndCellTally``          | Create a tally with a cell and energy filter based on a provided cell.           |
    +---------------------------------+----------------------------------------------------------------------------------+
    | ``RectilinearMeshTally``        | Create a tally with a rectilinear mesh filter based on provided inputs.          |
    +---------------------------------+----------------------------------------------------------------------------------+
    | ``RegularRectilinearMeshTally`` | Create a tally with a regular mesh filter based on provided inputs.              |
    +---------------------------------+----------------------------------------------------------------------------------+
    | ``CylindricalMeshTally``        | Create a tally with a cylindrical mesh filter based on provided inputs.          |
    +---------------------------------+----------------------------------------------------------------------------------+

.. note::

    If the user defined the geometry using the :class:`EGeometry` class, they can use the ``get`` method to get a cell based on its name.

---------------
Recover Tallies
---------------

Tallies can be easily recovered using the :class:`EStatePoint` class.

.. code-block:: python

    sp = elsa.EStatePoint(path)

The :class:`EStatePoint` class has methods to recover specific tallies, namely ``get_energy_values`` for energy tallies and ``get_mesh_values`` for mesh tallies.

``get_energy_values`` returns a dictionary with ``filters``, ``energies``, ``mean``, and ``std. dev.`` as keys. The value associated with ``energies`` is the energy grid used. Values associated with ``mean`` and ``std. dev.`` are one-dimensional arrays.

``get_mesh_values`` returns a dictionary with ``filters``, ``mean``, and ``std. dev.`` as keys. Values associated with ``mean`` and ``std. dev.`` are three-dimensional arrays.