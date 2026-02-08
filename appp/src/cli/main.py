"""
Main CLI application for the Todo application.
"""

import sys
import os
from typing import Optional

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.todo import Todo
from services.todo_service import TodoService
from repositories.todo_repository import TodoRepository
from lib.validation import validate_todo_title, validate_todo_id
from lib.errors import ValidationError
from lib.logging_config import log_info, log_error, log_debug


class TodoAppCLI:
    """
    Command Line Interface for the Todo application.
    """
    
    def __init__(self):
        """Initialize the CLI application."""
        self.repository = TodoRepository()
        self.service = TodoService(self.repository)
        # Mapping of numeric inputs to commands
        self.menu_map = {
            '1': 'add',
            '2': 'view', 
            '3': 'update',
            '4': 'complete',
            '5': 'incomplete',
            '6': 'delete',
            '7': 'quit'
        }
    
    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Application!")
        print("Type 'help' for available commands.\n")
        
        while True:
            try:
                # Display the numbered menu
                self.display_menu()
                command = input("Enter your choice: ").strip().lower()
                
                # Normalize the input: if it's a number, map it to the corresponding command
                normalized_command = self.normalize_command(command)
                
                if normalized_command == 'quit':
                    print("Goodbye!")
                    break
                elif normalized_command == 'add':
                    self.handle_add_todo()
                elif normalized_command == 'view':
                    self.handle_view_todos()
                elif normalized_command == 'update':
                    self.handle_update_todo()
                elif normalized_command == 'complete':
                    self.handle_complete_todo()
                elif normalized_command == 'incomplete':
                    self.handle_incomplete_todo()
                elif normalized_command == 'delete':
                    self.handle_delete_todo()
                elif normalized_command == 'help':
                    self.show_help()
                else:
                    print(f"Unknown command: '{command}'. Please enter a number (1-7) or a command name.\n")
                    
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"An error occurred: {e}\n")
    
    def normalize_command(self, command):
        """Convert numeric input to corresponding command text."""
        # If the command is a number in our menu map, return the mapped command
        if command in self.menu_map:
            return self.menu_map[command]
        # Otherwise, return the command as-is (for text commands)
        return command
    
    def display_menu(self):
        """Display the numbered menu to the user."""
        print("Select an option:")
        print("  1. Add a new todo")
        print("  2. View all todos")
        print("  3. Update a todo")
        print("  4. Mark a todo as complete")
        print("  5. Mark a todo as incomplete")
        print("  6. Delete a todo")
        print("  7. Quit")
        print()
    
    def handle_add_todo(self):
        """Handle adding a new todo item."""
        try:
            title = input("Enter todo title: ").strip()
            
            if not validate_todo_title(title):
                print("Invalid title. Title must be 1-255 characters and not empty.\n")
                return
            
            todo = self.service.add_todo(title)
            print(f"Added todo: '{todo.title}' with ID {todo.id}\n")
            
        except Exception as e:
            print(f"Error adding todo: {e}\n")
    
    def handle_view_todos(self):
        """Handle viewing all todo items."""
        todos = self.service.get_all_todos()
        
        if not todos:
            print("No todos found.\n")
            return
        
        print("Current todos:")
        for todo in todos:
            status = "✓" if todo.completed else "○"
            print(f"  [{status}] {todo.id}: {todo.title}")
        print()
    
    def handle_update_todo(self):
        """Handle updating a todo item."""
        try:
            id_input = input("Enter todo ID to update: ").strip()
            
            if not validate_todo_id(id_input):
                print("Invalid ID. Please enter a positive integer.\n")
                return
            
            todo_id = int(id_input)
            todo = self.service.get_todo_by_id(todo_id)
            
            if not todo:
                print(f"No todo found with ID {todo_id}.\n")
                return
            
            new_title = input(f"Enter new title for todo {todo_id} (current: '{todo.title}'): ").strip()
            
            if not validate_todo_title(new_title):
                print("Invalid title. Title must be 1-255 characters and not empty.\n")
                return
            
            updated_todo = self.service.update_todo(todo_id, new_title)
            if updated_todo:
                print(f"Updated todo {todo_id} to '{updated_todo.title}'\n")
            else:
                print(f"Failed to update todo {todo_id}\n")
                
        except ValueError:
            print("Invalid ID. Please enter a valid integer.\n")
        except Exception as e:
            print(f"Error updating todo: {e}\n")
    
    def handle_complete_todo(self):
        """Handle marking a todo as complete."""
        try:
            id_input = input("Enter todo ID to mark complete: ").strip()
            
            if not validate_todo_id(id_input):
                print("Invalid ID. Please enter a positive integer.\n")
                return
            
            todo_id = int(id_input)
            success = self.service.mark_complete(todo_id)
            
            if success:
                print(f"Marked todo {todo_id} as complete\n")
            else:
                print(f"No todo found with ID {todo_id}\n")
                
        except ValueError:
            print("Invalid ID. Please enter a valid integer.\n")
        except Exception as e:
            print(f"Error marking todo as complete: {e}\n")
    
    def handle_incomplete_todo(self):
        """Handle marking a todo as incomplete."""
        try:
            id_input = input("Enter todo ID to mark incomplete: ").strip()
            
            if not validate_todo_id(id_input):
                print("Invalid ID. Please enter a positive integer.\n")
                return
            
            todo_id = int(id_input)
            success = self.service.mark_incomplete(todo_id)
            
            if success:
                print(f"Marked todo {todo_id} as incomplete\n")
            else:
                print(f"No todo found with ID {todo_id}\n")
                
        except ValueError:
            print("Invalid ID. Please enter a valid integer.\n")
        except Exception as e:
            print(f"Error marking todo as incomplete: {e}\n")
    
    def handle_delete_todo(self):
        """Handle deleting a todo item."""
        try:
            id_input = input("Enter todo ID to delete: ").strip()
            
            if not validate_todo_id(id_input):
                print("Invalid ID. Please enter a positive integer.\n")
                return
            
            todo_id = int(id_input)
            confirm = input(f"Are you sure you want to delete todo {todo_id}? (y/N): ").strip().lower()
            
            if confirm in ['y', 'yes']:
                success = self.service.delete_todo(todo_id)
                
                if success:
                    print(f"Deleted todo {todo_id}\n")
                else:
                    print(f"No todo found with ID {todo_id}\n")
            else:
                print("Deletion cancelled.\n")
                
        except ValueError:
            print("Invalid ID. Please enter a valid integer.\n")
        except Exception as e:
            print(f"Error deleting todo: {e}\n")
    
    def show_help(self):
        """Show available commands."""
        print("""
Available commands:
  add       - Add a new todo
  view      - View all todos
  update    - Update a todo title
  complete  - Mark a todo as complete
  incomplete - Mark a todo as incomplete
  delete    - Delete a todo
  quit/q    - Quit the application
  help      - Show this help message
        \n""")


def main():
    """Main entry point for the application."""
    app = TodoAppCLI()
    app.run()


if __name__ == "__main__":
    main()