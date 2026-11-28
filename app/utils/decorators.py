import time

def log_function(func):
    def wrapper(*args, **kwargs):
        print("Function Started")
        result = func(*args, **kwargs)
        print("Function Completed")
        return result

    return wrapper

def time_function(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()

        result = func(*args, **kwargs)

        end_time = time.time()
        print("Execution Time:", end_time - start_time, "seconds")

        return result

    return wrapper