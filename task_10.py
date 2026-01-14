import time

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Function {func.__name__} took {end_time - start_time:. 4f} seconds.")
        return result
    return wrapper

@timer
def new_computation(n):
    return sum(n ** i for i in range (0, n))

numbers = [1, 2, 3, 4, 5]
square_root_list = [number ** 0.5 for number in numbers]

if len(numbers) == 10:
    square_root_list[9]


