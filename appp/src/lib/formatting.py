"""
Utility functions for formatting output in the todo application.
"""


def format_todo_list(todos):
    """
    Format a list of todos for display.
    
    Args:
        todos: List of Todo objects to format
        
    Returns:
        Formatted string representation of the todos
    """
    if not todos:
        return "No todos found."
    
    formatted_todos = []
    for todo in todos:
        status = "✓" if todo.completed else "○"
        formatted_todos.append(f"  [{status}] {todo.id}: {todo.title}")
    
    return "Current todos:\n" + "\n".join(formatted_todos) + "\n"


def format_single_todo(todo):
    """
    Format a single todo for display.
    
    Args:
        todo: Todo object to format
        
    Returns:
        Formatted string representation of the todo
    """
    if not todo:
        return "Todo not found."
    
    status = "✓" if todo.completed else "○"
    return f"[{status}] {todo.id}: {todo.title}"