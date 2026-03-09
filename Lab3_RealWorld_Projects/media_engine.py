# media_engine.py

def monitor(func):
    """Decorator for logging processing status."""
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = func(*args, **kwargs)
        print("Processing Completed")
        return result
    return wrapper

def signal_shutdown(power, calls=0):
    """Recursive function to simulate tower power down."""
    if power <= 0:  # Base case
        return calls
    
    print(f"Current signal strength: {power}")
    # Recursion: decrement power and increment call count
    return signal_shutdown(power - 1, calls + 1)

def play_count_stream(limit):
    """Generator for tracking media play counts (squared even numbers)."""
    for i in range(limit):
        if i % 2 == 0:
            yield i ** 2