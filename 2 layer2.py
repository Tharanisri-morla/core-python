def fun(x):
    def fun2(y):
        def fun3():
            y()
        return fun3
    return fun2
k=fun(20)
k(30)
@fun(10)
def greet():
    print("Hello")
greet()