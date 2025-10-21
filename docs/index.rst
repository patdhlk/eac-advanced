.. eac-advanced documentation master file

Welcome to eac-advanced
=======================

What is eac-advanced?
---------------------

This repository contains configurations to set up a Python development environment using VSCode's Dev Container feature.
The environment includes uv and Ruff.

.. image:: img/ruff.gif
   :align: center
   :alt: Ruff in action

Project Layout
--------------

.. code-block:: text

    .
    ├── .devcontainer/
    │   ├── devcontainer.json
    │   └── Dockerfile
    ├── .github/
    │   ├── actions/
    │   │   ├── setup-git-config
    │   │   │   └── action.yml
    │   │   └── setup-python-with-uv
    │   │       └── action.yml
    │   ├── workflows/
    │   │   ├── docker.yml
    │   │   ├── pyright.yml
    │   │   ├── ruff.yml
    │   │   └── test.yml
    │   └── dependabot.yml
    ├── .vscode
    │   ├── extensions.json
    │   └── settings.json
    ├── tests/
    │   └── tools/
    │        ├── test__config.py
    │        ├── test__logger.py
    │        └── test__tracer.py
    ├── tools/
    │   ├── config/
    │   │    ├── __init__.py
    │   │    ├── fastapi.py
    │   │    └── settings.py
    │   ├── logger/
    │   │    ├── __init__.py
    │   │    ├── color.py
    │   │    ├── googlecloud.py
    │   │    ├── local.py
    │   │    ├── logger.py
    │   │    ├── style.py
    │   │    └── type.py
    │   ├── tracer/
    │   │    ├── __init__.py
    │   │    └── timer.py
    │   └── __init__.py
    ├── .dockerignore
    ├── .env.local
    ├── .gitignore
    ├── .pre-commit-config.yaml
    ├── .python-version
    ├── Dockerfile
    ├── pyproject.toml
    ├── pyrightconfig.json
    ├── pytest.ini
    ├── README.md
    ├── ruff.toml
    └── uv.lock

Table of Contents
-----------------

.. toctree::
   :maxdepth: 2
   :caption: Getting Started

   getting-started/index.rst
   getting-started/docker.rst
   getting-started/vscode.rst
   getting-started/devcontainer.rst

.. toctree::
   :maxdepth: 2
   :caption: Guides

   guides/index.rst
   guides/uv.rst
   guides/ruff.rst
   guides/pyright.rst
   guides/pre-commit.rst
   guides/test.rst
   guides/cookiecutter.rst
   guides/tools/index.rst
   guides/tools/config.rst
   guides/tools/logger.rst
   guides/tools/tracer.rst

.. toctree::
   :maxdepth: 2
   :caption: Requirements

   requirements/index.rst

.. toctree::
   :maxdepth: 2
   :caption: Configurations

   configurations/index.rst
   configurations/uv.rst
   configurations/ruff.rst
   configurations/pyright.rst
   configurations/pyrefly.rst
   configurations/pre-commit.rst
   configurations/test.rst
   configurations/ubproject.rst

.. toctree::
   :maxdepth: 2
   :caption: Use Cases

   usecases/index.rst
   usecases/jupyter.rst
   usecases/fastapi.rst
   usecases/opencv.rst

.. toctree::
   :maxdepth: 2
   :caption: About

   about/index.rst
   about/license.rst

Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
