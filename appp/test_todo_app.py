"""
Simple test script to verify the todo application functionality.
"""

import sys
import os

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from models.todo import Todo
from repositories.todo_repository import TodoRepository
from services.todo_service import TodoService


def test_todo_functionality():
    """Test the basic functionality of the todo application."""
    print("Testing Todo Application functionality...\n")
    
    # Create repository and service
    repository = TodoRepository()
    service = TodoService(repository)
    
    # Test 1: Add a todo
    print("Test 1: Adding a todo...")
    todo1 = service.add_todo("Buy groceries")
    print(f"Added todo: ID={todo1.id}, Title='{todo1.title}', Completed={todo1.completed}")
    assert todo1.title == "Buy groceries"
    assert todo1.completed == False
    print("PASS: Test 1 passed\n")
    
    # Test 2: Add another todo
    print("Test 2: Adding another todo...")
    todo2 = service.add_todo("Walk the dog")
    print(f"Added todo: ID={todo2.id}, Title='{todo2.title}', Completed={todo2.completed}")
    assert todo2.title == "Walk the dog"
    assert todo2.completed == False
    print("PASS: Test 2 passed\n")
    
    # Test 3: Get all todos
    print("Test 3: Retrieving all todos...")
    all_todos = service.get_all_todos()
    print(f"Retrieved {len(all_todos)} todos")
    assert len(all_todos) == 2
    print("PASS: Test 3 passed\n")
    
    # Test 4: Update a todo
    print("Test 4: Updating a todo...")
    updated_todo = service.update_todo(todo1.id, "Buy groceries and cook dinner")
    print(f"Updated todo: ID={updated_todo.id}, Title='{updated_todo.title}'")
    assert updated_todo.title == "Buy groceries and cook dinner"
    print("PASS: Test 4 passed\n")
    
    # Test 5: Mark a todo as complete
    print("Test 5: Marking a todo as complete...")
    success = service.mark_complete(todo1.id)
    print(f"Mark complete result: {success}")
    assert success == True
    # Verify the todo is actually marked complete
    retrieved_todo = service.get_todo_by_id(todo1.id)
    assert retrieved_todo.completed == True
    print("PASS: Test 5 passed\n")
    
    # Test 6: Mark a todo as incomplete
    print("Test 6: Marking a todo as incomplete...")
    success = service.mark_incomplete(todo1.id)
    print(f"Mark incomplete result: {success}")
    assert success == True
    # Verify the todo is actually marked incomplete
    retrieved_todo = service.get_todo_by_id(todo1.id)
    assert retrieved_todo.completed == False
    print("PASS: Test 6 passed\n")
    
    # Test 7: Delete a todo
    print("Test 7: Deleting a todo...")
    success = service.delete_todo(todo2.id)
    print(f"Delete result: {success}")
    assert success == True
    # Verify the todo is actually deleted
    all_todos_after_delete = service.get_all_todos()
    assert len(all_todos_after_delete) == 1
    print("PASS: Test 7 passed\n")
    
    # Test 8: Try to get a deleted todo (should return None)
    print("Test 8: Trying to retrieve deleted todo...")
    deleted_todo = service.get_todo_by_id(todo2.id)
    print(f"Retrieved deleted todo: {deleted_todo}")
    assert deleted_todo is None
    print("PASS: Test 8 passed\n")
    
    print("SUCCESS: All tests passed! The Todo application is working correctly.")


if __name__ == "__main__":
    test_todo_functionality()