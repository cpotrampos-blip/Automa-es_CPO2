"""Core task management logic for the Automa CLI."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Iterable, List


@dataclass
class Task:
    """Simple representation of a task entry."""

    description: str
    completed: bool = False
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(timespec="seconds")
    )

    def to_dict(self) -> dict:
        return {
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, payload: dict) -> "Task":
        return cls(
            description=payload.get("description", ""),
            completed=bool(payload.get("completed", False)),
            created_at=payload.get("created_at")
            or datetime.now(timezone.utc).isoformat(timespec="seconds"),
        )


class TaskManager:
    """Utility class that handles storage and manipulation of tasks."""

    def __init__(self, store_path: str | Path = "tasks.json") -> None:
        self.store_path = Path(store_path)

    # ----- Internal helpers -------------------------------------------------
    def _ensure_store(self) -> None:
        if not self.store_path.parent.exists():
            self.store_path.parent.mkdir(parents=True, exist_ok=True)

    def _load_from_disk(self) -> List[Task]:
        if not self.store_path.exists():
            return []
        with self.store_path.open("r", encoding="utf-8") as handle:
            try:
                payload = json.load(handle)
            except json.JSONDecodeError as exc:  # pragma: no cover - defensive
                raise ValueError("Invalid tasks file format") from exc
        return [Task.from_dict(item) for item in payload]

    def _save_to_disk(self, tasks: Iterable[Task]) -> None:
        self._ensure_store()
        with self.store_path.open("w", encoding="utf-8") as handle:
            json.dump([task.to_dict() for task in tasks], handle, indent=2)

    # ----- Public API -------------------------------------------------------
    def list_tasks(self, include_completed: bool = True) -> List[Task]:
        """Return tasks, optionally filtering completed entries."""
        tasks = self._load_from_disk()
        if include_completed:
            return tasks
        return [task for task in tasks if not task.completed]

    def add_task(self, description: str) -> Task:
        """Create a new task and persist it."""
        clean_description = description.strip()
        if not clean_description:
            raise ValueError("Task description cannot be empty")

        tasks = self._load_from_disk()
        new_task = Task(description=clean_description)
        tasks.append(new_task)
        self._save_to_disk(tasks)
        return new_task

    def complete_task(self, index: int) -> tuple[Task, bool]:
        """Mark a task as complete using a 1-based index.

        Returns a tuple of (task, changed) where ``changed`` indicates whether the
        completion state was updated during the call.
        """
        if index < 1:
            raise IndexError("Task index must be 1 or greater")

        tasks = self._load_from_disk()
        try:
            task = tasks[index - 1]
        except IndexError as exc:
            raise IndexError(f"Task {index} was not found") from exc

        was_completed = task.completed
        if not was_completed:
            task.completed = True
            self._save_to_disk(tasks)
        return task, not was_completed
