tasks = []

while True:
    print("\nTodo App")
    print("1. Add task")
    print("2.view tasks")
    print("3. Exit")
    print("4. Delete task")

    choice = input("Choose option: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added.")
    elif choice == "2":
        print("Your Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
            
    elif choice == "3":
        break
    elif choice == "4":
        task_num = int(input("Enter task number: "))
        if 0< task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            print("Removed:", removed)
        else:
            print("Invalid task number.")
    else:
        print("Invalid choice.")
