#Shaina Aguon
import json
import os

# Define the filename where tasks will be saved persistently
FILENAME = "todo_data.json"


def load_tasks():
    """Load tasks from the JSON file if it exists, otherwise return an empty list."""
    if os.path.exists(FILENAME):
        try:
            with open(FILENAME, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, IOError):
            print("Warning: Could not read existing task file. Starting with an empty list.")
            return []
    return []


def save_tasks(tasks):
    """Save the current list of task dictionaries to the JSON file."""
    try:
        with open(FILENAME, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
    except IOError as error:
        print(f"Error saving tasks: {error}")


def view_tasks(tasks):
    """Display all current tasks along with their status, dates, and difficulty."""
    if not tasks:
        print("\nYour to-do list is currently empty.")
        return

    print("\n" + "=" * 40)
    print("           YOUR TO-DO LIST")
    print("=" * 40)
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. Task Name       : {task.get('task_name', 'Untitled')}")
        print(f"   Status          : {task.get('task_status', 'Awaiting Completion')}")
        print(f"   Creation Date   : {task.get('creation_date', 'N/A')}")
        print(f"   Completion Date : {task.get('completion_date', 'N/A')}")
        print(f"   Difficulty Level: {task.get('difficulty_level', 'Medium')}")
        print("-" * 40)


def add_task(tasks):
    """Prompt the user for task details and append a new task dictionary."""
    task_name = input("Enter the task name: ").strip()
    if not task_name:
        print("Error: Task name cannot be empty.")
        return

    creation_date = input("Enter creation date (YYYY-MM-DD): ").strip()
    difficulty_level = input("Enter difficulty level (Easy, Medium, Hard): ").strip().capitalize()

    if difficulty_level not in ("Easy", "Medium", "Hard"):
        print("Invalid difficulty entered. Defaulting to 'Medium'.")
        difficulty_level = "Medium"

    # Dictionary structure matching project requirements
    new_task = {
        "task_name": task_name,
        "task_status": "Awaiting Completion",
        "creation_date": creation_date if creation_date else "Not Specified",
        "completion_date": "N/A",
        "difficulty_level": difficulty_level,
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task '{task_name}' has been added to your to-do list.")


def complete_task(tasks):
    """Allow the user to mark an existing task as 'Completed'."""
    view_tasks(tasks)
    if not tasks:
        return

    try:
        choice = int(input("Enter the task number to mark as Completed: "))
        if 1 <= choice <= len(tasks):
            completion_date = input("Enter completion date (YYYY-MM-DD): ").strip()
            tasks[choice - 1]["task_status"] = "Completed"
            tasks[choice - 1]["completion_date"] = completion_date if completion_date else "Completed"
            save_tasks(tasks)
            print(f"Task '{tasks[choice - 1]['task_name']}' marked as Completed!")
        else:
            print("Error: Task number out of range.")
    except ValueError:
        print("Error: Please enter a valid numeric task number.")


def remove_task(tasks):
    """Remove a selected task from the to-do list."""
    view_tasks(tasks)
    if not tasks:
        return

    try:
        choice = int(input("Enter the task number to remove: "))
        if 1 <= choice <= len(tasks):
            removed_task = tasks.pop(choice - 1)
            save_tasks(tasks)
            print(f"Task '{removed_task['task_name']}' has been removed.")
        else:
            print("Error: Task number out of range.")
    except ValueError:
        print("Error: Please enter a valid numeric task number.")


def main():
    """Run the main menu loop for the To-Do List Manager."""
    tasks = load_tasks()

    while True:
        print("\n=== TO-DO LIST MANAGER ===")
        print("1. View All Tasks")
        print("2. Add a New Task")
        print("3. Mark Task as Completed")
        print("4. Remove a Task")
        print("5. Exit")

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            remove_task(tasks)
        elif choice == "5":
            print("All changes saved. Goodbye!")
            break
        else:
            print("Invalid selection. Please choose a number between 1 and 5.")


if __name__ == "__main__":
    main()