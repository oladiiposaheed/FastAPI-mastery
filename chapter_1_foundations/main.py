from fastapi import FastAPI

# Create an instance of FastAPI.
app = FastAPI(
    title='My First API',
    description='Ultimate FastApi',
    version='0.1.0',
)

@app.get('/')
async def root() -> dict:
    
    '''
    Root endpoint returning a welcome message.

    When a client sends a GET request to "/", this function runs.
    FastAPI automatically converts the returned dict to JSON.
    '''
    # Return a dictionary that becomes the JSON response.
    return {
        'message': 'Hello, World! This is my first FastAPI app.'
    }
    
    
@app.get('/greet/{name}')
async def greet(name: str) -> dict:
    '''
    Greet a user by their name.

    The path parameter 'name' is captured from the URL.
    The type hint ': str' tells FastAPI to validate and convert
    the parameter to a string.

    Args:
        name: The name to greet (from the URL path).

    Returns:
        A dictionary containing the greeting message.
    '''
    
    # Build a greeting string and return it.
    greeting = f'Hello, {name}! Welcome to FastAPI.'
    
    return {
        'greeting': greeting
    }