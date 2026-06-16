# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

__version__ = "1.0.0"

"""
ELSA Initialization Module

ELSA (Engineering Layer for System Analysis) is a comprehensive tool designed to facilitate the creation, management, and analysis of complex nuclear reactor models using the OpenMC simulation framework. ELSA provides a suite of functionalities that extend the capabilities of OpenMC, making it easier for users to define and manipulate geometries, materials, settings, and plots for nuclear simulations.

How ELSA Works
--------------
ELSA works by providing a set of specialized classes and methods that enhance the usability and functionality of OpenMC. These classes and methods are organized into modules, each serving a specific purpose in the modeling and simulation process. Here is an overview of the key components and how they work together:

1. **Material Management (eMaterials.py)**:
   - ELSA extends the OpenMC Material class with the `EMaterial` and `EMaterials` classes, adding support for color attributes and additional methods for handling materials. This allows users to define materials with specific colors and manage collections of materials more efficiently.

2. **Model Management (eModel.py)**:
   - The `EModel` class extends the OpenMC Model class, adding methods for removing redundant surfaces and exporting models to XML. This ensures that the geometries are optimized and free of redundant surfaces, improving simulation accuracy and performance.

3. **Geometry Creation (geometryManager.py)**:
   - The `GeometryManager` class provides static methods for creating OpenMC geometries from universes and regions. This simplifies the process of defining geometries and ensures consistency across different parts of the model.

4. **Model Loading (modelManager.py)**:
   - The `ModelManager` class provides static methods for loading complete OpenMC models and their root universes from XML files. This allows users to easily import and manage complex models from external files.

5. **Plotting (plotManager.py)**:
   - The `PlotManager` class provides static methods for creating various types of 2D plots (e.g., xy, xz, yz) for OpenMC simulations. This enables users to visualize their models and results effectively.

6. **Settings Management (settingManager.py)**:
   - The `SettingsManager` class provides static methods for creating and managing OpenMC simulation settings. This allows users to quickly configure simulation parameters such as the number of particles, batches, and source points.

7. **Submodel Creation (submodel.py)**:
   - ELSA includes classes for creating and managing submodels with different configurations. The `Submodel`, `PeasSubmodel`, and `OnionSubmodel` classes provide methods for defining submodels with homogeneous, concentric, and multiple regions, respectively.

8. **Parametric Tools (parametric.py)**:
   - The `ParametricTools` class provides static methods for creating extruded and revolved regions based on sketches. This allows users to define complex geometries parametrically, enhancing the flexibility and precision of their models.

9. **Sketching and Geometric Operations (sketch.py)**:
   - ELSA includes classes for representing points, vectors, curves, and polygons, and provides methods for performing various geometric operations. The `Sketch` class allows users to create complex regions by defining and manipulating points and curves.

Use of ELSA
-----------
ELSA is primarily used for creating, managing, and analyzing detailed nuclear reactor models in the OpenMC simulation framework. It is designed to assist nuclear engineers, researchers, and analysts in:

- **Defining Complex Geometries**: ELSA simplifies the process of defining complex geometries, including lattices, regions, and submodels, ensuring that the models are accurate and optimized for simulation.
- **Managing Materials**: With ELSA, users can define and manage materials with specific properties and colors, making it easier to organize and visualize the materials used in the reactor model.
- **Configuring Simulations**: ELSA provides tools for quickly configuring simulation settings, including the number of particles, batches, and source points, streamlining the setup process for simulations.
- **Visualizing Models**: The plotting capabilities of ELSA allow users to create 2D plots of their models, aiding in the visualization and analysis of the reactor geometry and simulation results.
- **Performing Parametric Studies**: ELSA enables users to create parametric geometries and perform studies on how different geometric configurations affect the simulation results.

Overall, ELSA enhances the capabilities of OpenMC, making it a powerful tool for advanced nuclear reactor modeling and simulation.

Imports:
    from eMaterials import EMaterial, EMaterials
        EMaterial and EMaterials classes for handling materials with additional color attributes.
    from eModel import EModel
        EModel class that extends openmc.Model with additional functionality for removing redundant surfaces.
    from latticeGenerator import LatticeGenerator
        LatticeGenerator class for generating lattice structures.
    from regionGenerator import RegionGenerator, MultiRegionGenerator
        RegionGenerator and MultiRegionGenerator classes for creating and managing regions within the model.
    from combineRegionGenerator import CombineRegionsGenerator
        CombineRegionsGenerator class for combining regions.
    from transformRegionsGenerator import TransformRegionsGenerator
        TransformRegionsGenerator class for transforming regions.
    from cloneRegionGenerator import CloneRegionsGenerator
        CloneRegionsGenerator class for cloning regions.
    from geometryManager import GeometryManager
        GeometryManager class with static methods for creating geometries from universes and regions.
    from modelManager import ModelManager
        ModelManager class with static methods for loading OpenMC models and root universes from XML files.
    from plotManager import PlotManager
        PlotManager class with static methods for creating various types of 2D plots for OpenMC simulations.
    from settingManager import SettingsManager
        SettingsManager class with static methods for creating and managing OpenMC simulation settings.
    from submodel import Submodel, PeasSubmodel, OnionSubmodel
        Submodel, PeasSubmodel, and OnionSubmodel classes for creating and managing submodels with different configurations.
    from parametric import ParametricTools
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
