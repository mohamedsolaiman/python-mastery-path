"""Advanced Decorators — My deep dive into Python decorators.

After learning the basics of decorators, I wanted to understand them better.
This file contains my practice with more advanced decorator patterns.

Key things I learned:
- Decorators with arguments need an extra level of nesting
- functools.wraps preserves the original function's metadata
- Class-based decorators are also possible
- Stacking decorators is powerful but order matters
"""

import functools
import time


def timer(func):
    """My implementation of a timing decorator.
    
    Learned this pattern from reading about profiling Python code.
    It wraps any function and prints how long it took to execute.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper


def retry(max_attempts=3, delay=1):
    """Decorator with arguments — this one took me a while to understand.
    
    The key insight: when a decorator takes arguments, you need THREE
    levels of nesting:
    1. The outer function receives the decorator arguments
    2. The middle function receives the function being decorated
    3. The inner function receives the arguments of the decorated function
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts == max_attempts:
                        print(f"Failed after {max_attempts} attempts: {e}")
                        raise
                    print(f"Attempt {attempts} failed, retrying in {delay}s...")
                    time.sleep(delay)
        return wrapper
    return decorator


def validate_input(**validators):
    """Decorator that validates function arguments using provided validators.
    
    I wrote this to understand how to build flexible decorators that can
    check input types and values before a function runs.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for param_name, validator in validators.items():
                if param_name in kwargs:
                    value = kwargs[param_name]
                    if not validator(value):
                        raise ValueError(
                            f"Validation failed for {param_name}: {value}"
                        )
            return func(*args, **kwargs)
        return wrapper
    return decorator


class CountCalls:
    """Class-based decorator — learned that classes can be decorators too!
    
    The __call__ method makes an instance callable, which is what makes
    this work as a decorator. This is useful when you need to maintain
    state (like counting calls).
    """
    
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.count = 0
    
    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"Call #{self.count} of {self.func.__name__}")
        return self.func(*args, **kwargs)


# --- Testing my decorators ---

@timer
def slow_function():
    """A slow function to test the timer decorator."""
    total = 0
    for i in range(1000000):
        total += i
    return total


@retry(max_attempts=3, delay=0.5)
def unreliable_function():
    """Simulating an unreliable operation to test the retry decorator."""
    import random
    if random.random() < 0.7:
        raise ConnectionError("Connection failed!")
    return "Success!"


@validate_input(age=lambda x: x >= 0, name=lambda x: len(x) > 0)
def create_person(name, age):
    """Test function for the validate_input decorator."""
    return f"Person: {name}, Age: {age}"


@CountCalls
def say_hello(name):
    """Test function for the CountCalls decorator."""
    return f"Hello, {name}!"


def test_timer_decorator():
    """Test the timer decorator."""
    result = slow_function()
    assert result == sum(range(1000000))


def test_count_calls_decorator():
    """Test the CountCalls decorator."""
    say_hello("World")
    say_hello("Python")
    say_hello("Mohamed")
    assert say_hello.count == 3


def test_validate_input_decorator():
    """Test the validate_input decorator."""
    # Valid input should work
    result = create_person(name="Mohamed", age=25)
    assert "Mohamed" in result
    
    # Invalid age should raise ValueError
    try:
        create_person(name="Test", age=-5)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass  # Expected


if __name__ == "__main__":
    print("=== Testing Timer Decorator ===")
    test_timer_decorator()
    
    print("\n=== Testing CountCalls Decorator ===")
    test_count_calls_decorator()
    
    print("\n=== Testing Validate Input Decorator ===")
    test_validate_input_decorator()
    
    print("\n=== Testing Retry Decorator ===")
    try:
        result = unreliable_function()
        print(f"Result: {result}")
    except ConnectionError:
        print("All attempts failed")
    
    print("\nAll tests passed!")
