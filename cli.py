from task_manager import add_task, update_task, delete_task, mark_done, get_stats, get_all_tasks

def cli_mode():
    while True:
        print("\n--- TO-DO LIST (CLI) ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark as Done")
        print("6. Stats")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            tasks = get_all_tasks()
            if not tasks:
                print("No tasks yet!")
            for i, t in enumerate(tasks):
                status = "✅" if t["done"] else "❌"
                print(f"{i}. {t['title']} | Due: {t.get('due_date','No due')} | {t.get('priority')} | {status}")

        elif choice == "2":
            title = input("Enter task title: ")
            due = input("Enter due date (YYYY-MM-DD or leave blank): ") or None
            priority = input("Enter priority (Low/Medium/High): ") or "Medium"
            add_task(title, due, priority)

        elif choice == "3":
            index = int(input("Enter task number to update: "))
            title = input("New title (leave blank to skip): ") or None
            due = input("New due date (leave blank to skip): ") or None
            priority = input("New priority (leave blank to skip): ") or None
            update_task(index, title, due, priority)

        elif choice == "4":
            index = int(input("Enter task number to delete: "))
            delete_task(index)

        elif choice == "5":
            index = int(input("Enter task number to mark as done: "))
            mark_done(index)

        elif choice == "6":
            stats = get_stats()
            print(f"Total: {stats['total']} | Done: {stats['done']} | Pending: {stats['pending']}")

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")
