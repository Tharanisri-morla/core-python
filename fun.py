import functools

def dec(func):
    @functools.wraps(func)
    def Inner():
        func()
    return Inner

@dec
def fun():
    """This is Docstring"""
    print("Hello")

print(fun.__doc__)
print(fun.__name__)