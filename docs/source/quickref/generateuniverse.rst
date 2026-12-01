.. _generateuniverse:

================
Create Universes
================

This chapter deals with the creation and modification of universes. A quick and easy way to create a universe is to use the :class:`Submodel`. Universes can also be transformed easily with functions from the :class:`UniverseManager` class. Universes can be loaded from other ``.xml`` files with functions from the :class:`ModelManager` class.

---------
Submodels
---------

A ``submodel`` object is an object that creates a universe based on a set of rules, regions, and fills. The process to generate regions with ELSA is presented in :ref:` Generate Regions<generateregions>`. Fills can be materials, other universes, lattices, and even other submodels. For each submodel, it is possible to set names and IDs. The user can also deactivate the automatic creation of the submodel universe by setting ``build_universe`` to ``False``. Submodels with different rules are presented below.

Homogeneous Submodel
--------------------

The goal of a homogeneous submodel is to create a universe filled with what has been provided as an input. This submodel is an easy way to quickly generate a universe uniformly filled with a material such as air.

.. code-block:: python

    air_submodel = HomogeneousSubmodel(fill=air)
    air_universe = air_submodel.universe

Onion Submodel
--------------

The goal of an onion submodel is to create a universe where each successive region is contained within the previous one, like the successive shells of an onion. The submodel takes as input a list of regions. The ``i`` element of the region list must be contained within the ``i+1`` element. A list of fills must also be provided. The ``i`` element fills the region defined by the inner ``i`` region and the outer ``i-1`` region, if it exists. There should be an extra element compared to the region list, which fills the outer volume of the last region.
If the user doesn't want the outer cell, they can deactivate it by setting ``no_outer_cell`` to ``True``.
As an example, the shells of a TRISO particle can be easily generated with an onion submodel.

.. code-block:: python

    fills = [uo2, buffer, ipyc, sic, opyc, graphite]
    regions = elsa.MultiRegionGenerator.Spheres(r=[0.025,0.034,0.038,0.0415,0.0455])
    triso_submodel = elsa.OnionSubmodel(fills=fills, regions=regions)

Peas Submodel
-------------

The goal of a peas submodel is to create a universe where regions don't overlap with each other, like peas in their pods. The submodel takes as input a list of fills and regions. These regions shouldn't overlap. The ``i`` element of the region list is filled with the ``i`` element of the fill list. A ``main_fill`` must also be provided for filling everything outside the regions. An optional main region can also be provided.
As an example, a set of holes can easily be modeled using a peas submodel.

.. code-block:: python

    fills = [air]*3
    regions = [rgHole1, rgHole2, rgHole3]
    vessel_with_holes_submodel = elsa.PeasSubmodel(fills=fills, regions=regions, main_fill=vessel_submodel.universe)

-------------------
Transform Universes
-------------------

It is possible to create translated and rotated versions of universes using functions from the :class:`UniverseManager` class.

.. table:: Available functions to transform universes.

    +----------------------+----------------------------------------------------------------------------------+
    | Function             | Description                                                                      |
    +======================+==================================================================================+
    | ``translate``        | Translate the universe from a given vector.                                      |
    +----------------------+----------------------------------------------------------------------------------+
    | ``rotate``           | Rotate the universe based on the 3 angles provided.                              |
    +----------------------+----------------------------------------------------------------------------------+
    | ``axis_rotate``      | Rotate a universe by a given angle counterclockwise around a given axis defined  |
    |                      | by a vector and an origin.                                                       |
    +----------------------+----------------------------------------------------------------------------------+

------------------------
Load External Geometries
------------------------

ELSA allows for the automatic importation of geometries and root universes from other ``.xml`` files using functions from the :class:`ModelManager` class. This allows for an easy splitting of OpenMC model files. Each function returns a universe or a geometry, alongside materials and parameters found in the file.

.. table:: Available functions to load universes and geometries.

    +----------------------+----------------------------------------------------------------------------------+
    | Function             | Description                                                                      |
    +======================+==================================================================================+
    | ``load_root``        | Load the root universe from the given ``.xml`` file.                             |
    +----------------------+----------------------------------------------------------------------------------+
    | ``load_model``       | Load the geometry from the given ``.xml`` file.                                  |
    +----------------------+----------------------------------------------------------------------------------+
    | ``load_roots``       | Load the root universes from the given ``.xml`` file list.                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``load_models``      | Load the geometries from the given ``.xml`` file list.                           |
    +----------------------+----------------------------------------------------------------------------------+