def dislay_menu():
    print("\nTo Do List")
    print("1.View a task")
    print("2.Add a task")
    print("3.Remove a task")
    print("4.Exit")

def view_task(tasks):
    if not tasks:
        print("No tasks to show")
    else:
        print("\nTasks are below")
        for i ,task in enumerate(task,start=1):
            print(f"{i}.{task}")

def Add_task(tasks):
    task=input("Enter tasks: ")
    tasks.append(task)
    print(f"{task} added successfully")

def Remove_task(tasks):
    view_task(tasks)
    if tasks:
        try:
            index=int(input("Enter the task number you want to delete: "))
            if 1<=index<=len(tasks):
                remove=tasks.pop(index-1)
                print(f"{remove} Removed successfully")
            else:
                print("Invalid index")
        except ValueError:
            print("Enter a valid number")

def main():
    tasks=[]
    while True:
        dislay_menu()
        choice=input("Enter your choice(1-4): ")
        if choice=="1":
            view_task(tasks)
        elif choice=="2":
            Add_task(tasks)
        elif choice=="3":
            Remove_task(tasks)
        elif choice=="4":
            print("Exited.Good Bye!")
        else:
            print("Error")

if __name__=="__main__":
    main()
