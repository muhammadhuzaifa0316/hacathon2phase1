"""
Final verification test for the main.py file.
"""

import sys
import os

def test_main_imports():
    """Test that all imports in main.py work correctly."""
    print("Testing main.py imports and basic functionality...\n")
    
    try:
        # Add the src directory to the path to allow imports
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        
        # Import the main module
        from cli.main import TodoAppCLI, main
        print("PASS: Successfully imported TodoAppCLI and main function from cli.main\n")
        
        # Create an instance of the CLI to verify it works
        app = TodoAppCLI()
        print("PASS: Successfully created TodoAppCLI instance\n")
        
        # Verify the app has the expected attributes
        assert hasattr(app, 'repository'), "App should have a repository attribute"
        assert hasattr(app, 'service'), "App should have a service attribute"
        print("PASS: App has expected attributes (repository, service)\n")
        
        # Test that the service and repository are properly connected
        # Add a test todo
        todo = app.service.add_todo("Test import functionality")
        print(f"PASS: Successfully added test todo: '{todo.title}' with ID {todo.id}\n")
        
        # Verify we can retrieve it
        retrieved_todo = app.service.get_todo_by_id(todo.id)
        assert retrieved_todo is not None, "Should be able to retrieve the todo"
        assert retrieved_todo.title == "Test import functionality", "Title should match"
        print(f"PASS: Successfully retrieved todo: '{retrieved_todo.title}'\n")
        
        # Test update functionality
        updated_todo = app.service.update_todo(todo.id, "Updated test todo")
        assert updated_todo is not None, "Update should return the updated todo"
        assert updated_todo.title == "Updated test todo", "Title should be updated"
        print(f"PASS: Successfully updated todo: '{updated_todo.title}'\n")
        
        # Test mark complete functionality
        success = app.service.mark_complete(todo.id)
        assert success is True, "Mark complete should return True"
        completed_todo = app.service.get_todo_by_id(todo.id)
        assert completed_todo.completed is True, "Todo should be marked as completed"
        print(f"PASS: Successfully marked todo as complete: {completed_todo.completed}\n")
        
        # Test mark incomplete functionality
        success = app.service.mark_incomplete(todo.id)
        assert success is True, "Mark incomplete should return True"
        incomplete_todo = app.service.get_todo_by_id(todo.id)
        assert incomplete_todo.completed is False, "Todo should be marked as incomplete"
        print(f"PASS: Successfully marked todo as incomplete: {incomplete_todo.completed}\n")
        
        # Test delete functionality
        success = app.service.delete_todo(todo.id)
        assert success is True, "Delete should return True"
        deleted_todo = app.service.get_todo_by_id(todo.id)
        assert deleted_todo is None, "Deleted todo should return None"
        print("PASS: Successfully deleted todo\n")
        
        print("SUCCESS: All main.py functionality tests passed!")
        
    except ImportError as e:
        print(f"Import error: {e}")
        raise
    except Exception as e:
        print(f"Error during main.py test: {e}")
        raise


if __name__ == "__main__":
    test_main_imports()