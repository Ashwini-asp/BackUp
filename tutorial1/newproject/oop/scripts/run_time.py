import time

def decorator(func):
    def wrapper():
        start_time = time.time()
        print(start_time)
        func()
        end_time = time.time()
        print(end_time)
        print(f"Time for exicution is: {end_time-start_time} sec")
    return wrapper

@decorator
def my_func():
    for i in range(5):
        print(i)
my_func()