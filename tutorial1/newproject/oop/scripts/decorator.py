def Decorator(func):

    def wrapper():
        print("Before the function.")
        func()
        print("After function.")
    return wrapper


@Decorator
def say_hello():
    print("Hello")    
say_hello()