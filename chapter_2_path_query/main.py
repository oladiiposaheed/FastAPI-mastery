'''Chapter 2: Path & Query Parameters'''

from fastapi import FastAPI
from typing import Optional

app = FastAPI(
    title='Chapter 2 – Path & Query Parameters',
    description='Learning how to capture URL values and filter with query strings',
    version='0.1.0'
)

# 1. A simple path parameter – capturing a user ID from the URL

@app.get('/user/{user_id}')
async def get_user(user_id: int) -> dict:
    '''
    Fetch a user by their ID.
    Args:
        user_id: The unique identifier of the user (from the URL path).

    Returns:
        A dictionary containing the user_id that was requested.
    '''
    
    return {
        'user_id': user_id,
        'message': f'User {user_id} fetched successfully.'
    }
    
    
# 2. A path parameter with a string type – greeting by name
@app.get('/greet/{name}')
async def greet_user(name: str) -> dict:
    
    return {
        'greeting': f'Hello, {name}| How are you today?'
    }
    
    
# 3. Query parameters – filtering a list of items
fake_items = [
    {'id': 1, 'name': 'Laptop', 'category': 'electronics'},
    {'id': 2, 'name': 'Chair', 'category': 'furniture'},
    {'id': 3, 'name': 'Phone', 'category': 'electronics'},
    {'id': 4, 'name': 'Desk', 'category': 'furniture'},
    {'id': 5, 'name': 'Headphones', 'category': 'electronics'},
]

@app.get('/items')
async def list_items(category: Optional[str] = None) -> dict:
    '''
    List items, optionally filtered by category.

    The query parameter `category` is optional. If not provided,
    all items are returned. If provided (e.g., /items?category=electronics),
    only items matching that category are returned.

    Args:
        category: An optional category to filter items by.

    Returns:
        A dictionary containing the total count and the list of items.
    '''
    
    # If a category filter is provided, filter the list.
    if category:
        filtered = [
            item for item in fake_items if item['category'] == category
        ]
        
        return {
            'total': len(filtered),
            'items': filtered
        }
        
    # If no filter, return all items.
    return {
        'total': len(fake_items),
        'items': fake_items
    }
    

# 4. Combining path and query parameters
@app.get('/items/{item_id}')
async def get_item(item_id: int, show_category: bool = True) -> dict:
    '''
    Fetch a single item by ID, with an optional flag to show/hide the category.

        Path parameter: item_id (required).
        Query parameter: show_category (optional, defaults to True).

        Args:
            item_id: The ID of the item to fetch (from the URL path).
            show_category: Whether to include the category in the response.

        Returns:
            A dictionary with the item details.
    '''
    
    # Find the item by ID
    for item in fake_items:
        if item['id'] == item_id:
            if show_category:
                return {
                    'item': item
                }
                
            else:
                # Return item without the category field.
                return {
                    'item': {'id': item['id'], 'name': item['name']}
                }

    # If the item is not found, return a simple error message.
    return {
        'error': f'Item with ID {item_id} not found.'
    }