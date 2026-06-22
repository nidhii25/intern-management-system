import time
from functools import wraps

def log_performance(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start_time = time.time()

        result = func(*args, **kwargs)

        end_time = time.time()

        print(f"Function Name : {func.__name__}")
        print(f"Execution Time : {end_time - start_time:.6f} seconds")
        print(f"Result : {result}")

        return result

    return wrapper