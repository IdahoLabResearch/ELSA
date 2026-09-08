.. _emgxs:

==========================
Multi-Group Cross Sections
==========================

ELSA has the :class:`EMGXS` class for reading, tuning, and writing multi-group cross section (``mgxs.h5``) files, such as those produced by ``openmc.mgxs.Library.create_mg_library()``. :class:`EMGXS` is a ``dict`` subclass: it mirrors the HDF5 file's own group/dataset structure as nested Python dictionaries, so the data can be inspected and edited directly with standard ``dict`` operations, without needing to keep the file open.

---------------------
Loading and Exporting
---------------------

An :class:`EMGXS` instance is built from an existing ``mgxs.h5`` file with ``from_hdf5``, and written back out with ``export_to_hdf5``.

.. code-block:: python

    mgxs = elsa.EMGXS.from_hdf5("mgxs.h5")

    # ... inspect or modify mgxs ...

    mgxs.export_to_hdf5("mgxs_updated.h5")

.. caution::

    ``export_to_hdf5`` overwrites the destination file silently if it already exists.

--------------
Dict Structure
--------------

Each HDF5 Group becomes a ``dict`` with an ``"attrs"`` key (a plain ``dict`` of that group's HDF5 attributes) plus one key per child Group or Dataset. Each HDF5 Dataset becomes a ``dict`` with a ``"value"`` key (a ``numpy.ndarray``) and an ``"attrs"`` key. For example, a material's total cross section at a given temperature is accessed as:

.. code-block:: python

    total_xs = mgxs["dome_water"]["294K"]["total"]["value"]
    order = mgxs["dome_water"]["attrs"]["order"]

------------------
Replace a Material
------------------

The ``replace`` function overwrites a material's data in place with the data of the same-named material from another :class:`EMGXS` instance. This is useful for merging corrected or recomputed materials back into a reference library.

.. code-block:: python

    mgxs.replace("dome_water", source=other_mgxs)

--------------------------
Tune a Material's Total XS
--------------------------

The ``total_correction`` function applies a per-energy-group multiplicative correction to a material's total cross section, and adjusts the P0 (zeroth-order) self-scatter term so that the moment-0 conservation identity, ``sum_g'(scatter[g, g', order=0]) == total[g] - absorption[g]``, still holds after the correction. Absorption and all higher scattering orders (P1 and above) are left untouched.

.. code-block:: python

    correction = [1.02, 0.98, 1.00, ...]  # one value per energy group
    mgxs.total_correction("dome_water", correction, temperature="294K")

.. caution::

    ``total_correction`` assumes the HDF5 ``scatter_matrix`` dataset is flattened using the ``scatter_shape`` convention ``"[G][G'][Order]"`` (``Order`` is the fastest-varying dimension), which is the layout written by OpenMC's ``openmc.mgxs.Library.create_mg_library()`` / ``XSdata.set_scatter_matrix_mgxs()`` pipeline. It is **not** valid for data using the ``"[Order][G][G']"`` or ``"[Order][G'][G]"`` conventions (``Order`` outermost), which are also documented, valid ``mgxs.h5`` layouts. Before calling ``total_correction`` on an unfamiliar ``mgxs.h5`` file, verify that ``mgxs[name]["attrs"]["scatter_shape"]`` equals ``"[G][G'][Order]"``.

.. note::
 
    The correction vector is reversed (``np.flip``) before being applied, to align with the ``mgxs.h5`` group ordering, in which group 1 is the fastest/highest-energy group. Consequently, ``correctionVector`` must be supplied in ascending-energy order, starting with the correction for the lowest-energy (thermal) group.