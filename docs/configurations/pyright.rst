Pyright Configurations
======================

.. tip::

   Official documentation for Pyright is available at https://microsoft.github.io/pyright

.. danger::

   If you want to create new directories in the root directory, you must add them to the ``include`` list in the ``pyrightconfig.json`` file.

.. code-block:: json
   :caption: pyrightconfig.json

   {
       "pythonVersion": "3.12",
       "pythonPlatform": "All",
       "venv": ".venv",
       "typeCheckingMode": "standard",
       "include": [
           "tools"
       ],
       "exclude": [
           "**/__pycache__",
           ".pytest_cache",
           ".ruff_cache",
           ".venv"
       ],
   }
