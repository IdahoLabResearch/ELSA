.. _generateregions:

================
Generate Regions
================

ELSA has two modules for region generation: :class:`RegionGenerator` and :class:`MultiRegionGenerator`. They allow the user to quickly generate regions without worrying about defining surfaces. With ELSA tools, there are many different ways of creating the same volume. The user can also use :class:`CombineRegionGenerator`, :class:`TransformRegionGenerator`, and :class:`ParametricTools` to modify and create more elaborate regions.

---------------------------
Generate a Primitive Region
---------------------------

The class :class:`RegionGenerator` has many static methods to generate single regions and world regions.

Regular Regions
---------------

.. table:: Available functions to generate single regions.

    +----------------------+----------------------------------------------------------------------------------+
    | Function             | Description                                                                      |
    +======================+==================================================================================+
    | ``XRectangle``       | A rectangular region infinitely extruded along the X-axis.                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YRectangle``       | A rectangular region infinitely extruded along the Y-axis.                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZRectangle``       | A rectangular region infinitely extruded along the Z-axis.                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``Box``              | A rectangular cuboid region.                                                     |
    +----------------------+----------------------------------------------------------------------------------+
    | ``BoxParametric``    | A rectangular cuboid region centered at a given origin, defined by its side      |
    |                      | lengths.                                                                         |
    +----------------------+----------------------------------------------------------------------------------+
    | ``OptionalBox``      | A rectangular cuboid region with optional bounds, allowing the region to extend  |
    |                      | to infinity in any direction where boundaries are not specified.                 |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XLayer``           | A region located between two X-planes.                                           |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YLayer``           | A region located between two Y-planes.                                           |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZLayer``           | A region located between two Z-planes.                                           |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XRod``             | A cylinder segment parallel to the X-axis.                                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YRod``             | A cylinder segment parallel to the Y-axis.                                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZRod``             | A cylinder segment parallel to the Z-axis.                                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XRodParametric``   | A cylinder segment parallel to the X-axis, centered at a given origin, defined   |
    |                      | by its length.                                                                   |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YRodParametric``   | A cylinder segment parallel to the Y-axis, centered at a given origin, defined   |
    |                      | by its length.                                                                   |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZRodParametric``   | A cylinder segment parallel to the Z-axis, centered at a given origin, defined   |
    |                      | by its length.                                                                   |
    +----------------------+----------------------------------------------------------------------------------+
    | ``Rod``              | A cylinder segment parallel to a given axis (similar to RCC in MCNP).            |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XRodHollow``       | A hollow cylinder segment parallel to the X-axis.                                |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YRodHollow``       | A hollow cylinder segment parallel to the Y-axis.                                |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZRodHollow``       | A hollow cylinder segment parallel to the Z-axis.                                |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XStitchedRods``    | A collection of juxtaposed cylinder segments parallel to the X-axis.             |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YStitchedRods``    | A collection of juxtaposed cylinder segments parallel to the Y-axis.             |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZStitchedRods``    | A collection of juxtaposed cylinder segments parallel to the Z-axis.             |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XTruncatedCone``   | A cone segment parallel to the X-axis.                                           |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YTruncatedCone``   | A cone segment parallel to the Y-axis.                                           |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZTruncatedCone``   | A cone segment parallel to the Z-axis.                                           |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XHexagon``         | A hexagonal region with planes parallel to Y-planes, parallel to the X-axis.     |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YHexagon``         | A hexagonal region with planes parallel to X-planes, parallel to the Y-axis.     |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZHexagon``         | A hexagonal region with planes parallel to X-planes, parallel to the Z-axis.     |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XHexagonExtruded`` | A hexagonal segment with planes parallel to Y-planes, parallel to the X-axis.    |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YHexagonExtruded`` | A hexagonal segment with planes parallel to X-planes, parallel to the Y-axis.    |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZHexagonExtruded`` | A hexagonal segment with planes parallel to X-planes, parallel to the Z-axis.    |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XOctagon``         | An octagonal region parallel to the X-axis.                                      |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YOctagon``         | An octagonal region parallel to the Y-axis.                                      |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZOctagon``         | An octagonal region parallel to the Z-axis.                                      |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XOctagonExtruded`` | An octagonal segment parallel to the X-axis.                                     |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YOctagonExtruded`` | An octagonal segment parallel to the Y-axis.                                     |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZOctagonExtruded`` | An octagonal segment parallel to the Z-axis.                                     |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ConvexHull``       | The region generated by the convex hull wrapping a set of points.                |
    +----------------------+----------------------------------------------------------------------------------+

World Regions
-------------

:class:`RegionGenerator` also has methods to quickly generate the most common regions used to generate geometry boundary conditions.

.. table:: Available functions to generate world regions.

    +----------------------+----------------------------------------------------------------------------------+
    | Function             | Description                                                                      |
    +======================+==================================================================================+
    | ``WorldBox``         | A ``Box`` region with a given boundary condition.                                |
    +----------------------+----------------------------------------------------------------------------------+
    | ``WorldSphere``      | A spherical region with a given boundary condition.                              |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XWorldCan``        | An ``XRod`` region with a given boundary condition.                              |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YWorldCan``        | A ``YRod`` region with a given boundary condition.                               |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZWorldCan``        | A ``ZRod`` region with a given boundary condition.                               |
    +----------------------+----------------------------------------------------------------------------------+

-------------------------
Generate Multiple Regions
-------------------------

The class :class:`MultiRegionGenerator` wraps most surfaces and functions from :class:`RegionGenerator` to generate a list of regions. This is useful for quickly generating multiple regions with similar properties. The class :class:`MultiRegionGenerator` takes inputs that are either of ``float`` or ``list[float]`` types.

OpenMC Surfaces Based Regions
-----------------------------

.. table:: Regions wrapped from OpenMC Surfaces.

    +----------------------+----------------------------------------------------------------------------------+
    | Function             | Description                                                                      |
    +======================+==================================================================================+
    | ``Spheres``          |  Generate a list of regions derived from the ``openmc.Sphere`` surface.          |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XCylinders``       |  Generate a list of regions derived from the ``openmc.XCylinder`` surface.       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YCylinders``       |  Generate a list of regions derived from the ``openmc.YCylinder`` surface.       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZCylinders``       |  Generate a list of regions derived from the ``openmc.ZCylinder`` surface.       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XCones``           |  Generate a list of regions derived from the ``openmc.XCone`` surface.           |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YCones``           |  Generate a list of regions derived from the ``openmc.YCone`` surface.           |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZCones``           |  Generate a list of regions derived from the ``openmc.ZCone`` surface.           |
    +----------------------+----------------------------------------------------------------------------------+

Region Generator Based Regions
------------------------------

.. table:: Regions wrapped from ELSA Region Generator.

    +----------------------+----------------------------------------------------------------------------------+
    | Function             | Description                                                                      |
    +======================+==================================================================================+
    | ``XRectangles``      | Generate a list of ``XRectangle`` regions.                                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YRectangles``      | Generate a list of ``YRectangle`` regions.                                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZRectangles``      | Generate a list of ``ZRectangle`` regions.                                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``Boxes``            | Generate a list of ``Box`` regions.                                              |
    +----------------------+----------------------------------------------------------------------------------+
    | ``OptionalBoxes``    | Generate a list of ``OptionalBox`` regions.                                      |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XLayers``          | Generate a list of ``XLayer`` regions.                                           |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YLayers``          | Generate a list of ``YLayer`` regions.                                           |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZLayers``          | Generate a list of ``ZLayer`` regions.                                           |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XRods``            | Generate a list of ``XRod`` regions.                                             |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YRods``            | Generate a list of ``YRod`` regions.                                             |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZRods``            | Generate a list of ``ZRod`` regions.                                             |
    +----------------------+----------------------------------------------------------------------------------+
    | ``Rods``             | Generate a list of ``Rod`` regions.                                              |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XRodsHollow``      | Generate a list of ``XRodHollow`` regions.                                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YRodsHollow``      | Generate a list of ``YRodHollow`` regions.                                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZRodsHollow``      | Generate a list of ``ZRodHollow`` regions.                                       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XTruncatedCones``  | Generate a list of ``XTruncatedCone`` regions.                                   |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YTruncatedCones``  | Generate a list of ``YTruncatedCone`` regions.                                   |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZTruncatedCones``  | Generate a list of ``ZTruncatedCone`` regions.                                   |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XHexagons``        | Generate a list of ``XHexagon`` regions.                                         |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YHexagons``        | Generate a list of ``YHexagon`` regions.                                         |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZHexagons``        | Generate a list of ``ZHexagon`` regions.                                         |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XHexagonsExtruded``| Generate a list of ``XHexagonExtruded`` regions.                                 |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YHexagonsExtruded``| Generate a list of ``YHexagonExtruded`` regions.                                 |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZHexagonsExtruded``| Generate a list of ``ZHexagonExtruded`` regions.                                 |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XOctagons``        | Generate a list of ``XOctagon`` regions.                                         |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YOctagons``        | Generate a list of ``YOctagon`` regions.                                         |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZOctagons``        | Generate a list of ``ZOctagon`` regions.                                         |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XOctagonsExtruded``| Generate a list of ``XOctagonExtruded`` regions.                                 |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YOctagonsExtruded``| Generate a list of ``YOctagonExtruded`` regions.                                 |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZOctagonsExtruded``| Generate a list of ``ZOctagonExtruded`` regions.                                 |
    +----------------------+----------------------------------------------------------------------------------+

Dividing Space into Layers
--------------------------

.. table:: Other Multi Region Generator functions.

    +----------------------+----------------------------------------------------------------------------------+
    | Function             | Description                                                                      |
    +======================+==================================================================================+
    | ``XSlices``          | Generate a list of all regions located before, after, and between each pair of   |
    |                      | X-planes defined by the slice list.                                              |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YSlices``          | Generate a list of all regions located before, after, and between each pair of   |
    |                      | Y-planes defined by the slice list.                                              |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZSlices``          | Generate a list of all regions located before, after, and between each pair of   |
    |                      | Z-planes defined by the slice list.                                              |
    +----------------------+----------------------------------------------------------------------------------+

-------------------------
Combine Primitive Regions
-------------------------

Natively, OpenMC only accepts ``Union`` or ``Intersection`` operations to combine ``Region`` objects. ELSA provides functions to perform intuitive primitive combinations in the :class:`CombineRegionGenerator` class. These functions take some regions as input (either directly as arguments or as a list) and output a ``Region`` object.

.. table:: Functions to combine regions.

    +----------------------+----------------------------------------------------------------------------------+
    | Function             | Description                                                                      |
    +======================+==================================================================================+
    | ``Add``              | Add a region to a base region.                                                   |
    +----------------------+----------------------------------------------------------------------------------+
    | ``Remove``           | Remove a region from a base region.                                              |
    +----------------------+----------------------------------------------------------------------------------+
    | ``Merge``            | Merge a list of regions together.                                                |
    +----------------------+----------------------------------------------------------------------------------+
    | ``AddMerge``         | Merge a list of regions together, then add them to a base region.                |
    +----------------------+----------------------------------------------------------------------------------+
    | ``RemoveMerge``      | Merge a list of regions together, then remove them from a base region.           |
    +----------------------+----------------------------------------------------------------------------------+

It's possible to generate multiple combined regions with the :class:`MultiCombineGenerator` class. The same logic applies as for :class:`MultiRegionGenerator`.

---------------------------
Transform Primitive Regions
---------------------------

It is already possible to rotate and translate regions with OpenMC. However, some transformations are not straightforward for the user, especially rotations. ELSA has a set of :class:`TransformRegionGenerator` functions to create transformed regions based on rotations and translations.

.. table:: Functions to transform regions.

    +----------------------+----------------------------------------------------------------------------------+
    | Function             | Description                                                                      |
    +======================+==================================================================================+
    | ``Translate``        | Translate a region by applying a given vector.                                   |
    +----------------------+----------------------------------------------------------------------------------+
    | ``AxisRotate``       | Rotate a region by a given angle counterclockwise around a given axis defined by |
    |                      | a vector and an origin.                                                          |
    +----------------------+----------------------------------------------------------------------------------+

It's possible to generate multiple transformed regions with the :class:`MultiTransformGenerator` class. The same logic applies as for :class:`MultiRegionGenerator`.

---------------------
Parametric Generation
---------------------

ELSA allows the generation of extruded and revolved 2D sketches, similar to what a user would do with CAD software. With this tool, the user can create polygons, extrude them, or revolve them. Circular curves can be added to these polygons, making parametric generation a powerful tool.

Sketch Creation
---------------

The generation of parametric regions is based on sketches. The process behind the creation of a sketch is as follows:

#. Define a polygon. The coordinates are ``(x,y)`` for an extrusion and ``(r,z)`` for a revolution. In the case of a revolution, values of ``r`` must be positive, and the first and last radius must be equal to zero.
#. Add curves to the polygon lines. There are different ways to define a curve (with a radius, a third point, or tangency).

.. note::

    Holes cannot be created natively with parametric regions. The user must create the hole region and use the :class:`CombineRegionGenerator` class to create a hole.

.. caution::

    Some instabilities have been observed when a curve is revolved and should create a sphere, but instead creates a torus. In cases where the center of the curve is on the axis of revolution, it is recommended to use the option ``force_sphere``, which will place the curve center on the axis of revolution.

.. caution::

    To generate an extruded or revolved region, the polygon of the sketch undergoes a triangulation process. Having three points aligned in a sketch is not recommended, even if a curve is present. In that case, it is recommended to split the curve into two curves to avoid point alignment.

Parametric Functions
--------------------

ELSA has several functions to generate regions from sketches using the :class:`ParametricTools` class. These functions take a ``Sketch`` object as input.

.. table:: Functions to generate parametric regions.

    +----------------------+----------------------------------------------------------------------------------+
    | Function             | Description                                                                      |
    +======================+==================================================================================+
    | ``XExtrudedRegion``  | Extrude a Sketch along the X axis. The sketch is applied on the OYZ Plane.       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YExtrudedRegion``  | Extrude a Sketch along the Y axis. The sketch is applied on the OXZ Plane.       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZExtrudedRegion``  | Extrude a Sketch along the Z axis. The sketch is applied on the OXY Plane.       |
    +----------------------+----------------------------------------------------------------------------------+
    | ``XRevolvedRegion``  | Revolve a Sketch around the X axis. The sketch is applied on the OYZ Plane.      |
    +----------------------+----------------------------------------------------------------------------------+
    | ``YRevolvedRegion``  | Revolve a Sketch around the Y axis. The sketch is applied on the OXZ Plane.      |
    +----------------------+----------------------------------------------------------------------------------+
    | ``ZRevolvedRegion``  | Revolve a Sketch around the Z axis. The sketch is applied on the OXY Plane.      |
    +----------------------+----------------------------------------------------------------------------------+
    | ``SweepingCircle``   | Sweep a circle of specified radius along a given series of points.               |
    +----------------------+----------------------------------------------------------------------------------+

Example 1: A Mouse
------------------

First, the polygon must be defined. It doesn't look like a mouse yet.

.. code-block:: python

    # Mouse Region definition
    rCoord = [+0.0, +1.7, +1.0, +0.0]
    yCoord = [-2.0, +1.0, +1.7, +2.0]
    sketch = elsa.Sketch(list(zip(rCoord, yCoord)))
    rgMouse = elsa.ParametricTools.ZRevolvedRegion(sketch)

.. figure:: ../_images/mouse1.png
   :align: center
   :figclass: align-center
   :scale: 40%

   A mouse --- step 1.

Next, the face of the mouse is created by adding curves. We want the center of the circles inside the sketch and perform addition operations.

.. code-block:: python

    # Mouse Region definition
    rCoord = [+0.0, +1.7, +1.0, +0.0]
    yCoord = [-2.0, +1.0, +1.7, +2.0]
    sketch = elsa.Sketch(list(zip(rCoord, yCoord)))
    sketch.add_curve(pt0=(+0.0,-2.0), pt1=(+1.7,+1.0), r=2., center_side="IN", operation="ADD")
    sketch.add_curve(pt0=(+0.0,+2.0), pt1=(+1.0,+1.7), r=2., center_side="IN", operation="ADD")
    rgMouse = elsa.ParametricTools.ZRevolvedRegion(sketch)

.. figure:: ../_images/mouse2.png
   :align: center
   :figclass: align-center
   :scale: 40%

   A mouse --- step 2.

Finally, the ears are added. We want the center of the circles outside the sketch and perform addition operations.

.. code-block:: python

    # Mouse Region definition
    rCoord = [+0.0, +1.7, +1.0, +0.0]
    yCoord = [-2.0, +1.0, +1.7, +2.0]
    sketch = elsa.Sketch(list(zip(rCoord, yCoord)))
    sketch.add_curve(pt0=(+0.0,-2.0), pt1=(+1.7,+1.0), r=2., center_side="IN", operation="ADD")
    sketch.add_curve(pt0=(+0.0,+2.0), pt1=(+1.0,+1.7), r=2., center_side="IN", operation="ADD")
    sketch.add_curve(pt0=(+1.7,+1.0), pt1=(+1.0,+1.7), r=1.5, center_side="OUT", operation="ADD")
    rgMouse = elsa.ParametricTools.ZRevolvedRegion(sketch)

.. figure:: ../_images/mouse3.png
   :align: center
   :figclass: align-center
   :scale: 40%

   A mouse --- step 3.

Example 2: A Clover
-------------------

The first step is the least intuitive: create a base polygon for curves to be added.

.. code-block:: python

    # Clover Region definition
    xCoord = [+0.0, +0.0, +0.8, +0.8, +2.1, +1.9, +1.1, +1.0, +1.0, +1.8, +0.9, +0.1]
    yCoord = [+1.0, +1.1, +1.9, +2.1, +0.8, +0.8, +0.0, +0.0, +0.1, +0.9, +1.8, +1.0]
    sketch = elsa.Sketch(list(zip(xCoord, yCoord)))
    rgClover = elsa.ParametricTools.ZExtrudedRegion(sketch)

.. figure:: ../_images/clover1.png
   :align: center
   :figclass: align-center
   :scale: 40%

   A clover --- step 1.

The second step involves creating curves that add material. Tangency makes more sense to define curves.

.. code-block:: python

    # Clover Region definition
    xCoord = [+0.0, +0.0, +0.8, +0.8, +2.1, +1.9, +1.1, +1.0, +1.0, +1.8, +0.9, +0.1]
    yCoord = [+1.0, +1.1, +1.9, +2.1, +0.8, +0.8, +0.0, +0.0, +0.1, +0.9, +1.8, +1.0]
    sketch = elsa.Sketch(list(zip(xCoord, yCoord)))
    sketch.add_curve(pt0=(0.9,1.8),pt1=(0.1,1.0),tangent_to=(0.1,1.0), tangent_direction=(1.0,0), operation="ADD")
    sketch.add_curve(pt0=(1.8,0.9),pt1=(1.0,0.1),tangent_to=(1.0,0.1), tangent_direction=(0,1.0), operation="ADD")
    sketch.add_curve(pt0=(0.8,2.1),pt1=(2.1,0.8),tangent_to=(0.8,2.1), tangent_direction=(0,1.0), operation="ADD")
    rgClover = elsa.ParametricTools.ZExtrudedRegion(sketch)

.. figure:: ../_images/clover2.png
   :align: center
   :figclass: align-center
   :scale: 40%

   A clover --- step 2.

The second step involves creating curves that remove matter. A leaf has been generated.

.. code-block:: python

    # Clover Region definition
    xCoord = [+0.0, +0.0, +0.8, +0.8, +2.1, +1.9, +1.1, +1.0, +1.0, +1.8, +0.9, +0.1]
    yCoord = [+1.0, +1.1, +1.9, +2.1, +0.8, +0.8, +0.0, +0.0, +0.1, +0.9, +1.8, +1.0]
    sketch = elsa.Sketch(list(zip(xCoord, yCoord)))
    sketch.add_curve(pt0=(0.9,1.8),pt1=(0.1,1.0),tangent_to=(0.1,1.0), tangent_direction=(1.0,0), operation="ADD")
    sketch.add_curve(pt0=(1.8,0.9),pt1=(1.0,0.1),tangent_to=(1.0,0.1), tangent_direction=(0,1.0), operation="ADD")
    sketch.add_curve(pt0=(0.8,2.1),pt1=(2.1,0.8),tangent_to=(0.8,2.1), tangent_direction=(0,1.0), operation="ADD")
    sketch.add_curve(pt0=(0.8,1.9),pt1=(0.0,1.1),tangent_to=(0.0,1.1), tangent_direction=(1.0,0), operation="SUBTRACT")
    sketch.add_curve(pt0=(1.9,0.8),pt1=(1.1,0.0),tangent_to=(1.1,0.0), tangent_direction=(0,1.0), operation="SUBTRACT")
    sketch.add_curve(pt0=(0.9,1.8),pt1=(1.8,0.9),tangent_to=(0.9,1.8), tangent_direction=(0,1.0), operation="SUBTRACT")
    rgClover = elsa.ParametricTools.ZExtrudedRegion(sketch)

.. figure:: ../_images/clover3.png
   :align: center
   :figclass: align-center
   :scale: 40%

   A clover --- step 3.

For the last step, we use some functions from the :class:`CombineRegionGenerator` and :class:`TransformRegionGenerator` classes to obtain the full clover.

.. code-block:: python

    # Clover Region definition
    xCoord = [+0.0, +0.0, +0.8, +0.8, +2.1, +1.9, +1.1, +1.0, +1.0, +1.8, +0.9, +0.1]
    yCoord = [+1.0, +1.1, +1.9, +2.1, +0.8, +0.8, +0.0, +0.0, +0.1, +0.9, +1.8, +1.0]
    sketch = elsa.Sketch(list(zip(xCoord, yCoord)))
    sketch.add_curve(pt0=(0.9,1.8),pt1=(0.1,1.0),tangent_to=(0.1,1.0), tangent_direction=(1.0,0), operation="ADD")
    sketch.add_curve(pt0=(1.8,0.9),pt1=(1.0,0.1),tangent_to=(1.0,0.1), tangent_direction=(0,1.0), operation="ADD")
    sketch.add_curve(pt0=(0.8,2.1),pt1=(2.1,0.8),tangent_to=(0.8,2.1), tangent_direction=(0,1.0), operation="ADD")
    sketch.add_curve(pt0=(0.8,1.9),pt1=(0.0,1.1),tangent_to=(0.0,1.1), tangent_direction=(1.0,0), operation="SUBSTRACT")
    sketch.add_curve(pt0=(1.9,0.8),pt1=(1.1,0.0),tangent_to=(1.1,0.0), tangent_direction=(0,1.0), operation="SUBSTRACT")
    sketch.add_curve(pt0=(0.9,1.8),pt1=(1.8,0.9),tangent_to=(0.9,1.8), tangent_direction=(0,1.0), operation="SUBSTRACT")
    rgClover = elsa.ParametricTools.ZExtrudedRegion(sketch)
    rgsClover = elsa.MultiTransformGenerator.AxisRotates(rgClover, [0., 90., 180., 270.])
    rgClover = elsa.CombineRegionGenerator.Merge(rgsClover)

.. figure:: ../_images/clover4.png
   :align: center
   :figclass: align-center
   :scale: 40%

   A clover --- step 4.