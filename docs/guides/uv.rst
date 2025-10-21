uv User Guides
==============

.. tip::

   Official documentation for uv is available at https://docs.astral.sh/uv

Add Python Libraries
--------------------

If you want to install Python libraries, run the following command:

.. code-block:: sh

   uv add ruff

.. note::

   If you want to install a specific version of a Python library, run the following command:

   .. code-block:: sh

      uv add "ruff==0.8.3"

.. note::

   If you want to install only in dev, run the following command:

   .. code-block:: sh

      uv add --dev ruff

Remove Python Libraries
-----------------------

.. code-block:: sh

   uv remove ruff

Pin Python Version
------------------

If you want to pin the Python version, run the following command:

.. code-block:: sh

   uv pin python 3.12

Configuration for uv
--------------------

If you want to configure the uv, visit the :doc:`Configuration for uv <../configurations/uv>` page.
