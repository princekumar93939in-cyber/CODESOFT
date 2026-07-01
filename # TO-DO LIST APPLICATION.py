# tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        task = input("Enter Task: ")
        tasks.append(task)
        print("Task Added Successfully.")

    elif choice == "2":
        if len(tasks) == 0:
            print("No Task Found.")
        else:
            print("\nYour Tasks")
            count = 1
            for i in tasks:
                print(str(count) + ". " + i)
                count = count + 1

    elif choice == "3":
        if len(tasks) == 0:
            print("No Task Available.")
        else:
            count = 1
            for i in tasks:
                print(str(count) + ". " + i)
                count = count + 1

            num = int(input("Enter Task Number: "))

            if num >= 1 and num <= len(tasks):
                new_task = input("Enter New Task: ")
                tasks[num - 1] = new_task
                print("Task Updated.")
            else:
                print("Invalid Number.")

    elif choice == "4":
        if len(tasks) == 0:
            print("No Task Available.")
        else:
            count = 1
            for i in tasks:
                print(str(count) + ". " + i)
                count = count + 1

            num = int(input("Enter Task Number: "))

            if num >= 1 and num <= len(tasks):
                tasks.pop(num - 1)
                print("Task Deleted.")
            else:
                print("Invalid Number.")

    elif choice == "5":
        print("Thank You")
        break

    else:
        print("Wrong Choice")