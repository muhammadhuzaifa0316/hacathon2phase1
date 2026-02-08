# Quickstart Guide: Console Todo Application

## Overview
This guide provides instructions for setting up and running the in-memory Python console Todo application.

## Prerequisites
- Python 3.13+ installed on your system
- Basic familiarity with command-line interfaces

## Setup Instructions

1. Clone or download the project repository
2. Navigate to the project directory in your terminal
3. Ensure you have Python 3.13+ installed by running:
   ```
   python --version
   ```

## Running the Application

1. From the project root directory, run:
   ```
   python src/cli/main.py
   ```

2. The application will start and display a menu with available options:
   - Add a new todo
   - View all todos
   - Update a todo
   - Mark a todo as complete/incomplete
   - Delete a todo
   - Exit the application

## Using the Application

### Adding a Todo
1. Select "Add Todo" from the menu
2. Enter the title for your new todo
3. The system will create the todo with a unique ID and "incomplete" status

### Viewing Todos
1. Select "View Todos" from the menu
2. The system will display all todos with their ID, title, and completion status

### Updating a Todo
1. Select "Update Todo" from the menu
2. Enter the ID of the todo you want to update
3. Enter the new title for the todo

### Marking Complete/Incomplete
1. Select "Mark Todo Complete" or "Mark Todo Incomplete" from the menu
2. Enter the ID of the todo you want to update
3. The system will update the completion status accordingly

### Deleting a Todo
1. Select "Delete Todo" from the menu
2. Enter the ID of the todo you want to delete
3. Confirm the deletion when prompted

## Important Notes
- All data is stored in memory only and will be lost when the application exits
- The application does not persist data to files or databases
- Each session starts with an empty todo list
- Invalid inputs will result in error messages and prompts to retry