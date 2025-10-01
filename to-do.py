tasks = []

while True:
    print("........To-Do List Menu........")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

    choice = input("Enter your choice :  ")

    if choice == "1":
        task = input("Enter a new task  :  ")
        tasks.append(task)
        print("Task added ")

    elif choice == "2":
        if not tasks:
            print("No tasks yet!")
        else:
            print("Your tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == "3":
        if not tasks:
            print("No tasks to remove.")
        else:
            task = input("Enter the task to remove  :   ")
            if task in tasks:
                tasks.remove(task)
                print("Task removed ")
            else:
                print("Task not found ")

    elif choice == "4":
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice.")