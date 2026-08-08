import sys
import json
import os

FILENAME = "tasks.json"

def load_tasks():
    if not os.path.exists(FILENAME):
        return []
    try:
        with open(FILENAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []

def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(title):
    tasks = load_tasks()
    task = {"id": len(tasks) + 1, "title": title, "completed": False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task: '{title}'")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    print("\n--- To-Do List ---")
    for task in tasks:
        status = "[x]" if task["completed"] else "[ ]"
        print(f"{task['id']}. {status} {task['title']}")

def mark_done(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print(f"Task {task_id} marked as complete!")
            return
    print(f"Task with ID {task_id} not found.")

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python todo.py add 'Task description'")
        print("  python todo.py list")
        print("  python todo.py done <task_id>")
        return

    command = sys.argv[1].lower()

    if command == "add" and len(sys.argv) > 2:
        title = " ".join(sys.argv[2:])
        add_task(title)
    elif command == "list":
        list_tasks()
    elif command == "done" and len(sys.argv) > 2:
        try:
            task_id = int(sys.argv[2])
            mark_done(task_id)
        except ValueError:
            print("Please provide a valid task ID number.")
    else:
        print("Invalid command or arguments missing.")

if _name_ == "_main_":
    main()
