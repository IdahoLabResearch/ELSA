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