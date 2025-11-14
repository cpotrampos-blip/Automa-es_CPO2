from __future__ import annotations

from pathlib import Path

import pytest

from automa.task_manager import TaskManager


def test_add_and_list_tasks(tmp_path: Path) -> None:
    store = tmp_path / "tasks.json"
    manager = TaskManager(store)

    added = manager.add_task("Write documentation")

    assert added.description == "Write documentation"
    assert added.completed is False

    tasks = manager.list_tasks()
    assert len(tasks) == 1
    assert tasks[0].description == "Write documentation"


def test_complete_task(tmp_path: Path) -> None:
    store = tmp_path / "tasks.json"
    manager = TaskManager(store)
    manager.add_task("Ship feature")

    task, changed = manager.complete_task(1)
    assert changed is True
    assert task.completed is True

    # invoking again should not change data but still succeed
    _, changed_again = manager.complete_task(1)
    assert changed_again is False


def test_list_pending(tmp_path: Path) -> None:
    manager = TaskManager(tmp_path / "tasks.json")
    manager.add_task("Pending work")
    manager.add_task("Finish docs")
    manager.complete_task(2)

    pending = manager.list_tasks(include_completed=False)
    assert len(pending) == 1
    assert pending[0].description == "Pending work"


def test_add_empty_task_raises(tmp_path: Path) -> None:
    manager = TaskManager(tmp_path / "tasks.json")
    with pytest.raises(ValueError):
        manager.add_task("   ")


def test_complete_missing_task_raises(tmp_path: Path) -> None:
    manager = TaskManager(tmp_path / "tasks.json")
    manager.add_task("Only task")
    with pytest.raises(IndexError):
        manager.complete_task(2)
