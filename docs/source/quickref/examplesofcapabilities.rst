.. _examplesofcapabilities:

=====================
Capabilities Examples
=====================

ELSA offers a variety of powerful tools designed to expedite the creation of OpenMC scripts. To demonstrate these capabilities, several examples are provided and can be found in the `examples` folder.
A complete model can be founder under the `models/simple_model/` folder.

------
Godiva
------

With ELSA, users no longer need to manage surfaces or cells. Instead, they work exclusively with universes and regions. To construct universes, they utilize submodels:

.. code-block:: python

    rgWorld = elsa.RegionGenerator.WorldSphere(r=8.7407, boundary_type="vacuum")
    submodel = elsa.HomogeneousSubmodel(fuel)
    geometry = elsa.GeometryManager.from_universe_and_region(submodel.universe, rgWorld)

----------
Triso Fuel
----------

Triso fuels consist of successive layers of materials. In OpenMC, users typically need to define at least five spheres and six cells to create a model. Without experience, the regions defined may not fully cover the required space. With ELSA, a Triso model can be defined with just a few lines of code, minimizing the risk of error as long as regions do not overlap:

.. figure:: ../_images/triso.png
   :align: center
   :figclass: align-center
   :scale: 40%

   Triso fuel.

.. code-block:: python

    # OnionSubmodel
    fills = [uo2, buffer, ipyc, sic, opyc, graphite]
    regions = elsa.MultiRegionGenerator.Spheres(r=[0.025,0.034,0.038,0.0415,0.0455])
    submodel = elsa.OnionSubmodel(fills, regions, "TRISO particle")

    # Geometry
    rgWorld = elsa.RegionGenerator.WorldSphere(r=0.128815, boundary_type="reflective")
    geometry = elsa.GeometryManager.from_universe_and_region(submodel.universe, rgWorld)

--------
Ethereum
--------

Some geometries can be very challenging to model. One solution is to use CAD files and DAGMC, but this approach causes users to lose access to the quantities defining the geometry. ELSA addresses this issue by enabling users to create complex geometries. For example, the Ethereum volume is a complex shape with 14 planes and concavities. Creating such a geometry in OpenMC would require calculating normal vectors or redundantly providing three points for each plane, with the risk of errors in plane orientation. With ELSA, users can create two convex hulls by providing a list of points and extrude a region to subtract from the lower part of the volume.

.. _fig-halfspace:

.. figure:: ../_images/ethereum.png
   :align: center
   :figclass: align-center

   XZ and YZ views of the Ethereum volume.

.. code-block:: python

    # Upper Part of the Ethereum Volume
    xCoord = [-1.5, +0.0, +1.5, +0.0, +0.0,  +0.0, ]
    yCoord = [+0.0, +0.0, +0.0, +0.0, +0.86, -0.86,]
    zCoord = [-0.5, +1.5, -0.5, -1.5, -0.24, -0.24,]
    rgEtherUp = elsa.RegionGenerator.ConvexHull(xCoord, yCoord, zCoord)

    # Lower Part of the Ethereum Volume
    xCoord = [-1.5, +0.0, +1.5, +0.0, +0.0]
    yCoord = [+0.0, -0.5, +0.0, +0.5, +0.0]
    zCoord = [-1.0, -1.0, -1.0, -1.0, -3.0]
    rgEtherDown = elsa.RegionGenerator.ConvexHull(xCoord, yCoord, zCoord)

    # Region of the lower part of Ethereum Volume to remove
    xCoord = [-1.5, +0.0, +1.5]
    yCoord = [-1.0, -2.0, -1.0]
    sketch = elsa.Sketch(list(zip(xCoord, yCoord)))
    rgEtherMinus = elsa.ParametricTools.YExtrudedRegion(sketch)

    # Peas Submodel
    submodel = elsa.PeasSubmodel([ether, ether], [rgEtherUp, rgEtherDown & ~rgEtherMinus], None)
    rgWorld = elsa.RegionGenerator.WorldSphere(0.,0.,-1, 4.)

---------------
Godiva in Setup
---------------

Some models can be complex, and it would be easier if users could split their models into different OpenMC models and then combine them. For example, a user might want to separate the core model of a PWR from the vessel model to make the project more readable (see `models/simple_model`). In this example, the Godiva universe and materials are imported by calling an `.xml` file. The model is then placed in a spherical region. As a result, recreating or importing Godiva materials and universes via Python was not needed.

.. figure:: ../_images/godiva_in_setup.png
   :align: center
   :figclass: align-center
   :scale: 40%

   Godiva in an experimental setup.

.. code-block:: python

    # Godiva import
    godiva_path = "./examples/godiva.xml"
    godiva_universe, materials, parameters = elsa.ModelManager.load_root(godiva_path, materials)
    rgGodiva = -elsa.openmc.Sphere(r=8.7407)

    # Regions
    rgUpperRod = elsa.RegionGenerator.ZRod(r=1.27, z0=9., z1=25.)
    rgLowerRod = elsa.RegionGenerator.ZStitchedRods(rs=[1.27,5.08], zs=[-25.,-10.07,-8.8])

    # Submodel
    regions = [rgGodiva, rgLowerRod, rgUpperRod]
    fills = [godiva_universe, steel, steel]
    submodel = elsa.PeasSubmodel(fills, regions, air)

------------
Demon's core
------------

Some models may have variable parameters (e.g., rod positions, fuel temperature) that can be difficult to track when XML files are imported. To address this, it is possible to set parameters that communicate with the master model, which will be saved in the XML file. In this example, the angle of the top reflector in the demon's core accident is set as a parameter. This example also demonstrates the capabilities of the :class:`elsa.CombineRegionGenerator` and :class:`elsa.TransformRegionGenerator`, particularly the significantly easier way to handle rotations.

.. figure:: ../_images/demons_core.png
   :align: center
   :figclass: align-center

   Demon's Core setup with the top reflector tilted 10 degree.

.. code-block:: python

    # Parameters
    angleReflector = elsa.EParameter("angle", 0.)
    params = elsa.EParameters([angleReflector])

    ...

    rgTopReflector0 = -elsa.openmc.Sphere(r=11.4) & \
                    +elsa.openmc.Sphere(r=4.5539) & \
                    +elsa.openmc.ZPlane(0.)
    rgTopReflectorVoid = elsa.RegionGenerator.ZStitchedRods(rs=[3,4.5],zs=[0.,9.5539,11.4])
    rgTopReflector = elsa.CombineRegionGenerator.Remove(rgTopReflector0, rgTopReflectorVoid)
    rgTopReflector = elsa.TransformRegionGenerator.AxisRotate(
        region= rgTopReflector, 
        angle_in_deg=angleReflector.value, 
        axis_origin=(-11.4,0.,0.), 
        axis_vector=(0.,-1.,0.),
        )

