tasks = []
next_task_number = 1


def add_task():
    global next_task_number

    title = input("Task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return

    tasks.append({"number": next_task_number, "title": title})
    next_task_number += 1
    print("Task added successfully.")


def display_tasks():
    if not tasks:
        print("No tasks yet.")
        return

    print("\nYour tasks:")
    for task in tasks:
        print(f"{task['number']}. {task['title']}")


def main():
    while True:
        print("\n=== TASK MANAGER ===")
        print("1. Add a task   2. Display tasks   0. Exit")
        choice = input("Your choice: ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            display_tasks()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 0.")


if __name__ == "__main__":
    main()