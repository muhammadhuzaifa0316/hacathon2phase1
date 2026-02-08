"""
Todo domain model representing a single task.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Todo:
    """
    Represents a single todo item with a unique identifier, title, and completion status.
    
    Attributes:
        id (int): Unique identifier for the todo item
        title (str): Title or description of the todo item
        completed (bool): Completion status of the todo item
    """
    id: int
    title: str
    completed: bool = False
    
    def __post_init__(self):
        """Validate the todo after initialization."""
        if not self.title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")
        
        if len(self.title) > 255:
            raise ValueError("Title cannot exceed 255 characters")
    
    def update_title(self, new_title: str) -> None:
        """Update the title of the todo item."""
        if not new_title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")
        
        if len(new_title) > 255:
            raise ValueError("Title cannot exceed 255 characters")
            
        self.title = new_title.strip()
    
    def mark_complete(self) -> None:
        """Mark the todo item as completed."""
        self.completed = True
    
    def mark_incomplete(self) -> None:
        """Mark the todo item as incomplete."""
        self.completed = False