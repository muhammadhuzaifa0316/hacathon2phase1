"""
Custom exceptions and error handling utilities for the todo application.
"""


class TodoError(Exception):
    """
    Base exception class for todo-related errors.
    """
    pass


class TodoNotFoundError(TodoError):
    """
    Exception raised when a requested todo item is not found.
    """
    pass


class InvalidTodoTitleError(TodoError):
    """
    Exception raised when a todo title is invalid.
    """
    pass


class ValidationError(Exception):
    """
    Exception raised for validation errors.
    """
    pass