def dec(func):
    def inner(x, y):
        func(x*y, x/y)
        print("Ending this function")

    return inner


@dec
def fun(a, b):
    print(a, b)
    print(a + b)
print(f"fun:{fun}")


fun(10,20)