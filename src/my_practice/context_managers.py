"""Context Managers — My exploration of Python's context management protocol.

I kept seeing the `with` statement everywhere and wanted to understand
what's actually happening behind the scenes. This file is my practice
with writing custom context managers.

Key things I learned:
- A context manager needs __enter__ and __exit__ methods
- __exit__ receives exception info (type, value, traceback)
- Returning True from __exit__ suppresses exceptions
- contextlib makes it easy to create context managers with generators
"""

import os
import time
from contextlib import contextmanager


class Timer:
    """My implementation of a timer context manager.
    
    This is cleaner than manually calling time.time() before and after
    a code block. I use this all the time now.
    """
    
    def __init__(self, name="Code block"):
        self.name = name
        self.start = None
        self.end = None
    
    def __enter__(self):
        self.start = time.time()
        print(f"⏱️  Starting: {self.name}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.end = time.time()
        duration = self.end - self.start
        print(f"⏱️  Finished: {self.name} ({duration:.4f}s)")
        return False  # Don't suppress any exceptions


class ChangeDirectory:
    """Context manager for temporarily changing directories.
    
    I kept forgetting to cd back after os.chdir(), so I wrote this.
    Now I don't have to worry about it.
    """
    
    def __init__(self, path):
        self.path = path
        self.original_path = None
    
    def __enter__(self):
        self.original_path = os.getcwd()
        os.chdir(self.path)
        print(f"📁 Changed to: {os.getcwd()}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        os.chdir(self.original_path)
        print(f"📁 Restored to: {os.getcwd()}")
        return False


class SuppressErrors:
    """Context manager that suppresses specific exceptions.
    
    Similar to contextlib.suppress but I built it myself to understand
    how exception suppression works in context managers.
    """
    
    def __init__(self, *exception_types):
        self.exception_types = exception_types
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None and issubclass(exc_type, self.exception_types):
            print(f"🚫 Suppressed: {exc_type.__name__}: {exc_val}")
            return True  # Suppress the exception
        return False


@contextmanager
def file_manager(filename, mode):
    """Context manager using contextlib — so much simpler than writing a class!
    
    The @contextmanager decorator turns a generator into a context manager.
    Everything before yield is __enter__, everything after is __exit__.
    This is my preferred way to write context managers now.
    """
    f = None
    try:
        f = open(filename, mode)
        print(f"📂 Opened: {filename}")
        yield f
    finally:
        if f and not f.closed:
            f.close()
            print(f"📂 Closed: {filename}")


@contextmanager
def temp_value(obj, attr, temp_val):
    """Context manager to temporarily set an attribute value.
    
    Useful for testing — set a value, run code, then restore the original.
    """
    original = getattr(obj, attr)
    setattr(obj, attr, temp_val)
    try:
        yield obj
    finally:
        setattr(obj, attr, original)


# --- Testing my context managers ---

def test_timer():
    """Test the Timer context manager."""
    with Timer("simple computation"):
        total = sum(range(100000))
    assert total == sum(range(100000))


def test_suppress_errors():
    """Test the SuppressErrors context manager."""
    with SuppressErrors(ZeroDivisionError):
        result = 10 / 0  # This would normally crash!
    # If we get here, the error was suppressed
    
    # This should NOT be suppressed
    try:
        with SuppressErrors(ZeroDivisionError):
            raise ValueError("This should not be suppressed")
    except ValueError:
        pass  # Expected


def test_temp_value():
    """Test the temp_value context manager."""
    class Config:
        debug = False
    
    config = Config()
    assert config.debug is False
    
    with temp_value(config, 'debug', True):
        assert config.debug is True
    
    assert config.debug is False  # Should be restored


def test_file_manager():
    """Test the file_manager context manager."""
    test_file = "/tmp/test_context_manager.txt"
    
    # Write to file
    with file_manager(test_file, 'w') as f:
        f.write("Hello from my context manager!")
    
    # Read from file
    with file_manager(test_file, 'r') as f:
        content = f.read()
    
    assert content == "Hello from my context manager!"
    
    # Clean up
    os.remove(test_file)


if __name__ == "__main__":
    print("=== Testing Timer ===")
    test_timer()
    
    print("\n=== Testing SuppressErrors ===")
    test_suppress_errors()
    
    print("\n=== Testing temp_value ===")
    test_temp_value()
    
    print("\n=== Testing file_manager ===")
    test_file_manager()
    
    print("\nAll context manager tests passed!")
