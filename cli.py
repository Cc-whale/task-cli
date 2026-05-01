#!/usr/bin/env python3
"""
CLI entry point for task manager.
"""
import sys
import argparse
from datetime import datetime
from storage import Storage
from task import Task, TaskStatus


def print_tasks(tasks):
    """Print a list of tasks in a table."""
    if not tasks:
        print("No tasks found.")
        return
    # Determine column widths
    id_width = max(len(str(t.id)) for t in tasks)
    id_width = max(id_width, 2)  # "ID"
    title_width = max(len(t.title) for t in tasks)
    title_width = max(title_width, 5)  # "Title"
    status_width = max(len(t.status.value) for t in tasks)
    status_width = max(status_width, 6)  # "Status"
    created_width = 26  # ISO format length approx
    # Header
    sep = "+" + "-" * (id_width + 2) + "+" + "-" * (title_width + 2) + \
          "+" + "-" * (status_width + 2) + "+" + "-" * (created_width + 2) + "+"
    header = f"| {'ID':>{id_width}} | {'Title':<{title_width}} | {'Status':<{status_width}} | {'Created At':<{created_width}} |"
    print(sep)
    print(header)
    print(sep)
    for t in tasks:
        row = f"| {t.id:>{id_width}} | {t.title:<{title_width}} | {t.status.value:<{status_width}} | {t.created_at:<{created_width}} |"
        print(row)
    print(sep)


def cmd_add(storage, title):
    """Add a new task."""
    task = Task(
        id=0,  # will be assigned by storage
        title=title,
        status=TaskStatus.TODO,
        created_at=datetime.now().isoformat()
    )
    storage.add(task)
    print(f"Added task: {task}")


def cmd_list(storage):
    """List all tasks."""
    tasks = storage.get_all()
    print_tasks(tasks)


def cmd_done(storage, task_id):
    """Mark task as done."""
    task = storage.get(task_id)
    if task is None:
        print(f"Error: task with id {task_id} not found.")
        return
    task.status = TaskStatus.DONE
    storage.update(task)
    print(f"Task {task_id} marked as done.")


def cmd_delete(storage, task_id):
    """Delete a task."""
    task = storage.get(task_id)
    if task is None:
        print(f"Error: task with id {task_id} not found.")
        return
    storage.delete(task_id)
    print(f"Deleted task with id {task_id}.")


def interactive_mode(storage):
    """Run interactive REPL."""
    print("Interactive mode (type 'help' for commands)")
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not line:
            continue
        parts = line.split()
        command = parts[0].lower()
        args = parts[1:]
        if command in ("quit", "exit", "q"):
            break
        elif command == "add":
            if not args:
                print("Usage: add <title>")
                continue
            title = " ".join(args)
            cmd_add(storage, title)
        elif command == "list":
            cmd_list(storage)
        elif command == "done":
            if not args:
                print("Usage: done <id>")
                continue
            try:
                task_id = int(args[0])
            except ValueError:
                print("Error: id must be an integer.")
                continue
            cmd_done(storage, task_id)
        elif command == "delete":
            if not args:
                print("Usage: delete <id>")
                continue
            try:
                task_id = int(args[0])
            except ValueError:
                print("Error: id must be an integer.")
                continue
            cmd_delete(storage, task_id)
        elif command == "help":
            print("Commands:")
            print("  add <title>       - Create a new task")
            print("  list              - Show all tasks")
            print("  done <id>         - Mark task as done")
            print("  delete <id>       - Delete a task")
            print("  help              - Show this help")
            print("  quit, exit, q     - Exit interactive mode")
        else:
            print(f"Unknown command: {command}. Type 'help' for commands.")


def main():
    parser = argparse.ArgumentParser(
        description="Task Manager CLI"
    )
    # Positional optional command
    parser.add_argument(
        "command", nargs="?", default=None,
        help="Command: add, list, done, delete (omit for interactive)"
    )
    parser.add_argument(
        "args", nargs=argparse.REMAINDER,
        help="Arguments for command"
    )
    # Parse known args
    parsed, unknown = parser.parse_known_args()
    if unknown:
        print(f"Unknown arguments: {unknown}", file=sys.stderr)
        sys.exit(1)

    storage = Storage()

    command = parsed.command
    if command is None:
        # No command -> interactive
        interactive_mode(storage)
        return

    # Single command mode
    cmd = command.lower()
    if cmd == "add":
        if not parsed.args:
            print("Error: add requires a title.")
            sys.exit(1)
        title = " ".join(parsed.args)
        cmd_add(storage, title)
    elif cmd == "list":
        cmd_list(storage)
    elif cmd == "done":
        if not parsed.args:
            print("Error: done requires an id.")
            sys.exit(1)
        try:
            task_id = int(parsed.args[0])
        except ValueError:
            print("Error: id must be an integer.")
            sys.exit(1)
        cmd_done(storage, task_id)
    elif cmd == "delete":
        if not parsed.args:
            print("Error: delete requires an id.")
            sys.exit(1)
        try:
            task_id = int(parsed.args[0])
        except ValueError:
            print("Error: id must be an integer.")
            sys.exit(1)
        cmd_delete(storage, task_id)
    else:
        print(f"Unknown command: {command}. Available: add, list, done, delete")
        sys.exit(1)


if __name__ == "__main__":
    main()
