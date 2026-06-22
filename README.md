# Task Manager

A command-line Python tool to manage daily tasks with priority levels and persistent storage. Built as a learning project to practice Python OOP and file handling.

## What it does

It lets you add tasks with a priority level (high, medium, or low), mark them as complete, and delete them. Tasks are saved automatically to a JSON file so nothing is lost between sessions. You can also filter tasks by status, view creation dates, and see a quick statistics summary showing how many tasks are completed, pending, or high priority.

## Project structure

The project is organized into separate classes, each with a single responsibility.

`task.py` contains theer

A coclass, which represents a single task with its title, priority, completion status, and creation date.storage. Built as acontains theer

A command-lclass, which handles the full task list, including adding, deleting, completing, filtering, and saving to JSON.uilt as a lis the interactive menu that ties everything together.

## Technologies used

Python 3, theersistent stlibrary for colored terminal output, and Python's built-in tasks w# Task# Task M andsk Manager

modules.

## How to run it

Clone the repository, install the dependency, and run the program:

```bash
git clone https://github.com/a7ril/task-manager.git
cd task-manager
pip install colorama
python main.py
Then follow the on-screen menu to manage your tasks.
Example
=== Task Manager ===
1. View all tasks
2. Add task
3. Complete task
4. Delete task
5. Filter tasks
6. Statistics
7. Exit

Choose an option: 2
Task title: Buy groceries
Priority: (1) High  (2) Medium  (3) Low
Choose: 1
Task added.
Tasks are color-coded by priority, red for high, yellow for medium, and green for low. Completed tasks appear dimmed so the active ones stand out.
What I learned
This project was built step by step as a hands-on practice in Python classes and object-oriented design, reading and writing JSON files for persistent storage, handling user input and edge cases in a CLI, and organizing a project across multiple files and packages.
Possible next steps
Adding due dates with overdue warnings, exporting tasks to a CSV file, and building a simple GUI version.
Author
Built by Shouq as part of an ongoing journey into Python.