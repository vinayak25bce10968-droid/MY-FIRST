Project Statement: Simple To-Do List
Problem Statement
Relying on memory or scattered scraps of paper to manage daily responsibilities is unreliable and often leads to forgotten tasks. Complex project management software can be overwhelming for simple personal use. There is a need for a straightforward, distraction-free digital tool that allows users to quickly list, view, and eliminate tasks to improve daily productivity and organization.

Scope of the Project
Develop a lightweight command-line interface (CLI) application for task management.

Utilize Python lists to maintain a dynamic record of tasks during the application runtime.

Provide essential functionalities such as viewing the current list, adding new items, and removing completed tasks.

Implement robust error handling to manage invalid user inputs (e.g., non-numeric selections).

Create a continuous loop interface that keeps the application running until the user chooses to exit.

Target Users
Students and Professionals who need a quick, no-nonsense way to track immediate daily goals.

Python Beginners looking for a clear example of CRUD (Create, Read, Delete) logic and list manipulation.

Minimalists who prefer text-based tools over graphical interfaces for speed and simplicity.

High-Level Features
Task Visualization: Displays a clear, numbered list of all pending tasks to give the user an immediate overview of their workload.

Add Task: Allows the user to input text descriptions for new tasks and dynamically appends them to the list.

Remove Task: Enables the deletion of specific tasks by selecting their corresponding list number, with built-in checks for valid range.

Input Validation: Prevents the addition of empty tasks and handles errors gracefully if a user enters text instead of numbers during deletion.

Interactive Menu: Provides a user-friendly, text-based navigation system that persists until the user explicitly selects the "Exit" option.