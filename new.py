def dec(func):
    def inner(x,y):
        re=func(x,y)
        re*=re
        return re
    return inner
@dec
def fun2(a,b):
    return a+b
print(fun2(15,25))
