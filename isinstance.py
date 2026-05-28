def dec(func):
    def inner (x,y):
        if isinstance(x,str) and (y,str):
            print("Sending string")
            func(x,y)
        elif isinstance(x,int) and isinstance(y,int):
            print("Sending integer")
            func(x,y)
        else :
            print("Sending invalid")


    return inner
@dec
def fun2(x,y):
    print(x+y)
fun2(10,10)