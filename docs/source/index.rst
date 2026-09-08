.. ELSA documentation master file, created by
   sphinx-quickstart on Thu Apr  3 09:32:20 2025.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

.. _OpenMC: https://docs.openmc.org/en/

Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

ELSA documentation
==================

The Engineering Layer for System Analysis (ELSA) codebase is designed to facilitate the creation and manipulation of computational models for nuclear simulations using `OpenMC`_. It provides several utility classes and methods to simplify the process of defining regions, materials, and geometries within a nuclear simulation. Key functionalities include generating `OpenMC`_ regions, handling material properties, and providing convenient abstractions for complex geometrical and physical configurations. Additionally, ELSA supports the creation of submodels, allowing users to build modular and reusable components for their simulations. The codebase also includes powerful extrusion and revolution capabilities, enabling the efficient creation of 3D geometries from 2D profiles through linear and rotational transformations.

--------
Contents
--------

.. toctree::
   :maxdepth: 2
   :numbered: 2

   quickref/quickinstall
   quickref/examplesofcapabilities
   quickref/materials
   quickref/generateregions
   quickref/generateuniverse
   quickref/generatelattices
   quickref/settings
   quickref/talliesandstatepoint
   quickref/plotgeneration
   quickref/emgxs
   quickref/trisomanager
   reference/index
