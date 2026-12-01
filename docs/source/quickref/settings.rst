.. _settings:

========
Settings
========

Functions to quickly generate the most common settings are available with the :class:`SettingsManager` class.

For an eigenvalue computation with 500 batches, 10 inactive batches, 1000 particles per batches and a source located at the origin, the user can simply use:

.. code-block:: python

    settings = elsa.SettingsManager.quick_settings()