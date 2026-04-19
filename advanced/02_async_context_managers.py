"""
Async Context Managers
=======================

Async context managers provide resource management for async operations.
This module covers async with statements and custom async context managers.
"""

import asyncio
import time

# Basic async context manager
class AsyncTimer:
    """Async context manager for timing operations."""
    
    def __init__(self, operation_name):
        self.operation_name = operation_name
        self.start_time = None
    
    async def __aenter__(self):
        self.start_time = time.time()
        print(f"Starting {self.operation_name}...")
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.time() - self.start_time
        if exc_type is None:
            print(f"{self.operation_name} completed in {elapsed:.2f} seconds")
        else:
            print(f"{self.operation_name} failed after {elapsed:.2f} seconds")
            print(f"Error: {exc_val}")
        return False  # Don't suppress exceptions

# Async context manager for database connections
class AsyncDatabaseConnection:
    """Async context manager for database connections."""
    
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.connection = None
    
    async def __aenter__(self):
        print(f"Connecting to database: {self.connection_string}")
        await asyncio.sleep(0.1)  # Simulate connection delay
        self.connection = f"Connected to {self.connection_string}"
        print("Database connected!")
        return self.connection
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.connection:
            print("Closing database connection...")
            await asyncio.sleep(0.05)  # Simulate disconnection delay
            self.connection = None
            print("Database disconnected!")
        return False

# Async context manager for file operations
class AsyncFileHandler:
    """Async context manager for file operations."""
    
    def __init__(self, filename, mode='r'):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    async def __aenter__(self):
        print(f"Opening file {self.filename} in {self.mode} mode...")
        await asyncio.sleep(0.05)  # Simulate async I/O
        # In real async file operations, you'd use aiofiles
        self.file = open(self.filename, self.mode)
        print(f"File {self.filename} opened!")
        return self.file
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            print(f"Closing file {self.filename}...")
            await asyncio.sleep(0.02)  # Simulate async I/O
            self.file.close()
            print(f"File {self.filename} closed!")
        return False

# Async context manager for HTTP sessions
class AsyncHTTPSession:
    """Async context manager for HTTP sessions."""
    
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = None
    
    async def __aenter__(self):
        print(f"Creating HTTP session for {self.base_url}")
        await asyncio.sleep(0.1)  # Simulate session creation
        self.session = f"HTTP Session for {self.base_url}"
        print("HTTP session created!")
        return self.session
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            print("Closing HTTP session...")
            await asyncio.sleep(0.05)  # Simulate session cleanup
            self.session = None
            print("HTTP session closed!")
        return False

# Async context manager for locking
class AsyncLock:
    """Async context manager for locking operations."""
    
    def __init__(self, lock_name):
        self.lock_name = lock_name
        self.lock = asyncio.Lock()
        self.acquired = False
    
    async def __aenter__(self):
        print(f"Acquiring lock: {self.lock_name}")
        await self.lock.acquire()
        self.acquired = True
        print(f"Lock acquired: {self.lock_name}")
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.acquired:
            print(f"Releasing lock: {self.lock_name}")
            self.lock.release()
            self.acquired = False
            print(f"Lock released: {self.lock_name}")
        return False

# Async context manager for resource pooling
class AsyncResourcePool:
    """Async context manager for resource pooling."""
    
    def __init__(self, pool_size=3):
        self.pool_size = pool_size
        self.resources = []
        self.semaphore = asyncio.Semaphore(pool_size)
    
    async def __aenter__(self):
        print(f"Creating resource pool with {self.pool_size} resources")
        for i in range(self.pool_size):
            self.resources.append(f"Resource-{i}")
        print("Resource pool created!")
        return self
    
    async def get_resource(self):
        """Get a resource from the pool."""
        async with self.semaphore:
            if self.resources:
                resource = self.resources.pop(0)
                print(f"Acquired resource: {resource}")
                return resource
            return None
    
    async def return_resource(self, resource):
        """Return a resource to the pool."""
        if resource:
            self.resources.append(resource)
            print(f"Returned resource: {resource}")
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print("Cleaning up resource pool...")
        self.resources.clear()
        print("Resource pool cleaned up!")
        return False

# Real-world example: Async transaction manager
class AsyncTransactionManager:
    """Async context manager for database transactions."""
    
    def __init__(self, db_connection):
        self.db_connection = db_connection
        self.transaction = None
    
    async def __aenter__(self):
        print("Starting transaction...")
        await asyncio.sleep(0.05)  # Simulate transaction start
        self.transaction = f"Transaction on {self.db_connection}"
        print("Transaction started!")
        return self.transaction
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            print("Committing transaction...")
            await asyncio.sleep(0.05)  # Simulate commit
            print("Transaction committed!")
        else:
            print("Rolling back transaction...")
            await asyncio.sleep(0.05)  # Simulate rollback
            print(f"Transaction rolled back due to: {exc_val}")
        
        self.transaction = None
        return False  # Don't suppress exceptions

# Real-world example: Async cache manager
class AsyncCacheManager:
    """Async context manager for cache operations."""
    
    def __init__(self, cache_name):
        self.cache_name = cache_name
        self.cache = {}
        self.lock = asyncio.Lock()
    
    async def __aenter__(self):
        print(f"Initializing cache: {self.cache_name}")
        await asyncio.sleep(0.02)  # Simulate cache initialization
        print(f"Cache {self.cache_name} initialized!")
        return self
    
    async def get(self, key):
        """Get value from cache."""
        async with self.lock:
            value = self.cache.get(key)
            print(f"Cache get - {key}: {value}")
            return value
    
    async def set(self, key, value):
        """Set value in cache."""
        async with self.lock:
            self.cache[key] = value
            print(f"Cache set - {key}: {value}")
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print(f"Cleaning up cache: {self.cache_name}")
        async with self.lock:
            self.cache.clear()
        print("Cache cleaned up!")
        return False

# Demonstration functions
async def timer_demo():
    """Demonstrate async timer context manager."""
    print("=== Async Timer Demo ===")
    
    async with AsyncTimer("Data processing"):
        await asyncio.sleep(0.5)
        print("Processing data...")
    
    async with AsyncTimer("Network request"):
        await asyncio.sleep(0.3)
        print("Making network request...")

async def database_demo():
    """Demonstrate async database context manager."""
    print("\n=== Async Database Demo ===")
    
    async with AsyncDatabaseConnection("localhost:5432") as conn:
        print(f"Using connection: {conn}")
        await asyncio.sleep(0.2)
        print("Executing query...")

async def file_demo():
    """Demonstrate async file context manager."""
    print("\n=== Async File Demo ===")
    
    # Create a test file first
    with open("test_async.txt", "w") as f:
        f.write("Hello, async world!")
    
    async with AsyncFileHandler("test_async.txt", "r") as file:
        content = file.read()
        print(f"File content: {content}")
    
    # Clean up
    import os
    os.remove("test_async.txt")

async def lock_demo():
    """Demonstrate async lock context manager."""
    print("\n=== Async Lock Demo ===")
    
    async def worker(worker_id):
        async with AsyncLock(f"worker-{worker_id}"):
            print(f"Worker {worker_id} is working...")
            await asyncio.sleep(0.2)
            print(f"Worker {worker_id} finished!")
    
    # Run workers concurrently
    tasks = [worker(i) for i in range(3)]
    await asyncio.gather(*tasks)

async def resource_pool_demo():
    """Demonstrate async resource pool."""
    print("\n=== Async Resource Pool Demo ===")
    
    async def worker(worker_id, pool):
        async with pool:
            resource = await pool.get_resource()
            if resource:
                await asyncio.sleep(0.1)
                print(f"Worker {worker_id} done with {resource}")
                await pool.return_resource(resource)
    
    pool = AsyncResourcePool(pool_size=2)
    async with pool:
        tasks = [worker(i, pool) for i in range(5)]
        await asyncio.gather(*tasks)

async def transaction_demo():
    """Demonstrate async transaction manager."""
    print("\n=== Async Transaction Demo ===")
    
    db_conn = AsyncDatabaseConnection("localhost:5432")
    
    async with db_conn as conn:
        async with AsyncTransactionManager(conn):
            print("Performing database operations...")
            await asyncio.sleep(0.1)
            print("Inserting records...")
            await asyncio.sleep(0.1)
            print("Updating records...")

async def cache_demo():
    """Demonstrate async cache manager."""
    print("\n=== Async Cache Demo ===")
    
    async with AsyncCacheManager("user_cache") as cache:
        await cache.set("user:1", {"name": "Alice", "age": 25})
        await cache.set("user:2", {"name": "Bob", "age": 30})
        
        user1 = await cache.get("user:1")
        user2 = await cache.get("user:2")
        user3 = await cache.get("user:3")  # Not found

if __name__ == "__main__":
    # Run all demonstrations
    asyncio.run(timer_demo())
    asyncio.run(database_demo())
    asyncio.run(file_demo())
    asyncio.run(lock_demo())
    asyncio.run(resource_pool_demo())
    asyncio.run(transaction_demo())
    asyncio.run(cache_demo())
