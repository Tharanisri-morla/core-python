# What happens if the lambda passed to reduce() accepts only one parameter or
# three parameters? Explain the output or error.
from functools import reduce
# l=reduce(lambda x:x*x,map(int,input().split()))
#  we  get the following 1 2 3
# Traceback (most recent call last):
#   File "C:\Users\thara\PycharmProjects\PythonProject2\reduce 2.py", line 4, in <module>
#     l=reduce(lambda x:x*x,map(int,input().split()))
# TypeError: <lambda>() takes 1 positional argument but 2 were given

l=reduce(lambda x,y,z:x+y+z,map(int,input().split()))
# we  get the following
# 1 2 3
# Traceback (most recent call last):
#   File "C:\Users\thara\PycharmProjects\PythonProject2\reduce 2.py", line 11, in <module>
#     l=reduce(lambda x,y,z:x+y+z,map(int,input().split()))
# TypeError: <lambda>() missing 1 required positional argument: 'z'
