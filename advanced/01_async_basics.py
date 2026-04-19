"""
Async Programming Basics
=======================

Introduction to asynchronous programming with async/await.
Covers fundamental async concepts and basic asyncio usage.
"""

import asyncio
import time

# Basic async function
async def say_hello(name):
    """Simple async function."""
    print(f"Hello, {name}!")
    await asyncio.sleep(1)  # Simulate async operation
    print(f"Goodbye, {name}!")

# Async function with return value
async def fetch_data(url):
    """Simulate fetching data asynchronously."""
    print(f"Fetching data from {url}...")
    await asyncio.sleep(2)  # Simulate network delay
    return f"Data from {url}"

# Async function with parameters
async def process_item(item_id, processing_time):
    """Process an item asynchronously."""
    print(f"Processing item {item_id}...")
    await asyncio.sleep(processing_time)
    print(f"Item {item_id} processed!")
    return f"Processed item {item_id}"

# Running multiple async functions
async def main_demo():
    """Demonstrate running multiple async functions."""
    print("=== Async Basics Demo ===")
    
    # Run async functions sequentially
    print("\nSequential execution:")
    await say_hello("Alice")
    await say_hello("Bob")
    
    # Run async functions concurrently
    print("\nConcurrent execution:")
    task1 = asyncio.create_task(say_hello("Charlie"))
    task2 = asyncio.create_task(say_hello("Diana"))
    
    await task1
    await task2
    
    # Gather multiple async functions
    print("\nGather execution:")
    urls = ["https://api1.com", "https://api2.com", "https://api3.com"]
    tasks = [fetch_data(url) for url in urls]
    results = await asyncio.gather(*tasks)
    
    for result in results:
        print(f"Result: {result}")

# Real-world example: Async file operations
async def read_file_async(filename):
    """Read file asynchronously."""
    print(f"Reading {filename}...")
    await asyncio.sleep(0.1)  # Simulate async I/O
    return f"Content of {filename}"

async def write_file_async(filename, content):
    """Write file asynchronously."""
    print(f"Writing to {filename}...")
    await asyncio.sleep(0.1)  # Simulate async I/O
    return f"Written to {filename}"

async def file_operations_demo():
    """Demonstrate async file operations."""
    print("\n=== Async File Operations Demo ===")
    
    # Read multiple files concurrently
    files = ["file1.txt", "file2.txt", "file3.txt"]
    read_tasks = [read_file_async(file) for file in files]
    read_results = await asyncio.gather(*read_tasks)
    
    for result in read_results:
        print(f"Read: {result}")
    
    # Write to files concurrently
    write_tasks = [
        write_file_async("output1.txt", "Data 1"),
        write_file_async("output2.txt", "Data 2"),
        write_file_async("output3.txt", "Data 3")
    ]
    write_results = await asyncio.gather(*write_tasks)
    
    for result in write_results:
        print(f"Write: {result}")

# Real-world example: Async data processing
async def fetch_user_data(user_id):
    """Fetch user data asynchronously."""
    print(f"Fetching user {user_id} data...")
    await asyncio.sleep(0.5)
    return {"id": user_id, "name": f"User {user_id}", "email": f"user{user_id}@example.com"}

async def fetch_user_posts(user_id):
    """Fetch user posts asynchronously."""
    print(f"Fetching posts for user {user_id}...")
    await asyncio.sleep(0.7)
    return [{"id": 1, "title": f"Post {user_id}.1"}, {"id": 2, "title": f"Post {user_id}.2"}]

async def process_user_profile(user_id):
    """Process complete user profile."""
    # Fetch user data and posts concurrently
    user_data_task = asyncio.create_task(fetch_user_data(user_id))
    posts_task = asyncio.create_task(fetch_user_posts(user_id))
    
    user_data = await user_data_task
    posts = await posts_task
    
    return {
        "user": user_data,
        "posts": posts,
        "total_posts": len(posts)
    }

async def user_profiles_demo():
    """Demonstrate async user profile processing."""
    print("\n=== Async User Profiles Demo ===")
    
    user_ids = [1, 2, 3]
    
    # Process profiles concurrently
    profile_tasks = [process_user_profile(user_id) for user_id in user_ids]
    profiles = await asyncio.gather(*profile_tasks)
    
    for profile in profiles:
        user = profile["user"]
        print(f"User: {user['name']} ({user['email']})")
        print(f"Posts: {profile['total_posts']}")

# Async function with error handling
async def risky_operation(success_rate=0.8):
    """Async operation that might fail."""
    import random
    await asyncio.sleep(0.5)
    
    if random.random() < success_rate:
        return "Operation successful!"
    else:
        raise ValueError("Operation failed!")

async def error_handling_demo():
    """Demonstrate async error handling."""
    print("\n=== Async Error Handling Demo ===")
    
    # Handle individual async function errors
    try:
        result = await risky_operation(0.5)
        print(f"Success: {result}")
    except ValueError as e:
        print(f"Error: {e}")
    
    # Handle errors in gathered tasks
    tasks = [
        risky_operation(0.9),
        risky_operation(0.3),
        risky_operation(0.7)
    ]
    
    try:
        results = await asyncio.gather(*tasks, return_exceptions=True)
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                print(f"Task {i} failed: {result}")
            else:
                print(f"Task {i} succeeded: {result}")
    except Exception as e:
        print(f"Unexpected error: {e}")

# Async function with timeout
async def operation_with_timeout():
    """Demonstrate async timeout handling."""
    print("\n=== Async Timeout Demo ===")
    
    try:
        # Set timeout for async operation
        result = await asyncio.wait_for(risky_operation(0.5), timeout=0.3)
        print(f"Result: {result}")
    except asyncio.TimeoutError:
        print("Operation timed out!")
    except ValueError as e:
        print(f"Operation failed: {e}")

if __name__ == "__main__":
    # Run async demonstrations
    asyncio.run(main_demo())
    asyncio.run(file_operations_demo())
    asyncio.run(user_profiles_demo())
    asyncio.run(error_handling_demo())
    asyncio.run(operation_with_timeout())
