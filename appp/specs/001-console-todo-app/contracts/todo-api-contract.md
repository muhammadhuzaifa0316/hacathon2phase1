# API Contracts: Console Todo Application

## Overview
This document outlines the planned API contracts for the Todo application. These contracts represent the API endpoints that would be implemented in Phase II (web application) and serve as a reference for the CLI commands in Phase I.

## Base URL
`http://localhost:8000/api/v1` (for future web implementation)

## Common Headers
- `Content-Type: application/json`
- `Accept: application/json`

## Todo Resource

### Data Model
```json
{
  "id": 1,
  "title": "Sample todo",
  "completed": false
}
```

### Endpoints

#### GET /todos
Retrieve all todos

**Response:**
- Status: 200 OK
- Body:
```json
{
  "todos": [
    {
      "id": 1,
      "title": "Sample todo",
      "completed": false
    }
  ]
}
```

#### POST /todos
Create a new todo

**Request Body:**
```json
{
  "title": "New todo title"
}
```

**Response:**
- Status: 201 Created
- Body:
```json
{
  "id": 2,
  "title": "New todo title",
  "completed": false
}
```

#### GET /todos/{id}
Retrieve a specific todo

**Parameters:**
- `id` (integer): The ID of the todo to retrieve

**Response:**
- Status: 200 OK
- Body:
```json
{
  "id": 1,
  "title": "Sample todo",
  "completed": false
}
```

#### PUT /todos/{id}
Update a specific todo

**Parameters:**
- `id` (integer): The ID of the todo to update

**Request Body:**
```json
{
  "title": "Updated todo title"
}
```

**Response:**
- Status: 200 OK
- Body:
```json
{
  "id": 1,
  "title": "Updated todo title",
  "completed": false
}
```

#### PATCH /todos/{id}/complete
Mark a todo as complete

**Parameters:**
- `id` (integer): The ID of the todo to mark complete

**Response:**
- Status: 200 OK
- Body:
```json
{
  "id": 1,
  "title": "Sample todo",
  "completed": true
}
```

#### PATCH /todos/{id}/incomplete
Mark a todo as incomplete

**Parameters:**
- `id` (integer): The ID of the todo to mark incomplete

**Response:**
- Status: 200 OK
- Body:
```json
{
  "id": 1,
  "title": "Sample todo",
  "completed": false
}
```

#### DELETE /todos/{id}
Delete a specific todo

**Parameters:**
- `id` (integer): The ID of the todo to delete

**Response:**
- Status: 204 No Content