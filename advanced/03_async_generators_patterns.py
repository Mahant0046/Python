"""
Async Generators and Patterns
=============================

Advanced async patterns including async generators, queues, and events.
This module covers sophisticated async programming techniques.
"""

import asyncio
import time
import random

# Async generator
async def async_count_up_to(n):
    """Async generator that counts from 1 to n."""
    count = 1
    while count <= n:
        yield count
        await asyncio.sleep(0.1)
        count += 1

# Async generator for data streams
async def async_data_stream():
    """Simulate async data stream."""
    for i in range(10):
        data = f"Data packet {i}"
        yield data
        await asyncio.sleep(0.2)

# Async generator with filtering
async def async_filter(source, predicate):
    """Async generator that filters data."""
    async for item in source:
        if predicate(item):
            yield item

# Async generator with transformation
async def async_transform(source, transform_func):
    """Async generator that transforms data."""
    async for item in source:
        transformed = transform_func(item)
        yield transformed
        await asyncio.sleep(0.05)

# Async producer-consumer pattern
async def async_producer(queue, items):
    """Async producer that puts items in queue."""
    for item in items:
        await queue.put(item)
        print(f"Produced: {item}")
        await asyncio.sleep(0.1)

async def async_consumer(queue, consumer_id):
    """Async consumer that gets items from queue."""
    while True:
        item = await queue.get()
        if item is None:  # Sentinel value to stop
            break
        print(f"Consumer {consumer_id} consumed: {item}")
        await asyncio.sleep(0.2)
        queue.task_done()

# Async worker pool pattern
async def async_worker(worker_id, task_queue, result_queue):
    """Async worker that processes tasks."""
    while True:
        task = await task_queue.get()
        if task is None:  # Sentinel value to stop
            break
        
        print(f"Worker {worker_id} processing task: {task}")
        await asyncio.sleep(random.uniform(0.1, 0.3))  # Simulate work
        
        result = f"Processed {task} by worker {worker_id}"
        await result_queue.put(result)
        task_queue.task_done()

# Async fan-out/fan-in pattern
async def async_fan_out(tasks, num_workers=3):
    """Fan-out tasks to multiple workers."""
    task_queue = asyncio.Queue()
    result_queue = asyncio.Queue()
    
    # Create workers
    workers = [
        asyncio.create_task(async_worker(i, task_queue, result_queue))
        for i in range(num_workers)
    ]
    
    # Add tasks to queue
    for task in tasks:
        await task_queue.put(task)
    
    # Add sentinel values to stop workers
    for _ in range(num_workers):
        await task_queue.put(None)
    
    # Wait for workers to finish
    await asyncio.gather(*workers)
    
    # Collect results
    results = []
    while not result_queue.empty():
        result = await result_queue.get()
        results.append(result)
    
    return results

# Async rate limiting pattern
class AsyncRateLimiter:
    """Async rate limiter using semaphore."""
    
    def __init__(self, rate_limit):
        self.rate_limit = rate_limit
        self.semaphore = asyncio.Semaphore(rate_limit)
        self.last_reset = time.time()
        self.reset_interval = 1.0  # Reset every second
    
    async def acquire(self):
        """Acquire rate limit token."""
        current_time = time.time()
        
        # Reset semaphore if interval passed
        if current_time - self.last_reset > self.reset_interval:
            self.semaphore = asyncio.Semaphore(self.rate_limit)
            self.last_reset = current_time
        
        await self.semaphore.acquire()

# Async circuit breaker pattern
class AsyncCircuitBreaker:
    """Async circuit breaker for fault tolerance."""
    
    def __init__(self, failure_threshold=5, timeout=60):
        self.failure_threshold = failure_threshold
        self.timeout = timeout
        self.failure_count = 0
        self.last_failure_time = None
        self.state = "CLOSED"  # CLOSED, OPEN, HALF_OPEN
    
    async def call(self, func, *args, **kwargs):
        """Call function with circuit breaker protection."""
        if self.state == "OPEN":
            if time.time() - self.last_failure_time > self.timeout:
                self.state = "HALF_OPEN"
            else:
                raise Exception("Circuit breaker is OPEN")
        
        try:
            result = await func(*args, **kwargs)
            if self.state == "HALF_OPEN":
                self.state = "CLOSED"
                self.failure_count = 0
            return result
        except Exception as e:
            self.failure_count += 1
            self.last_failure_time = time.time()
            
            if self.failure_count >= self.failure_threshold:
                self.state = "OPEN"
            
            raise e

# Async retry pattern
async def async_retry(func, max_attempts=3, delay=1.0, backoff=2.0):
    """Async retry with exponential backoff."""
    for attempt in range(max_attempts):
        try:
            return await func()
        except Exception as e:
            if attempt == max_attempts - 1:
                raise e
            
            wait_time = delay * (backoff ** attempt)
            print(f"Attempt {attempt + 1} failed: {e}. Retrying in {wait_time:.2f}s")
            await asyncio.sleep(wait_time)

# Async timeout pattern
async def async_timeout(func, timeout_seconds):
    """Execute function with timeout."""
    try:
        return await asyncio.wait_for(func(), timeout=timeout_seconds)
    except asyncio.TimeoutError:
        raise Exception(f"Operation timed out after {timeout_seconds} seconds")

# Real-world example: Async web scraper
async def async_fetch_url(url):
    """Simulate async URL fetching."""
    await asyncio.sleep(random.uniform(0.1, 0.5))
    if random.random() < 0.1:  # 10% failure rate
        raise Exception(f"Failed to fetch {url}")
    return f"Content from {url}"

async def async_scrape_urls(urls):
    """Scrape multiple URLs concurrently."""
    tasks = [async_fetch_url(url) for url in urls]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    
    successful = []
    failed = []
    
    for url, result in zip(urls, results):
        if isinstance(result, Exception):
            failed.append((url, str(result)))
        else:
            successful.append((url, result))
    
    return successful, failed

# Real-world example: Async data processor
async def async_data_processor(data_stream):
    """Process data stream with async generators."""
    # Filter even numbers
    even_filter = async_filter(data_stream, lambda x: x % 2 == 0)
    
    # Transform numbers
    transformer = async_transform(even_filter, lambda x: x * x)
    
    # Collect results
    results = []
    async for item in transformer:
        results.append(item)
        if len(results) >= 5:  # Limit results
            break
    
    return results

# Demonstration functions
async def async_generator_demo():
    """Demonstrate async generators."""
    print("=== Async Generator Demo ===")
    
    # Basic async generator
    print("Counting to 5:")
    async for number in async_count_up_to(5):
        print(f"  {number}")
    
    # Data stream
    print("\nData stream:")
    async for data in async_data_stream():
        print(f"  {data}")

async def producer_consumer_demo():
    """Demonstrate producer-consumer pattern."""
    print("\n=== Producer-Consumer Demo ===")
    
    queue = asyncio.Queue(maxsize=5)
    items = [f"item-{i}" for i in range(10)]
    
    # Start producer and consumers
    producer_task = asyncio.create_task(async_producer(queue, items))
    consumer_tasks = [
        asyncio.create_task(async_consumer(queue, i))
        for i in range(2)
    ]
    
    # Wait for producer to finish
    await producer_task
    
    # Send sentinel values to stop consumers
    for _ in range(2):
        await queue.put(None)
    
    # Wait for consumers to finish
    await asyncio.gather(*consumer_tasks)

async def worker_pool_demo():
    """Demonstrate worker pool pattern."""
    print("\n=== Worker Pool Demo ===")
    
    tasks = [f"task-{i}" for i in range(10)]
    results = await async_fan_out(tasks, num_workers=3)
    
    print("Results:")
    for result in results:
        print(f"  {result}")

async def rate_limiter_demo():
    """Demonstrate rate limiting."""
    print("\n=== Rate Limiter Demo ===")
    
    rate_limiter = AsyncRateLimiter(rate_limit=2)
    
    async def limited_operation(i):
        await rate_limiter.acquire()
        print(f"Operation {i} completed")
    
    # Run more operations than rate limit
    tasks = [limited_operation(i) for i in range(6)]
    await asyncio.gather(*tasks)

async def circuit_breaker_demo():
    """Demonstrate circuit breaker."""
    print("\n=== Circuit Breaker Demo ===")
    
    circuit_breaker = AsyncCircuitBreaker(failure_threshold=3, timeout=2)
    
    async def failing_operation():
        await asyncio.sleep(0.1)
        raise Exception("Simulated failure")
    
    # Test circuit breaker
    for i in range(6):
        try:
            await circuit_breaker.call(failing_operation)
            print(f"Call {i+1}: Success")
        except Exception as e:
            print(f"Call {i+1}: {e}")
        
        await asyncio.sleep(0.2)

async def retry_demo():
    """Demonstrate async retry."""
    print("\n=== Retry Demo ===")
    
    attempt_count = 0
    
    async def sometimes_failing_operation():
        nonlocal attempt_count
        attempt_count += 1
        await asyncio.sleep(0.1)
        
        if attempt_count < 3:
            raise Exception(f"Attempt {attempt_count} failed")
        return "Success!"
    
    try:
        result = await async_retry(sometimes_failing_operation, max_attempts=5)
        print(f"Final result: {result}")
    except Exception as e:
        print(f"All attempts failed: {e}")

async def web_scraper_demo():
    """Demonstrate async web scraping."""
    print("\n=== Web Scraper Demo ===")
    
    urls = [
        "https://example1.com",
        "https://example2.com",
        "https://example3.com",
        "https://example4.com",
        "https://example5.com"
    ]
    
    successful, failed = await async_scrape_urls(urls)
    
    print(f"Successful: {len(successful)}")
    for url, content in successful:
        print(f"  {url}: {content}")
    
    print(f"Failed: {len(failed)}")
    for url, error in failed:
        print(f"  {url}: {error}")

async def data_processor_demo():
    """Demonstrate async data processing."""
    print("\n=== Data Processor Demo ===")
    
    # Create data stream
    async def number_stream():
        for i in range(1, 20):
            yield i
            await asyncio.sleep(0.05)
    
    results = await async_data_processor(number_stream())
    print(f"Processed even squares: {results}")

if __name__ == "__main__":
    # Run all demonstrations
    asyncio.run(async_generator_demo())
    asyncio.run(producer_consumer_demo())
    asyncio.run(worker_pool_demo())
    asyncio.run(rate_limiter_demo())
    asyncio.run(circuit_breaker_demo())
    asyncio.run(retry_demo())
    asyncio.run(web_scraper_demo())
    asyncio.run(data_processor_demo())
