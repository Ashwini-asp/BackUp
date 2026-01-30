def count_up(n):
    for i in range(n):
        yield i
    

def run():
    for num in count_up(5):
        print(num)