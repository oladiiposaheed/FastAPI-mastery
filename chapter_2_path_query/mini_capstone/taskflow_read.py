# Chapter 2 Mini Capstone – TaskFlow: Reading & Filtering Tasks

from fastapi import FastAPI
from typing import Optional

# Create the TaskFlow application.
app = FastAPI(
    title='TaskFlow API',
    description='A simple task manager API',
    version='0.1.0'
)

tasks_db = [
    {'id': 1, 'title': 'Learn FastAPI basics', 'description': 'Complete chapters 1-3 of the course', 'status': 'done'},
    {'id': 2, 'title': 'Build TaskFlow MVP', 'description': 'Create a working task manager API', 'status': 'in_progress'},
    {'id': 3, 'title': 'Write unit tests', 'description': 'Add test coverage for all endpoints', 'status': 'todo'},
    {'id': 4, 'title': 'Deploy to cloud', 'description': 'Deploy TaskFlow to a cloud platform', 'status': 'todo'},
    {'id': 5, 'title': 'Add authentication', 'description': 'Implement JWT-based user authentication', 'status': 'todo'},
]

# Health check
@app.get('/health')
async def health_check() -> dict:
    '''Returns the current status of the TaskFlow service.'''
    
    return {
        'status': 'healthy',
        'service': 'taskflow'
    }
    
    
# Welcome endpoint
@app.get('/')
async def welcome() -> dict:
    '''
    Welcome endpoint for TaskFlow.

    Returns a friendly message introducing the TaskFlow API.
    '''
    
    return {
        'message': 'Welcome to TaskFlow – your personal task manager!'
    }
    
    
# Get a single task by its ID (path parameter)
@app.get('/tasks/{task_id}')
async def get_task(task_id: int) -> dict:
    '''
    Retrieve a single task by its unique ID.
    
    Args:
        task_id: The unique identifier of the task (from the URL path).

    Returns:
        A dictionary containing the task data, or an error message.
    '''
    
    # Loop through our in‑memory database to find the task.
    for task in tasks_db:
        if task['id'] == task_id:
            # Found it! Return the task.
            return {
                'task': task
            }
            
    # If we finish the loop without finding the task, it doesn't exist.
    return {
        'error': f'Task with ID {task_id} not found'
    }
    
    
# List all tasks, with an optional status filter (query parameter)
@app.get('/tasks')
async def list_tasks(status: Optional[str] = None) -> dict:
    '''
    List all tasks, optionally filtered by status.

    Query parameter:
        status (optional): Filter tasks by status ("todo", "in_progress", "done").
                          If not provided, all tasks are returned.

    Args:
        status: An optional status string to filter by.

    Returns:
        A dictionary containing the count of tasks and the list of tasks.
    '''
    
    # If a status filter is provided, return only matching tasks.
    if status:
        filtered_tasks = [
            task for task in tasks_db if task['status'] == status
        ]
        
        return {
            'total': len(filtered_tasks),
            'task': filtered_tasks
        }
        
    # If no status is given, return all tasks.
    return {
        'total': len(tasks_db),
        'tasks': tasks_db
    }
    
