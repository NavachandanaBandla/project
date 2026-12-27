tasks = []

def show_tasks():
    if not tasks:
        print("No tasks yet.")
        return

    for number, task in enumerate(tasks, start=1):
        status = "✓" if task["done"] else " "
        print(f"{number}. [{status}] {task['name']}")

while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Mark task complete")
    print("4. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter a task: ").strip()
        if name:
            tasks.append({"name": name, "done": False})
            print("Task added.")

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()
        try:
            number = int(input("Task number to complete: "))
            if 1 <= number <= len(tasks):
                tasks[number - 1]["done"] = True
                print("Task completed.")
            else:
                print("That task number does not exist.")
        except ValueError:
            print("Please enter a number.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Please choose 1, 2, 3, or 4.")
