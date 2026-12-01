.. _materials:

=========
Materials
=========

ELSA also has the :class:`EMaterial` and :class:`EMaterials` classes, which inherit from :class:`openmc.Material` and :class:`openmc.Materials` respectively. They allow the user to define the material color directly when initializing the materials.

.. code-block:: python

    material = elsa.EMaterial(color=(0,128,255))
    materials = elsa.EMaterials([material])

The colors can then be easily recovered from plots using:

.. code-block:: python

    colors = materials.get_colors()