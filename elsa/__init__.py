# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

__version__ = "1.1.0"

"""
ELSA Initialization Module

ELSA (Engineering Layer for System Analysis) is a comprehensive tool designed to facilitate the creation, management, and analysis of complex nuclear reactor models using the OpenMC simulation framework. ELSA provides a suite of functionalities that extend the capabilities of OpenMC, making it easier for users to define and manipulate geometries, materials, settings, and plots for nuclear simulations.

How ELSA Works
--------------
ELSA works by providing a set of specialized classes and methods that enhance the usability and functionality of OpenMC. These classes and methods are organized into modules, each serving a specific purpose in the modeling and simulation process. Here is an overview of the key components and how they work together:

1. **Energy Groups and Geometry Primitives (energyGroups.py, eGeometry.py)**:
   - `EnergyGroups` provides predefined sets of energy group boundaries used in nuclear physics and radiation transport calculations. `EGeometry` extends `openmc.Geometry` with convenience methods such as retrieving cells by name.

2. **Material Management and Multi-Group Cross Sections (eMaterials.py, eMGXS.py)**:
   - `EMaterial` and `EMaterials` extend `openmc.Material`/`openmc.Materials` with support for color attributes and additional handling methods. `EMGXS` is a dict-based container for reading, tuning, and writing multi-group cross-section (mgxs.h5) data.

3. **Model, Parameters, and State Points (eModel.py, eParameters.py, eStatePoint.py)**:
   - `EModel` extends `openmc.Model` with methods for removing redundant surfaces and exporting to XML. `EParameter`/`EParameters` store and (de)serialize named ELSA parameters to/from XML. `EStatePoint` extends `openmc.StatePoint` with convenience methods for inspecting and extracting tally results.

4. **Region Generation (regionGenerator.py, multiRegionGenerator.py, combineRegionGenerator.py, multiCombineGenerator.py, transformRegionsGenerator.py, multiTransformGenerator.py)**:
   - `RegionGenerator` provides static methods for building common `openmc.Region` shapes (boxes, rods, hexagons, convex hulls, etc.). `MultiRegionGenerator`, `CombineRegionGenerator`, `MultiCombineGenerator`, `TransformRegionGenerator`, and `MultiTransformGenerator` extend this to combine, transform, and batch-apply these operations across single regions or collections of regions.

5. **Geometry, Lattice, and Universe Construction (geometryManager.py, latticeManager.py, universeManager.py)**:
   - `GeometryManager` provides static methods for creating `EGeometry` objects from universes and regions. `LatticeManager` builds rectangular and hexagonal lattices from compact string representations. `UniverseManager` applies geometric transformations (translation, rotation) to universes.

6. **Model Loading and Settings (modelManager.py, settingManager.py)**:
   - `ModelManager` provides static methods for loading complete OpenMC models and their root universes, materials, and parameters from XML files. `SettingsManager` provides static methods for creating and managing OpenMC simulation settings (particles, batches, source, etc.).

7. **Tallies and TRISO Particles (tallyManager.py, trisoManager.py)**:
   - `TallyManager` provides static factory methods for creating `openmc.Tally` objects with common filter configurations (energy, cell, mesh, etc.). `TrisoManager` provides static methods for packing TRISO particle centers and placing them into lattices.

8. **Plotting (plotManager.py)**:
   - `PlotManager` provides static methods for creating `openmc.Plot` instances for the principal coordinate planes (xy, xz, yz).

9. **Submodel Creation (submodel.py)**:
   - `Submodel`, `HomogeneousSubmodel`, `OnionSubmodel`, and `PeasSubmodel` provide methods for defining submodels with homogeneous, concentric, and multiple regions, respectively.

10. **Sketching and Parametric Tools (sketch.py, parametric.py)**:
    - `Sketch` and `Curve` represent points, vectors, curves, and polygons and provide geometric operations for building complex regions. `ParametricTools` provides static methods for creating extruded and revolved regions based on sketches.

Use of ELSA
-----------
ELSA is primarily used for creating, managing, and analyzing detailed nuclear reactor models in the OpenMC simulation framework. It is designed to assist nuclear engineers, researchers, and analysts in:

- **Defining Complex Geometries**: ELSA simplifies the process of defining complex geometries, including lattices, regions, and submodels, ensuring that the models are accurate and optimized for simulation.
- **Managing Materials and Cross Sections**: With ELSA, users can define and manage materials with specific properties and colors, and read/tune/write multi-group cross-section data.
- **Configuring Simulations**: ELSA provides tools for quickly configuring simulation settings, including the number of particles, batches, and source points, streamlining the setup process for simulations.
- **Scoring and Post-Processing**: ELSA's tally factory methods and state-point helpers simplify defining tallies and extracting results after a simulation completes.
- **Visualizing Models**: The plotting capabilities of ELSA allow users to create 2D plots of their models, aiding in the visualization and analysis of the reactor geometry and simulation results.
- **Performing Parametric Studies**: ELSA enables users to create parametric geometries and perform studies on how different geometric configurations affect the simulation results.

Overall, ELSA enhances the capabilities of OpenMC, making it a powerful tool for advanced nuclear reactor modeling and simulation.

Imports:
    from .energyGroups import EnergyGroups
        EnergyGroups class with predefined energy group boundary sets.
    from .eGeometry import EGeometry
        EGeometry class that extends openmc.Geometry with convenience methods (e.g. get by name).
    from .eMaterials import EMaterial, EMaterials
        EMaterial and EMaterials classes for handling materials with additional color attributes.
    from .eMGXS import EMGXS
        EMGXS class for reading, tuning, and writing multi-group cross-section (mgxs.h5) data.
    from .eModel import EModel
        EModel class that extends openmc.Model with additional functionality for removing redundant surfaces.
    from .eParameters import EParameter, EParameters
        EParameter and EParameters classes for storing and (de)serializing named ELSA parameters to/from XML.
    from .eStatePoint import EStatePoint
        EStatePoint class that extends openmc.StatePoint with helper methods for tally analysis.
    from .regionGenerator import RegionGenerator
        RegionGenerator class with static methods for creating common openmc.Region shapes.
    from .multiRegionGenerator import MultiRegionGenerator
        MultiRegionGenerator class for batch-generating collections of regions.
    from .combineRegionGenerator import CombineRegionGenerator
        CombineRegionGenerator class for combining regions.
    from .multiCombineGenerator import MultiCombineGenerator
        MultiCombineGenerator class for combining collections of regions.
    from .transformRegionsGenerator import TransformRegionGenerator
        TransformRegionGenerator class for translating and rotating regions.
    from .multiTransformGenerator import MultiTransformGenerator
        MultiTransformGenerator class for translating and rotating collections of regions.
    from .geometryManager import GeometryManager
        GeometryManager class with static methods for creating EGeometry objects from universes and regions.
    from .latticeManager import LatticeManager
        LatticeManager class with static methods for building rectangular and hexagonal lattices.
    from .modelManager import ModelManager
        ModelManager class with static methods for loading OpenMC models and root universes from XML files.
    from .plotManager import PlotManager
        PlotManager class with static methods for creating various types of 2D plots for OpenMC simulations.
    from .settingManager import SettingsManager
        SettingsManager class with static methods for creating and managing OpenMC simulation settings.
    from .tallyManager import TallyManager
        TallyManager class with static factory methods for creating openmc.Tally objects.
    from .trisoManager import TrisoManager
        TrisoManager class with static methods for packing TRISO particle centers and building TRISO lattices.
    from .universeManager import UniverseManager
        UniverseManager class with static methods for applying geometric transformations to universes.
    from .submodel import Submodel, HomogeneousSubmodel, OnionSubmodel, PeasSubmodel
        Submodel, HomogeneousSubmodel, OnionSubmodel, and PeasSubmodel classes for creating and managing submodels with different configurations.
    from .sketch import Sketch, Curve
        Sketch and Curve classes for representing points, vectors, curves, and polygons to build complex regions.
    from .parametric import ParametricTools
        ParametricTools class with static methods for creating extruded and revolved regions based on sketches.

"""

import openmc

from .energyGroups import EnergyGroups
from .eGeometry import EGeometry
from .eMaterials import EMaterial, EMaterials
from .eMGXS import EMGXS
from .eModel import EModel
from .eParameters import EParameter, EParameters
from .eStatePoint import EStatePoint
from .regionGenerator import RegionGenerator
from .multiRegionGenerator import MultiRegionGenerator
from .combineRegionGenerator import CombineRegionGenerator
from .multiCombineGenerator import MultiCombineGenerator
from .transformRegionsGenerator import TransformRegionGenerator
from .multiTransformGenerator import MultiTransformGenerator
from .geometryManager import GeometryManager
from .latticeManager import LatticeManager
from .modelManager import ModelManager
from .plotManager import PlotManager
from .settingManager import SettingsManager
from .tallyManager import TallyManager
from .trisoManager import TrisoManager
from .universeManager import UniverseManager
from .submodel import Submodel, HomogeneousSubmodel, OnionSubmodel, PeasSubmodel
from .sketch import Sketch, Curve
from .parametric import ParametricTools