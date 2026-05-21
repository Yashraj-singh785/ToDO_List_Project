from functools import wraps


def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"\n[LOG] Running: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper