"""Async Basics — My first steps into asynchronous Python programming.

Async programming was the hardest concept I've learned so far. The idea
that code can "pause" and let other code run is still a bit mind-bending.
But I'm starting to see the power of it, especially for I/O operations.

Key things I learned:
- async def creates a coroutine
- await pauses the coroutine until the awaited thing completes
- asyncio.run() starts the event loop
- asyncio.gather() runs multiple coroutines concurrently
- async is NOT the same as multi-threading!
"""

import asyncio
import time


async def simple_coroutine():
    """The simplest possible async function.
    
    A coroutine is just a function defined with 'async def'.
    It doesn't run until you await it or schedule it.
    """
    print("Hello from a coroutine!")
    return 42


async def delayed_greeting(name, delay):
    """A coroutine that simulates waiting (like an API call).
    
    asyncio.sleep() is the async version of time.sleep().
    It yields control back to the event loop while waiting.
    """
    print(f"Starting greeting for {name}...")
    await asyncio.sleep(delay)  # Non-blocking wait!
    print(f"Hello, {name}! (waited {delay}s)")
    return f"Greeted {name}"


async def sequential_greetings():
    """Running coroutines one after another — NOT concurrent.
    
    This is how I first wrote async code, which kind of defeats
    the purpose. But it's good to understand the difference.
    """
    start = time.time()
    
    await delayed_greeting("Alice", 1)
    await delayed_greeting("Bob", 1)
    await delayed_greeting("Charlie", 1)
    
    duration = time.time() - start
    print(f"Sequential took {duration:.2f}s")
    return duration


async def concurrent_greetings():
    """Running coroutines concurrently — THIS is the power of async!
    
    Using asyncio.gather() runs all coroutines at the same time.
    Since they're all waiting (sleeping), they overlap.
    Total time ≈ 1 second instead of 3!
    """
    start = time.time()
    
    results = await asyncio.gather(
        delayed_greeting("Alice", 1),
        delayed_greeting("Bob", 1),
        delayed_greeting("Charlie", 1),
    )
    
    duration = time.time() - start
    print(f"Concurrent took {duration:.2f}s")
    print(f"Results: {results}")
    return duration


async def fetch_data(url, delay):
    """Simulating an API call — the classic async use case.
    
    In real code, this would be something like:
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            return await response.json()
    
    But for practice, I'm just using sleep to simulate the wait.
    """
    print(f"Fetching from {url}...")
    await asyncio.sleep(delay)
    print(f"Got data from {url}")
    return {"url": url, "data": f"Response from {url}"}


async def fetch_multiple_apis():
    """Fetching from multiple APIs concurrently.
    
    This is where async really shines — instead of waiting for each
    API call one by one, we fire them all off and collect results.
    """
    start = time.time()
    
    results = await asyncio.gather(
        fetch_data("api.example.com/users", 0.5),
        fetch_data("api.example.com/posts", 0.8),
        fetch_data("api.example.com/comments", 0.3),
    )
    
    duration = time.time() - start
    print(f"Fetched {len(results)} APIs in {duration:.2f}s")
    return results


# My simple async task runner
async def task_with_timeout():
    """Using asyncio.wait_for to add timeouts.
    
    Learned this the hard way — without timeouts, a hung API call
    can freeze your entire program.
    """
    try:
        result = await asyncio.wait_for(
            delayed_greeting("Slow Server", 5),
            timeout=2.0
        )
        return result
    except asyncio.TimeoutError:
        print("⏰ Operation timed out!")
        return "timeout"


async def main():
    """Main async function — entry point for all my tests."""
    print("=" * 50)
    print("ASYNC BASICS — My Practice")
    print("=" * 50)
    
    print("\n--- Simple Coroutine ---")
    result = await simple_coroutine()
    assert result == 42
    
    print("\n--- Sequential vs Concurrent ---")
    seq_time = await sequential_greetings()
    con_time = await concurrent_greetings()
    # Concurrent should be significantly faster
    assert con_time < seq_time
    
    print("\n--- Fetching Multiple APIs ---")
    results = await fetch_multiple_apis()
    assert len(results) == 3
    
    print("\n--- Timeout Handling ---")
    result = await task_with_timeout()
    assert result == "timeout"
    
    print("\n✅ All async tests passed!")


# This is how you run async code — asyncio.run() starts the event loop
if __name__ == "__main__":
    asyncio.run(main())
