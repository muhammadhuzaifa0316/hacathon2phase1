"""
Utility functions for generating unique IDs.
"""


class IDGenerator:
    """
    A simple ID generator that provides unique integer IDs.
    """
    
    def __init__(self):
        """Initialize the ID generator with a starting value."""
        self._current_id = 1
    
    def get_next_id(self) -> int:
        """
        Get the next unique ID.
        
        Returns:
            The next unique integer ID
        """
        next_id = self._current_id
        self._current_id += 1
        return next_id