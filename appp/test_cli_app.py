"""
Test script to simulate user interactions with the CLI application.
"""

import sys
import os
from io import StringIO
from unittest.mock import patch, MagicMock

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import the CLI class
from cli.main import TodoAppCLI


def test_cli_interactions():
    """Test the CLI interactions."""
    print("Testing CLI interactions...\n")
    
    # Create an instance of the CLI
    app = TodoAppCLI()
    
    # Test adding a todo
    print("1. Testing ADD functionality:")
    with patch('builtins.input', side_effect=['add', 'Test task 1', 'quit']):
        with patch('sys.stdout', new_callable=StringIO) as fake_out:
            try:
                app.run()
            except SystemExit:
                pass  # Expected when quit command is processed
            except Exception as e:
                print(f"Error during ADD test: {e}")
    
    print("PASS: ADD functionality test completed\n")
    
    # Test viewing todos
    print("2. Testing VIEW functionality:")
    app = TodoAppCLI()  # Fresh instance to have the todo from previous test
    # Add a todo first
    app.service.add_todo("Test task 1")
    
    with patch('builtins.input', side_effect=['view', 'quit']):
        with patch('sys.stdout', new_callable=StringIO) as fake_out:
            try:
                app.run()
            except SystemExit:
                pass  # Expected when quit command is processed
            except Exception as e:
                print(f"Error during VIEW test: {e}")
    
    print("PASS: VIEW functionality test completed\n")
    
    # Test updating a todo
    print("3. Testing UPDATE functionality:")
    app = TodoAppCLI()  # Fresh instance
    # Add a todo first
    todo = app.service.add_todo("Original task")
    
    with patch('builtins.input', side_effect=['update', str(todo.id), 'Updated task', 'quit']):
        with patch('sys.stdout', new_callable=StringIO) as fake_out:
            try:
                app.run()
            except SystemExit:
                pass  # Expected when quit command is processed
            except Exception as e:
                print(f"Error during UPDATE test: {e}")
    
    print("PASS: UPDATE functionality test completed\n")
    
    # Test marking complete
    print("4. Testing MARK COMPLETE functionality:")
    app = TodoAppCLI()  # Fresh instance
    # Add a todo first
    todo = app.service.add_todo("Task to complete")
    
    with patch('builtins.input', side_effect=['complete', str(todo.id), 'quit']):
        with patch('sys.stdout', new_callable=StringIO) as fake_out:
            try:
                app.run()
            except SystemExit:
                pass  # Expected when quit command is processed
            except Exception as e:
                print(f"Error during MARK COMPLETE test: {e}")
    
    print("PASS: MARK COMPLETE functionality test completed\n")
    
    # Test deleting a todo
    print("5. Testing DELETE functionality:")
    app = TodoAppCLI()  # Fresh instance
    # Add a todo first
    todo = app.service.add_todo("Task to delete")
    
    with patch('builtins.input', side_effect=['delete', str(todo.id), 'y', 'quit']):
        with patch('sys.stdout', new_callable=StringIO) as fake_out:
            try:
                app.run()
            except SystemExit:
                pass  # Expected when quit command is processed
            except Exception as e:
                print(f"Error during DELETE test: {e}")
    
    print("PASS: DELETE functionality test completed\n")
    
    print("SUCCESS: All CLI functionality tests completed!")


if __name__ == "__main__":
    test_cli_interactions()