from manager import TodoManager


manager = TodoManager()


while True:

    print("\n===== TO-DO LIST MANAGER =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. View Pending Tasks")
    print("6. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        manager.view_tasks()
    
    elif choice == "2":
        description = input("Enter task description: ").strip()
        priority = input("Enter priority (Low/Medium/High): ").strip()

        if description:
            manager.add_task(description, priority)

        else:
            print("Description cannot be empty.")

    elif choice == "3":

        try:
            number = int(input("Enter task number: "))
            manager.complete_task(number)

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "4":

        try:
            number = int(input("Enter task number to delete: "))
            manager.delete_task(number)

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "5":
        manager.show_pending_tasks()

    elif choice == "6":
        print("Goodbye.")
        break

    else:
        print("Invalid choice.")