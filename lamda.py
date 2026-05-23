#   Explain the difference between:
# map(str, [1, 2, 3])
# map(lambda x: str(x), [1, 2, 3])
# Which one is faster and why?
# s=list(map(str, [1, 2, 3])) this is faster because we are using build in function
# print(s)
print(list(map(lambda x: str(x), [1, 2, 3])))