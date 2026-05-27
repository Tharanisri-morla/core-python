def cal(a,b):
    def add():
        return a+b
    def sub():
        return a-b
    def mul():
        return a*b
    def div():
        return a/b
    c=input("Enter a operator +,-,*,/")
    if c=="+":
        print(add())
    elif c=="-":
        print(sub())
    elif c=="*":
        print(mul())
    elif c=="/":
        print(div())
    else:
        print("Invalid input")
a = int(input("Enter"))
b= int(input("Enter"))
cal(a,b)
