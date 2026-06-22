import os
import time
from colorama import Fore, Style
from tasks.task_manager import TaskManager


def main():
    task_manager = TaskManager()

    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        space = "-" * 30
        print(Fore.CYAN + space + "\n      ** Task Manager **\n" + space)
        print("1- List tasks\n" + space)
        print("2- Add task\n" + space)
        print("3- Remove task\n" + space)
        print("4- Complete task\n" + space)
        print("5- Filter tasks\n" + space)
        print("6- Statistics\n" + space)
        print("7- Exit\n" + space)

        choice = input("Choose an option: ").strip()

        if choice == '1':
            os.system('cls' if os.name == 'nt' else 'clear')
            task_manager.list_tasks()
            time.sleep(3)

        elif choice == '2':
            title = input("Enter task title: ").strip()
            if not title:
                print(Fore.RED + "Task title cannot be empty.")
                continue
            priority = input(
                "Enter task priority (high, medium, low): ").strip().lower()
            proirity_mapping = {"high": "high",
                                "medium": "medium", "low": "low"}
            priority = proirity_mapping.get(priority, "medium")
            task_manager.add_task(title, priority)
            print(Fore.GREEN + "Task added successfully.")
            time.sleep(2)

        elif choice == '3':
            os.system('cls' if os.name == 'nt' else 'clear')
            task_manager.list_tasks()
            try:
                index = int(input("Enter task index to remove: ")) - 1
                task_manager.remove_task(index)
                print(Fore.GREEN + "Task removed successfully.")
            except ValueError:
                print(Fore.RED + "Invalid input. Please enter a valid number.")
            time.sleep(2)

        elif choice == '4':
            os.system('cls' if os.name == 'nt' else 'clear')
            task_manager.list_tasks()
            try:
                index = int(input("Enter task index to complete: ")) - 1
                task_manager.complete_task(index)
                print(Fore.GREEN + "Task marked as completed.")
            except ValueError:
                print(Fore.RED + "Invalid input. Please enter a valid number.")
            time.sleep(2)

        elif choice == '5':
            os.system('cls' if os.name == 'nt' else 'clear')
            print(Fore.CYAN + "Filter by:")
            print("1- Completion status")
            print("2- Pending tasks")
            f = input("Choose an option: ").strip()
            if f == '1':
                task_manager.list_tasks(filter_by="done")
            elif f == '2':
                task_manager.list_tasks(filter_by="pending")
            else:
                print(Fore.RED + "Invalid choice.")
            time.sleep(3)

        elif choice == '6':
            os.system('cls' if os.name == 'nt' else 'clear')
            task_manager.state()
            time.sleep(3)

        elif choice == '7':
            print(Fore.YELLOW + "Exiting Task Manager. Goodbye!")
            time.sleep(1)
            break
        else:
            print(Fore.RED + "Invalid choice. Please try again.")
            time.sleep(2)


if __name__ == "__main__":
    main()
