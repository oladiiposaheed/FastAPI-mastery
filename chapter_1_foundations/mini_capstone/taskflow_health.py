'''Chapter 1 Mini Capstone – TaskFlow Health Check'''

from fastapi import FastAPI

app = FastAPI(
    title='TaskFlow API',
    description='A simple task manager API',
    version='0.1.0'
)

@app.get('/health')

async def health_check() -> dict:
    '''
    Health check endpoint.

    Returns the current status of the TaskFlow service.
    Used by monitoring tools to verify the API is running.
    '''
    
    return {
        'status': 'healthy',
        'service': 'taskflow'
    }
    
    
@app.get('/')
async def welcome() -> dict:
    '''
    Welcome endpoint for TaskFlow.

    Returns a friendly message introducing the TaskFlow API.
    '''
    
    return {
        'message': 'Welcome to TaskFlow – your personal task manager!'
    }
    
    
    
    