def todo_list():
    tasks = []
    print("📝 To-Do List Manager")
    print("Commands: add, remove, show, quit")

    while True:
        command = input("\nEnter command: ").strip().lower()

        if command == "add":
            task = input("Enter task: ")
            tasks.append(task)
            print(f"Added: {task}")

        elif command == "remove":
            if not tasks:
                print("No tasks to remove.")
                continue
            for i, t in enumerate(tasks):
                print(f"{i+1}. {t}")
            try:
                num = int(input("Enter task number to remove: "))
                removed = tasks.pop(num - 1)
                print(f"Removed: {removed}")
            except (ValueError, IndexError):
                print("Invalid task number.")

        elif command == "show":
            if not tasks:
                print("No tasks yet.")
            else:
                for i, t in enumerate(tasks):
                    print(f"{i+1}. {t}")

        elif command == "quit":
            print("Goodbye!")
            break

        else:
            print("Unknown command. Try: add, remove, show, quit")

if __name__ == "__main__":
    todo_list()
