import json
import os
from colorama import Fore, Style, init
from tasks.task import Task

init(autoreset=True)

PRIORITY_COLORS = {
    "high": Fore.RED,
    "medium": Fore.YELLOW,
    "low": Fore.GREEN
}


class TaskManager:
    def __init__(self, filepath="data/tasks.json"):
        self.filepath = filepath
        self.tasks = []
        self.load()

    def save(self):
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=4)

    def load(self):
        if not os.path.exists(self.filepath):
            return
        with open(self.filepath, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            if not content:
                return
            self.tasks = [Task.from_dict(item) for item in json.loads(content)]

    def add_task(self, title, priority="medium"):
        task = Task(title, priority)
        self.tasks.append(task)
        self.save()

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
            self.save()
        else:
            print(Fore.RED + "Invalid task index.")

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].done = True
            self.save()
        else:
            print(Fore.RED + "Invalid task index.")

    def list_tasks(self, filter_by=None):
        filtered_tasks = self.tasks
        if filter_by == "done":
            filtered_tasks = [task for task in self.tasks if task.done]
        elif filter_by == "pending":
            filtered_tasks = [task for task in self.tasks if not task.done]

        if not filtered_tasks:
            print(Fore.CYAN + "No tasks available.")
            return
        for i, task in enumerate(filtered_tasks):
            status = "Done" if task.done else "Not Done"
            color = PRIORITY_COLORS.get(task.priority, Fore.WHITE)
            done_style = Style.DIM if task.done else ""
            print(
                f"{done_style}{color}{i + 1}. [{status}] {task.title} ({task.priority}) - Created: {task.created_at}")

    def state(self):
        total = len(self.tasks)
        done = sum(1 for task in self.tasks if task.done)
        pending = total - done
        high = sum(1 for task in self.tasks if task.priority ==
                   "high" and not task.done)

        print(Fore.CYAN + f"Total tasks: {total}")
        print(Fore.GREEN + f"Completed tasks: {done}")
        print(Fore.YELLOW + f"Pending tasks: {pending}")
        print(Fore.RED + f"High priority tasks: {high}")
