tasks = []
while True:
    print("\nTo-Do List Menu")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        task = input("Enter the task: ")
        tasks.append({
            "name": task,
            "status": "Pending"
        })
        print("Task added!")
    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nTasks:")
            for i in range(len(tasks)):
                print(f"{i+1}. {tasks[i]['name']} - {tasks[i]['status']}")
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nTasks:")
            for i in range(len(tasks)):
                print(f"{i+1}. {tasks[i]['name']} - {tasks[i]['status']}")

            num = int(input("Enter task number to complete: "))

            if 1 <= num <= len(tasks):
                tasks[num - 1]["status"] = "Completed"
                print("Task marked as completed!")
            else:
                print("Invalid task number.")
    elif choice == "4":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nTasks:")
            for i in range(len(tasks)):
                print(f"{i+1}. {tasks[i]['name']} - {tasks[i]['status']}")

            num = int(input("Enter task number to delete: "))

            if 1 <= num <= len(tasks):
                tasks.pop(num - 1)
                print("Task deleted!")
            else:
                print("Invalid task number.")
    elif choice == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid choice.")