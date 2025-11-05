def show_tasks():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
            if not tasks:
                print("No tasks yet!")
            else:
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task.strip()}")
    except FileNotFoundError:
        print("No tasks found!")

def add_task(task):
    with open("tasks.txt", "a") as file:
        file.write(task + "\n")
    print("Task added!")

def delete_task(task_num):
    with open("tasks.txt", "r") as file:
        tasks = file.readlines()
    if 0 < task_num <= len(tasks):
        del tasks[task_num - 1]
        with open("tasks.txt", "w") as file:
            file.writelines(tasks)
        print("Task deleted!")
    else:
        print("Invalid task number!")

while True:
    print("\n1. View Tasks\n2. Add Task\n3. Delete Task\n4. Exit")
    choice = input("Choose an option: ")
    if choice == "1":
        show_tasks()
    elif choice == "2":
        task = input("Enter task: ")
        add_task(task)
    elif choice == "3":
        num = int(input("Enter task number to delete: "))
        delete_task(num)
    elif choice == "4":
        break
    else:
        print("Invalid choice!")
