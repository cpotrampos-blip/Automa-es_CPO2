"""Command-line entry point for the Automa task manager."""
from __future__ import annotations

import argparse
from typing import Iterable

from .task_manager import TaskManager, Task


def _format_task_line(index: int, task: Task) -> str:
    status = "✓" if task.completed else "✗"
    return f"[{status}] {index}. {task.description} (created {task.created_at})"


def _print_tasks(tasks: Iterable[Task]) -> None:
    for idx, task in enumerate(tasks, start=1):
        print(_format_task_line(idx, task))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Minimal task tracking helper")
    parser.add_argument(
        "--store",
        default="tasks.json",
        help="Path to the JSON file used for task storage (default: %(default)s)",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_cmd = subparsers.add_parser("add", help="Create a new task")
    add_cmd.add_argument("description", help="Short text describing the task")

    list_cmd = subparsers.add_parser("list", help="Show tasks")
    list_cmd.add_argument(
        "--pending",
        action="store_true",
        help="Only include tasks that have not been completed",
    )

    done_cmd = subparsers.add_parser("done", help="Mark a task as completed")
    done_cmd.add_argument("index", type=int, help="1-based index of the task to finish")

    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    manager = TaskManager(args.store)

    if args.command == "add":
        task = manager.add_task(args.description)
        print(f"Added task {task.description}")
    elif args.command == "list":
        tasks = manager.list_tasks(include_completed=not args.pending)
        if not tasks:
            print("No tasks found")
        else:
            _print_tasks(tasks)
    elif args.command == "done":
        task, changed = manager.complete_task(args.index)
        status = "completed" if changed else "already completed"
        print(f"Task {args.index} marked as {status}: {task.description}")
    else:  # pragma: no cover - argparse handles validation
        parser.error("Unknown command")


if __name__ == "__main__":  # pragma: no cover
    main()
