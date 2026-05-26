
# Data storage layer is this!

my_tasks = []
task_id_counter = 0

def add_task(task_name):
    global task_id_counter
    task = {
        "id" : task_id_counter,
        "task" : task_name
    }

    my_tasks.append(task)
    print("-" * 30)
    print(f"Task added: {task_name} with id {task_id_counter}.")
    print("-" * 30)
    task_id_counter += 1



def view_tasks():
    print("-" * 30)
    print("Tasks in the to-do list :")
    print("-" * 30)
    if not my_tasks:
        print("No task found in the to-do list.")
    else:
        for index, task in enumerate(my_tasks, start=1):
            print("-" * 30)
            print(f"{index} . {task['task']}")
            print("-" * 30)

def main():

    print("The to-do list application is running...")


    while True:
        print("\nMenu:")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            task_name = input("Enter the task name: ").strip()
            if task_name:
                add_task(task_name)
            else:
                print("You must enter a task name. Thank YOu!")
        elif choice == '2':
            view_tasks()

        elif choice == '3':
            print("That's it. Fin!")
            break
        else:
            print("Enter a valid choice only 1, 2, or 3. Thank you!")


if __name__ == "__main__":
    main()