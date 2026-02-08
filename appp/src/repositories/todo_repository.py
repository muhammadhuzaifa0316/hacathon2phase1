"""
In-memory repository for Todo items.
"""

import sys
import os
from typing import Dict, List, Optional

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.todo import Todo


class TodoRepository:
    """
    Repository class for managing Todo items in memory.
    """
    
    def __init__(self):
        """Initialize the repository with an empty collection."""
        self._todos: Dict[int, Todo] = {}
        self._next_id = 1
    
    def add_todo(self, title: str) -> Todo:
        """
        Add a new todo item with a unique ID.
        
        Args:
            title: The title of the new todo item
            
        Returns:
            The created Todo object
        """
        todo = Todo(id=self._next_id, title=title.strip())
        self._todos[todo.id] = todo
        self._next_id += 1
        return todo
    
    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a todo item by its ID.
        
        Args:
            todo_id: The ID of the todo to retrieve
            
        Returns:
            The Todo object if found, None otherwise
        """
        return self._todos.get(todo_id)
    
    def get_all_todos(self) -> List[Todo]:
        """
        Retrieve all todo items.
        
        Returns:
            A list of all Todo objects
        """
        return list(self._todos.values())
    
    def update_todo(self, todo_id: int, title: str) -> Optional[Todo]:
        """
        Update the title of an existing todo item.
        
        Args:
            todo_id: The ID of the todo to update
            title: The new title for the todo
            
        Returns:
            The updated Todo object if successful, None if todo not found
        """
        todo = self.get_todo_by_id(todo_id)
        if todo:
            todo.update_title(title)
            return todo
        return None
    
    def mark_complete(self, todo_id: int) -> bool:
        """
        Mark a todo item as complete.
        
        Args:
            todo_id: The ID of the todo to mark complete
            
        Returns:
            True if successful, False if todo not found
        """
        todo = self.get_todo_by_id(todo_id)
        if todo:
            todo.mark_complete()
            return True
        return False
    
    def mark_incomplete(self, todo_id: int) -> bool:
        """
        Mark a todo item as incomplete.
        
        Args:
            todo_id: The ID of the todo to mark incomplete
            
        Returns:
            True if successful, False if todo not found
        """
        todo = self.get_todo_by_id(todo_id)
        if todo:
            todo.mark_incomplete()
            return True
        return False
    
    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item by its ID.
        
        Args:
            todo_id: The ID of the todo to delete
            
        Returns:
            True if successful, False if todo not found
        """
        if todo_id in self._todos:
            del self._todos[todo_id]
            return True
        return False