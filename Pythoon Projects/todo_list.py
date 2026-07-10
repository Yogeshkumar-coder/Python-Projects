# Initialize an empty list to store our tasks
todo_list = []

print("--- Welcome to Your Python To-Do List ---")

while True:
    # 1. Display the Menu Options
    print("\nMenu Options:")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Mark a task as completed")
    print("4. Delete a task")
    print("5. Exit program")
    
    choice = input("Choose an option (1-5): ").strip()
    
    # 2. View Tasks
    if choice == "1":
        if not todo_list:
            print("\nYour to-do list is empty!")
        else:
            print("\nYour Active Tasks:")
            # enumerate helps us display 1-based index numbers to the user
            for index, task in enumerate(todo_list, start=1):
                status = "[✓]" if task["completed"] else "[ ]"
                print(f"{index}. {status} {task['name']}")
                
    # 3. Add a Task
    elif choice == "2":
        task_name = input("Enter the task description: ").strip()
        if task_name:
            # We store each task as a dictionary to track its status
            todo_list.append({"name": task_name, "completed": False})
            print(f"Task '{task_name}' added successfully!")
        else:
            print("Task name cannot be empty.")
            
    # 4. Mark Task as Completed
    elif choice == "3":
        if not todo_list:
            print("\nNo tasks to complete!")
            continue
            
        try:
            task_num = int(input("Enter the task number to mark complete: "))
            if 1 <= task_num <= len(todo_list):
                todo_list[task_num - 1]["completed"] = True
                print(f"Task {task_num} marked as complete!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")
            
    # 5. Delete a Task
    elif choice == "4":
        if not todo_list:
            print("\nNo tasks to delete!")
            continue
            
        try:
            task_num = int(input("Enter the task number to delete: "))
            if 1 <= task_num <= len(todo_list):
                removed_task = todo_list.pop(task_num - 1)
                print(f"Removed task: '{removed_task['name']}'")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")
            
    # 6. Exit Program
    elif choice == "5":
        print("\nGoodbye! Stay productive!")
        break
        
    else:
        print("Invalid option. Please choose between 1 and 5.")