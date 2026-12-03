def load_tasks():
    tasks = []

    try:
        with open("tasks.txt","r",encoding="utf-8") as file:
            for line in file:
                task = line.strip()
                if task:
                 tasks.append(task)
    except FileNotFoundError:
        return[]
    
    return tasks                
def save_tasks(tasks):
    with open("tasks.txt","w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")

def show_tasks(tasks):
    if not tasks:
        print("No tasks saved yet")
        return

    print("Your study tasks:")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}.{task}")

def main():
    tasks = load_tasks()


    while True:
        print("\nStudy Task Tracker")
        print("1. Add a task")
        print("2. Show tasks")
        print("3. Quit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            task = input("Enter a study task:").strip()
            if task:
                tasks.append(task)
                save_tasks(tasks)
                print("Task Saved.")
            else:
                print("A task cannot be empty.")
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            print("Goodbye.")
            break    
        else:
            print("Choose 1,2 or 3.")

if __name__ == "__main__":
    main()