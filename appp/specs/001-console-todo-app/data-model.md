# Data Model: Console Todo Application

## Overview
This document defines the data structures and relationships for the in-memory Python console Todo application.

## Todo Entity

### Attributes
- **id** (integer): Unique identifier for the todo item
  - Auto-generated when a new todo is created
  - Immutable after creation
- **title** (string): Title or description of the todo item
  - Required field
  - Minimum length: 1 character
  - Maximum length: 255 characters
- **completed** (boolean): Completion status of the todo item
  - Default value: False
  - Mutable after creation

### Validations
- Title must not be empty or contain only whitespace
- Title must not exceed 255 characters
- ID must be unique within the application

### State Transitions
- Default state: completed = False
- Transition to completed: completed = True
- Transition to incomplete: completed = False

## Todo List Collection

### Structure
- In-memory collection using Python dictionary
- Keys: todo IDs (integers)
- Values: Todo objects/instances

### Operations
- Add: Insert a new todo with a unique ID
- Retrieve: Access a todo by its ID
- Update: Modify a todo's attributes (title, completion status)
- Delete: Remove a todo by its ID
- List: Retrieve all todos in the collection

## Relationships
- Todo items are independent of each other
- All todo items exist within a single collection (Todo List)