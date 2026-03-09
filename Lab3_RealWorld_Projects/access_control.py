# access_control.py

def audit_log(func):
    """Decorator for logging authorization status."""
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

def compute_access_level(control, artist_len):
    """Calculates access level based on provided formula."""
    return (control * 3) + artist_len

def validate_access(level, threshold):
    """Compares access level against the safety threshold."""
    if level >= threshold:
        return "ACCESS GRANTED"
    return "ACCESS DENIED"