import csv
import os
from datetime import datetime


FILE_NAME = "tasks.csv"

def load_tasks():
    tasks = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                tasks.append(row)

    return tasks


def save_tasks(tasks):
    fields = ["id", "name", "description", "category",
              "priority", "due_date", "status"]

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(tasks)

def add_task():
    tasks = load_tasks()

    print("\n===== ADD NEW TASK =====")

    task_id = str(len(tasks) + 1)

    name = input("Enter task name: ")
    description = input("Enter description: ")
    category = input("Enter category: ")

    print("Priority: High / Medium / Low")
    while True:
        priority = input("Enter priority (High/Medium/Low): ").capitalize()

        if priority in ["High", "Medium", "Low"]:
            break

        print("Invalid priority! Please try again.")

    while True:
        due_date = input("Enter due date (DD-MM-YYYY): ")

        try:
           datetime.strptime(due_date, "%d-%m-%Y")
           break

        except ValueError:
           print("Invalid date! Please enter DD-MM-YYYY.")

    print("Status: Pending / In Progress / Completed")
    while True:
      status = input("Enter status (Pending/In Progress/Completed): ").title()

      if status in ["Pending", "In Progress", "Completed"]:
       break

    print("Invalid status! Please try again.")

    task = {
        "id": task_id,
        "name": name,
        "description": description,
        "category": category,
        "priority": priority,
        "due_date": due_date,
        "status": status
    }

    tasks.append(task)
    save_tasks(tasks)

    print("\nTask added successfully!")

def view_tasks():
    tasks = load_tasks()

    print("\n========== ALL TASKS ==========")

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print("\nTask ID:", task["id"])
        print("Name:", task["name"])
        print("Description:", task["description"])
        print("Category:", task["category"])
        print("Priority:", task["priority"])
        print("Due Date:", task["due_date"])
        print("Status:", task["status"])
        print("------------------------------")

def update_task():
    tasks = load_tasks()

    task_id = input("Enter Task ID to update: ")

    for task in tasks:
        if task["id"] == task_id:

            print("\n1. Update Task Name")
            print("2. Update Priority")
            print("3. Update Due Date")
            print("4. Update Status")

            choice = input("Enter your choice: ")

            if choice == "1":
                task["name"] = input("Enter new task name: ")

            elif choice == "2":
                task["priority"] = input("Enter new priority: ").capitalize()

            elif choice == "3":
                task["due_date"] = input("Enter new due date: ")

            elif choice == "4":
                task["status"] = input("Enter new status: ").title()

            else:
                print("Invalid choice!")
                return

            save_tasks(tasks)
            print("Task updated successfully!")
            return

    print("Task not found!") 

def delete_task():
    tasks = load_tasks()

    task_id = input("Enter Task ID to delete: ")

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)

            print("Task deleted successfully!")
            return

    print("Task not found!")

def search_task():
    tasks = load_tasks()

    search_name = input("Enter task name to search: ").lower()

    found = False

    for task in tasks:
        if search_name in task["name"].lower():

            print("\nTask Found!")
            print("Task ID:", task["id"])
            print("Name:", task["name"])
            print("Category:", task["category"])
            print("Priority:", task["priority"])
            print("Due Date:", task["due_date"])
            print("Status:", task["status"])

            found = True

    if not found:
        print("Task not found!")