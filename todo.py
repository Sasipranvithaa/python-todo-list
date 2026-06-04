def show_menu():
    print("\n" + "="*30)
    print("      🎯 PYTHON TODO LIST")
    print("="*30)
    print("1. View Tasks")
    print("2. Add a Task")
    print("3. Mark Task as Completed")
    print("4. Delete a Task")
    print("5. Exit")
    print("="*30)

def todo_app():
    tasks = [] # List to store our tasks
    
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()
        
        if choice == "1":
            if not tasks:
                print("\n📂 Your todo list is completely empty!")
            else:
                print("\n📋 YOUR TASKS:")
                for index, task in enumerate(tasks, start=1):
                    status = "✅" if task["completed"] else "❌"
                    print(f"{index}. [{status}] {task['title']}")
                    
        elif choice == "2":
            title = input("\nEnter the task description: ").strip()
            if title:
                tasks.append({"title": title, "completed": False})
                print(f"➕ Task '{title}' added successfully!")
            else:
                print("⚠️ Task description cannot be empty.")
                
        elif choice == "3":
            if not tasks:
                print("\n📂 No tasks available to complete.")
            else:
                try:
                    task_num = int(input("\nEnter the task number to complete: "))
                    if 1 <= task_num <= len(tasks):
                        tasks[task_num - 1]["completed"] = True
                        print(f"🎯 Task {task_num} marked as completed!")
                    else:
                        print("⚠️ Invalid task number.")
                except ValueError:
                    print("⚠️ Please enter a valid number.")
                    
        elif choice == "4":
            if not tasks:
                print("\n📂 No tasks available to delete.")
            else:
                try:
                    task_num = int(input("\nEnter the task number to delete: "))
                    if 1 <= task_num <= len(tasks):
                        removed = tasks.pop(task_num - 1)
                        print(f"🗑️ Removed task: '{removed['title']}'")
                    else:
                        print("⚠️ Invalid task number.")
                except ValueError:
                    print("⚠️ Please enter a valid number.")
                    
        elif choice == "5":
            print("\n👋 Thank you for using Python Todo List. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice! Please select a number between 1 and 5.")

# This ensures the app runs when executing the script
if __name__ == "__main__":
    todo_app()
