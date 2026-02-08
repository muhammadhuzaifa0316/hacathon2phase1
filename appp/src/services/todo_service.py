"""
Service layer for Todo operations.
"""

import sys
import os
from typing import List, Optional

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.todo import Todo
from repositories.todo_repository import TodoRepository


class TodoService:
    """
    Service class for business logic related to Todo items.
    """
    
    def __init__(self, repository: TodoRepository):
        """
        Initialize the service with a repository.
        
        Args:
            repository: The TodoRepository to use for data operations
        """
        self.repository = repository
    
    def add_todo(self, title: str) -> Todo:
        """
        Add a new todo item.
        
        Args:
            title: The title of the new todo item
            
        Returns:
            The created Todo object
        """
        return self.repository.add_todo(title)
    
    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a todo item by its ID.
        
        Args:
            todo_id: The ID of the todo to retrieve
            
        Returns:
            The Todo object if found, None otherwise
        """
        return self.repository.get_todo_by_id(todo_id)
    
    def get_all_todos(self) -> List[Todo]:
        """
        Retrieve all todo items.
        
        Returns:
            A list of all Todo objects
        """
        return self.repository.get_all_todos()
    
    def update_todo(self, todo_id: int, title: str) -> Optional[Todo]:
        """
        Update the title of an existing todo item.
        
        Args:
            todo_id: The ID of the todo to update
            title: The new title for the todo
            
        Returns:
            The updated Todo object if successful, None if todo not found
        """
        return self.repository.update_todo(todo_id, title)
    
    def mark_complete(self, todo_id: int) -> bool:
        """
        Mark a todo item as complete.
        
        Args:
            todo_id: The ID of the todo to mark complete
            
        Returns:
            True if successful, False if todo not found
        """
        return self.repository.mark_complete(todo_id)
    
    def mark_incomplete(self, todo_id: int) -> bool:
        """
        Mark a todo item as incomplete.
        
        Args:
            todo_id: The ID of the todo to mark incomplete
            
        Returns:
            True if successful, False if todo not found
        """
        return self.repository.mark_incomplete(todo_id)
    
    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item by its ID.
        
        Args:
            todo_id: The ID of the todo to delete
            
        Returns:
            True if successful, False if todo not found
        """
        return self.repository.delete_todo(todo_id)