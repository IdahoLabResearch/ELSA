.. _plotgeneration:

===============
Plot Generation
===============

ELSA has functions to generate plots easily and quickly in the :class:`PlotManager` class. 
If the user has used :class:`EMaterial` and :class:`EMaterials`, they can get the material colors they defined using the following function:

.. code-block:: python

    colors = materials.get_colors()

The following functions are available:

.. table:: Available functions to create plots.

    +----------------------+----------------------------------------------------------------------------------+
    | Function             | Description                                                                      |
    +======================+==================================================================================+
    | ``xy_plot``          | Create an XY basis plot based on a given origin, width, and height.              |
    +----------------------+----------------------------------------------------------------------------------+
    | ``z_plot``           | Create an XY basis plot based on a Z coordinate, with limits on the X and Y axes.|
    +----------------------+----------------------------------------------------------------------------------+
    | ``xz_plot``          | Create an XZ basis plot based on a given origin, width, and height.              |
    +----------------------+----------------------------------------------------------------------------------+
    | ``y_plot``           | Create an XZ basis plot based on a Z coordinate, with limits on the X and Z axes.|
    +----------------------+----------------------------------------------------------------------------------+
    | ``yz_plot``          | Create a YZ basis plot based on a given origin, width, and height.               |
    +----------------------+----------------------------------------------------------------------------------+
    | ``x_plot``           | Create a YZ basis plot based on a Z coordinate, with limits on the Y and Z axes. |
    +----------------------+----------------------------------------------------------------------------------+

-------------
3D Solid Plot
-------------

In addition to the 2D slice plots above, :class:`PlotManager` can generate a Phong-shaded, ray-traced 3D visualization of the geometry with the ``solid_plot`` function. This builds an ``openmc.SolidRayTracePlot``, which traces camera rays through the model using the same ray-tracing machinery as particle transport, rather than voxelizing the geometry. A camera position, a point to look at, and a list of domains (cells or materials) to render as opaque must be provided.

.. code-block:: python

    plot = elsa.PlotManager.solid_plot(
        colors,
        camera_position=(20.0, 20.0, 20.0),
        look_at=(0.0, 0.0, 0.0),
        opaque_domains=[cell1, cell2],
    )