Simple To-Do List Application
Overview
The Simple To-Do List is a Python-based application designed to manage daily tasks efficiently via a Command Line Interface (CLI). It allows users to:

View their current list of tasks.

Add new tasks to the list.

Remove completed or unwanted tasks by their specific number.

This system uses Python lists to temporarily store information about tasks during the runtime of the program, making it extremely lightweight and fast to execute.

Features
View Tasks: Displays a numbered list of all tasks currently pending. If the list is empty, it notifies the user.

Add Task: Allows users to input a new task description. It includes validation to ensure empty tasks are not added.

Remove Task: Handles the deletion of tasks. It checks if the list is empty, verifies if the entered task number is valid, and handles errors (exception handling) if non-numeric characters are entered.

User Interface: Provides a clean, repetitive menu (-----) to guide the user through options until they choose to exit.

Technologies/Tools Used
Python 3.x: Programming language used for building the logic and interface.

Python Lists: Used as the primary data structure to store tasks dynamically in memory.

Input/Output Operations: Standard Python input() and print() functions are used for user interaction.

Steps to Install & Run the Project
Install Python: Ensure you have Python 3.x installed on your machine. If not, you can download it from Python's official website.

Clone or Download the Project: Clone the repository using Git or download the source code.

Save the code into a file named todo.py.

Run the Program: Open your terminal or command prompt, navigate to the folder containing the file, and run the following command:

Bash

python todo.py
Instructions for Testing
Viewing Tasks:

Run the program and choose option 1 ("View Tasks").

Expected Output: If tasks exist, they will be listed (e.g., 1 . Buy Milk). If no tasks exist, it will display No tasks!.

Adding a Task:

Choose option 2 ("Add Task").

Enter the task description (e.g., "Complete Assignment") when prompted.

Expected Output: The system will confirm Task added successfully!!. You can verify this by using Option 1 again.

Removing a Task:

Choose option 3 ("Remove Task").

The system will show your current list. Enter the number corresponding to the task you want to delete.

Expected Output: The system will display Removed: [Task Name].

Note: If you enter an invalid number or a letter, the system will display Invalid number ! ! or Enter a valid number.

Exiting the Program:

Choose option 4 ("Exit").

Expected Output: The program will display Goodbyees and terminate the script.
