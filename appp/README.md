# Console Todo Application

A simple in-memory, command-line Todo application built with Python.

## Features

- Add new todo items
- View all todo items
- Update todo item titles
- Mark todo items as complete/incomplete
- Delete todo items
- All data is stored in-memory (resets on restart)

## Prerequisites

- Python 3.13+

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Run the application with `python src/cli/main.py`

## Usage

Run the application:

```bash
python src/cli/main.py
```

Follow the on-screen menu to interact with your todo list.

## Architecture

The application follows a layered architecture:
- **Models**: Domain entities (Todo)
- **Services**: Business logic (TodoService)
- **Repositories**: Data access (TodoRepository)
- **CLI**: User interface (main.py)

## License

MIT