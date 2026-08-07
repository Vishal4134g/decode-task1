def display_menu():
    print("\n" + "=" * 25)
    print("      TASK MANAGER      ")
    print("=" * 25)
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Exit")
    print("=" * 25)


def task_manager():
    # List to store user tasks
    tasks = []

    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            print("\n--- YOUR TASKS ---")
            if not tasks:
                print("Your task list is empty!")
            else:
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")

        elif choice == "2":
            new_task = input("\nEnter the task name: ").strip()
            if new_task:
                tasks.append(new_task)
                print(f"✓ Task '{new_task}' added successfully!")
            else:
                print("Task name cannot be blank.")

        elif choice == "3":
            print("\n Goodbye! have a good day! 👋")
            break

        else:
            print("Invalid option! Please enter 1, 2, or 3.")


# Run the program
if __name__ == "__main__":
    task_manager()