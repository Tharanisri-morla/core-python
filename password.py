def valid(fun):
    def inner():
        user=input("user:")
        password=input("Password:")
        if user=="tharani" and password=="12345":
            return fun()
        else:
            return "Incorrect user name or password"
    return inner
@valid
def secure_file():
    return "secured file"
f=secure_file()
print(f)



