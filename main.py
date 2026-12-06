from task_manager import add_task, view_tasks, update_task, delete_task, search_task
from analysis import productivity_report
from charts import generate_charts
 

while True:

    print("\n========================================")
    print("     PRODUCTIVITY MANAGEMENT SYSTEM")
    print("========================================")

    print("1. Add New Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Productivity Report")
    print("7. Generate Charts")
    print("8. Exit")

    print("========================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        update_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        search_task()

    elif choice == "6":
        productivity_report()

    elif choice == "7":
        generate_charts()

    elif choice == "8":
        print("Thank you for using Productivity Manager!")
        break

    else:
        print("This feature will be added soon.")