"""
Utility functions for validating input.
"""


def validate_todo_title(title: str) -> bool:
    """
    Validate a todo title.
    
    Args:
        title: The title to validate
        
    Returns:
        True if the title is valid, False otherwise
    """
    if not isinstance(title, str):
        return False
    
    stripped_title = title.strip()
    
    # Check if title is empty or contains only whitespace
    if not stripped_title:
        return False
    
    # Check if title exceeds maximum length (255 characters)
    if len(stripped_title) > 255:
        return False
    
    return True


def validate_todo_id(todo_id: str) -> bool:
    """
    Validate a todo ID.
    
    Args:
        todo_id: The ID to validate (as string from user input)
        
    Returns:
        True if the ID is valid, False otherwise
    """
    if not isinstance(todo_id, str):
        return False
    
    # Check if the string represents a positive integer
    try:
        id_value = int(todo_id)
        return id_value > 0
    except ValueError:
        return False