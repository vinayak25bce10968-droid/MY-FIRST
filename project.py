def todo():
    l1 = []
    
    while True:
        print("\n" + "-" * 30)
        print("SIMPLE TO-DO LIST:-")
        print("=" * 30)
        print("1) View Tasks")
        print("2) Add Task")
        print("3) Remove Task")
        print("4) Exit")
        print("-" * 30)
        
        c = input("Choose option(1-4): ")
        
        if c == '1':
            print("\nYour  Tasks:")
            if not l1:
                print("No tasks!")
            else:
                for i, task in enumerate(l1, 1):
                    print(i,".", task)
        
        elif c == '2':
            task = input("Enter  tasks: ").strip()
            if task:
                l1.append(task)
                print("Task  added  successfully!!")
            else:
                print("Tasks  cannot be empty")
        
        elif c == '3':
            if not l1:
                print("No  tasks to remove")
            else:
                print("\nYour Tasks:")
                for i, task in enumerate(l1, 1):
                    print(i,".",task)
                
                try:
                    num = int(input("Enter task number to remove:-"))
                    if 1 <= num <= len(l1):
                        removed = l1.pop(num - 1)
                        print("Removed: ",removed)
                    else:
                        print("Invalid number ! ! ")
                except:
                    print("Enter a valid number ")
        
        elif c == '4':
            print("Goodbyees")
            break
        
        else:
            print("Invalid choice ! Enter 1-4")

todo()