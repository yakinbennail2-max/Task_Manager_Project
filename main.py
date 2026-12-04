# Task Manager Program
print("Welcome to Task Manager")
tasks = []

while True:
    print("\n===== TASK MANAGER =====")
    print("1. Add Task")
    print("2. Display Tasks")
    print("3. Search Task")
    print("4. Edit Task")
    print("5. Delete Task")
    print("6.Mark Task as completed")
    print("0. Exit")

    choice = input("Choose an option: ")
    if choice == "0":
        print("Goodbye!")
        break
    elif choice == "1":
        task = input("Enter task title: ")

        if task.strip() == "":
            print("Task title cannot be empty.")
        else:
            tasks.append({
                "title": task,
                "completed": False
            })

            print("Task added successfully.")
    elif choice == "2":

        if len(tasks) == 0:
            print("No tasks found.")
        else:
            print("\nTasks:")

            for index, task in enumerate(tasks, start=1):

                status = "Completed" if task["completed"] else "Pending"

                print(f"{index}. {task['title']} [{status}]")
    elif choice == "3":

        keyword = input("Enter keyword: ")

        found = False

        for task in tasks:
            if keyword.lower() in task["title"].lower():
                print(task["title"])
                found = True

        if not found:
            print("No matching tasks found.")
    elif choice == "4":

        if len(tasks) == 0:
            print("No tasks available.")

        else:
            print("\nTasks:")

        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task['title']}")

        task_number = int(input("Enter task number to edit: "))

        if 1 <= task_number <= len(tasks):

            new_title = input("Enter new task title: ")

            if new_title.strip() == "":
                print("Task title cannot be empty.")

            else:
                tasks[task_number - 1]["title"] = new_title
                print("Task updated successfully.")

        else:
            print("Invalid task number.")
    elif choice == "5":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nTasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task['title']}")
        task_number = int(input("Enter task number to delete: "))
        if 1 <= task_number <= len(tasks):
            deleted_task = tasks.pop(task_number - 1)
            print(f"Task '{deleted_task}' deleted successfully.")
        else:
            print("Invalid task number.")
    elif choice == "6":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nTasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task['title']}")
        task_number = int(input("Enter task number to mark as completed: "))
        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1]["completed"] = True
            print("Task marked as completed.")
        else:
            print("Invalid task number.")
    else:
        print("Invalid option. Try again.")
