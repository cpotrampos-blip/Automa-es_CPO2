# Automa-es CPO2

A lightweight command-line task tracker implemented in Python. The project
includes a reusable `TaskManager` class backed by a JSON file and a CLI entry
point that makes it easy to add, list, or complete to-dos.

## Features

- Persistent storage using a simple JSON file (configurable path)
- Clear separation between the core task logic and the CLI entry point
- Helpful error handling for invalid inputs or missing tasks
- Pytest test-suite that validates the core behaviors

## Getting started

1. Create a virtual environment and install the package in editable mode:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -e .
   ```

2. Add and manage tasks with the `automa-tasks` executable (or with
   `python -m automa.cli`):

   ```bash
   automa-tasks add "Sketch out documentation"
   automa-tasks list
   automa-tasks done 1
   automa-tasks list --pending
   ```

3. Run the automated tests:

   ```bash
   pytest
   ```

The CLI stores tasks in `tasks.json` by default. Use the `--store` flag to point
at another path (useful for keeping different task lists per project).
