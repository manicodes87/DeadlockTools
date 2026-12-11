# Deadlock Tools

A collection of utilities for **Deadlock**, built with Python and Textual.

Deadlock Tools provides an interactive terminal interface for accessing different game-related utilities, with a modular architecture designed to make adding new features straightforward.

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
  - [Architecture](#architecture)
- [Requirements](#requirements)
- [Development Setup](#development-setup)
  - [Clone the repository](#1-clone-the-repository)
  - [Install dependencies](#2-install-dependencies)
  - [Run the application](#3-run-the-application)
- [Build and Packaging](#build-and-packaging)
  - [Setuptools — Python Package Distribution](#1-setuptools--python-package-distribution)
  - [PyInstaller — Standalone Executable](#2-pyinstaller--standalone-executable)
  - [Testing the executable](#3-testing-the-executable)
- [Task Automation with Poethepoet](#task-automation-with-poethepoet)
  - [Recommended release workflow](#recommended-release-workflow)
- [Distribution](#distribution)
  - [GitHub Releases](#github-releases)
  - [Versioning](#versioning)
- [Development Notes](#development-notes)
- [License](#license)

---

## Features

- **Counter Finder** – Find counter items for selected heroes and identify items shared between multiple heroes.
- **Build Advisor** – Planned.
- **Hero Comparison** – Planned.
- **Item Explorer** – Planned.

## Tech Stack

| Technology   | Purpose                               |
| ------------ | ------------------------------------- |
| Python 3.11+ | Programming language                  |
| Textual      | Terminal User Interface (TUI)         |
| Rich         | Terminal formatting and rendering     |
| Typer        | CLI command management                |
| UV           | Dependency and project management     |
| Setuptools   | Python package build backend          |
| Poethepoet   | Development and build task automation |
| PyInstaller  | Standalone executable generation      |

<!-- Keep the remainder of your existing README below this point. -->

## Project Structure

```text
Deadlock/
│
├── pyproject.toml
├── uv.lock
├── README.md
│
├── src/
│   └── deadlock_tools/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── app.py
│       │
│       ├── core/
│       │   ├── __init__.py
│       │   ├── data_loader.py
│       │   └── counter_engine.py
│       │
│       ├── screens/
│       │   ├── __init__.py
│       │   ├── main_menu.py
│       │   └── counter_finder.py
│       │
│       └── resources/
│           ├── __init__.py
│           └── lockblaze_counter_items.json
│
├── tests/
│
├── build/
└── dist/
```

### Architecture

The project follows a modular architecture:

- `cli.py`: Handles CLI entry points and command parsing.
- `app.py`: Initializes the Textual application.
- `core/`: Contains business logic and data processing.
- `screens/`: Contains Textual screens and UI components.
- `resources/`: Contains bundled application resources and datasets.

**Architectural principle:** The core business logic should remain independent of Textual. This allows functionality to be reused in other interfaces or applications.

## Requirements

- Python 3.11 or newer
- [UV](https://docs.astral.sh/uv/)

## Development Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd Deadlock
```

### 2. Install dependencies

```bash
uv sync
```

This creates or updates the virtual environment and installs the project dependencies.

### 3. Run the application

```bash
uv run python -m deadlock_tools
```

Alternatively, if Poethepoet is available:

```bash
uv run python -m poethepoet run
```

## Build and Packaging

Deadlock Tools supports two distribution methods:

1. Python package distribution using Setuptools.
2. Standalone executable distribution using PyInstaller.

### 1. Setuptools — Python Package Distribution

Setuptools is the configured build backend.

The project configuration is defined in `pyproject.toml`.

To build the Python distributions:

```bash
uv run python -m build
```

This generates:

```text
dist/
├── deadlock_tools-0.1.0.tar.gz
└── deadlock_tools-0.1.0-py3-none-any.whl
```

| Format    | Description                                            |
| --------- | ------------------------------------------------------ |
| `.whl`    | Built Python distribution, installable using pip or UV |
| `.tar.gz` | Source distribution                                    |

To install the generated wheel:

```bash
uv pip install dist/deadlock_tools-0.1.0-py3-none-any.whl
```

The installed application can then be launched using its configured CLI command:

```bash
deadlock-tools
```

### 2. PyInstaller — Standalone Executable

PyInstaller bundles the application, Python interpreter, dependencies, and required resources into a distributable application.

This allows users to run Deadlock Tools without separately installing Python or its dependencies.

#### One-folder distribution

Recommended for development and initial releases.

```bash
uv run pyinstaller --clean --noconfirm --name DeadlockTools --console --collect-all textual --collect-all rich --collect-data deadlock_tools --paths src src/deadlock_tools/__main__.py
```

Output:

```text
dist/
└── DeadlockTools/
    ├── DeadlockTools.exe
    └── _internal/
        └── ...
```

Distribute the entire `DeadlockTools` directory, preferably as a ZIP archive.

**Do not distribute only the executable.** The `_internal` directory contains required runtime dependencies.

#### One-file distribution

To generate a single executable:

```bash
uv run pyinstaller --clean --noconfirm --onefile --name DeadlockTools --console --collect-all textual --collect-all rich --collect-data deadlock_tools --paths src src/deadlock_tools/__main__.py
```

Output:

```text
dist/
└── DeadlockTools.exe
```

One-file executables extract bundled dependencies into a temporary directory when launched, so startup is generally slower.

### 3. Testing the executable

After building:

```powershell
.\dist\DeadlockTools\DeadlockTools.exe
```

Test the application outside the development environment to ensure that:

- The application launches correctly.
- All Textual screens work.
- The JSON dataset loads correctly.
- No dependencies are missing.
- The application works without the project's virtual environment.

## Task Automation with Poethepoet

Poethepoet provides convenient shortcuts for frequently used commands.

Tasks are configured under `[tool.poe.tasks]` in `pyproject.toml`.

| Task        | Command                                   | Description                         |
| ----------- | ----------------------------------------- | ----------------------------------- |
| Run         | `uv run python -m poethepoet run`         | Launch application                  |
| Package     | `uv run python -m poethepoet package`     | Build wheel and source distribution |
| EXE         | `uv run python -m poethepoet exe`         | Build one-folder executable         |
| EXE Onefile | `uv run python -m poethepoet exe-onefile` | Build single executable             |
| Clean       | `uv run python -m poethepoet clean`       | Remove build artifacts              |

If the `poe` executable is available in your environment, you can use the shorter syntax:

```bash
uv run poe run
uv run poe package
uv run poe exe
uv run poe exe-onefile
uv run poe clean
```

### Recommended release workflow

**Python package release:**

```bash
uv run python -m poethepoet clean
uv run python -m poethepoet package
```

**Windows executable release:**

```bash
uv run python -m poethepoet clean
uv run python -m poethepoet exe
```

## Distribution

### GitHub Releases

The recommended distribution method is GitHub Releases.

A typical release could contain:

```text
DeadlockTools-v1.0.0/
├── DeadlockTools-Windows-x64.zip
└── Source code.zip
```

Users can download the Windows ZIP, extract it, and launch `DeadlockTools.exe`.

## Development Notes

- Keep business logic independent of the UI.
- Prefer reusable services and core modules over duplicating logic between screens.
- Keep application resources accessible through package-resource APIs rather than relying on the current working directory.
- Test PyInstaller builds separately from normal Python execution.
- Keep generated directories such as `build/`, `dist/`, and `.venv/` out of version control.

## License

MIT for Deadlock Tools' original source code, with separate attribution and licensing checks for the external dataset.
