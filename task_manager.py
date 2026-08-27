def show_menu():

    print("0. MENU:")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. View Completed Tasks")
    print("5. Update Task")
    print("6. Delete Task")
    print("7. Exit")


def show_tasks(): 
    for number,task in enumerate(tasks,start=1):
         print(number,".",task)



print("Task Manager")
print("Plan it. Do it. Done.")

tasks=[]
completed_tasks=[]

show_menu()



while True:
    try:
        choice=int(input("Please enter your choice (for the menu 0 )/1/2/3/4/5/6/7 :"))

    except ValueError:
        print("Please enter a valid menu number. ")
        continue

    if choice==0:
        show_menu()
    
    elif choice==1:
        new_task=input("Please add your task:")
        if new_task=="0":
            show_menu()
            
        else: 
            tasks.append(new_task)

    elif choice==2:
        show_tasks()

    elif choice==3:
        try:
            show_tasks()
            complete=int(input("Which task do you want to complete? Enter the number :")) 

        except ValueError:
            print("Please enter a valid task number.")
            continue

        if complete==0:
            show_menu()

        elif complete < 1 or complete> len(tasks): 
            print("Invalid task number. Please try again.")  

        else:
            for number,task in enumerate(tasks,start=1):
                if number==complete:
                   completed_tasks.append(task)
                   tasks[number-1]=task + "-Completed"
                   print("Great job! Task completed!")

            
    elif choice==4:
        for completed_t in completed_tasks:
            print(completed_t)       


    elif choice==5:
        try:
            show_tasks()
            update=int(input("Which task do you want to update?  Enter the number : "))

        except ValueError:
            print("Please enter a valid task number.")
            continue

        if update==0:
            show_menu()

        elif update <1 or update> len(tasks):
            print("Invalid task number. Please try again.")   

        else:
             new_task=input("Please enter the new task :")

             for number,task in enumerate(tasks,start=1):
                 if update==number:
                     tasks[number -1]=new_task
                     print("Task updated successfully!")

    elif choice==6:  
        try:
            show_tasks()
            delete=int(input("Which task do you want to delete? Please enter the number :")) 

        except ValueError:
            print("Please enter a valid task number.")
            continue

        if delete==0:
            show_menu()

        elif delete <1 or delete> len(tasks):
            print("Invalid task number. Please try again.")    

        else:
            for number, task in enumerate(tasks,start=1):
                if delete==number:
                    tasks.pop(number-1)
                    print("Task deleted successfully!")


    elif choice==7:
         print("Task Manager closed. Goodbye!")

         break
    
    else:
            print("Invalid choice. Please try again.")