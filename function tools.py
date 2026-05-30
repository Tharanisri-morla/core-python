import functools
import time


def timer(func):
    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        start=time.time()
        print("Started: ",start)
        print(f"Sum : {func(*args,**kwargs)}")
        end = time.time()
        print(f"End : ",end)
        print("Time taken: ",end-start)
    return wrapper
@timer
def add(x,y):
    """This is a Doc String"""
    su=0
    for i in range(1,x+y+1):
        su +=i
    return su
add(20,30)
print(add.__doc__)
print(time.asctime())
print(list(time.asctime().split()))
