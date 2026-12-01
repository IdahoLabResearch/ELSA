.. _quickinstall:

.. _OpenMC website: https://docs.openmc.org/en/stable/quickinstall.html

===================
Quick Install Guide
===================

ELSA is a python package that is built on the top of OpenMC. Detailed installations guidelines for OpenMC are available on the `OpenMC website`_.

----------------
On Linux & MacOS
----------------

The best way to use ELSA is to use the `openmc` conda environement:

.. code-block:: sh

    conda create --name openmc-env openmc
    conda activate openmc-env

Then, `shapely` must be installed:

.. code-block:: sh

    conda install shapely

Clone ELSA on your machine and add ELSA to your `PYTHONPATH`:

.. code-block:: sh

    git clone https://github.inl.gov/paul-ferney/ELSA.git
    export PYTHONPATH=/path/to/ELSA:$PYTHONPATH

You can now run your first ELSA python commands:

.. code-block:: python

    >>> import elsa
    >>> print(elsa.EnergyGroups.casmo7)
    [1e-05, 0.058, 0.14, 0.625, 4.0, 5530.0, 821000.0, 10000000.0]

