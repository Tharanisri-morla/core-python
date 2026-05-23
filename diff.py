# 1. Explain the difference between map(), filter(), and reduce() in Python.
# • What does each function return?
# • When should you prefer lambda functions over normal functions?







print(list(map(lambda x:x*x, [5, 10, 15, 20, 25, 30]  )))
print(list(filter(lambda x:x%5==0,[5, 10, 15, 20, 25, 30])))
from functools import reduce
print(reduce(lambda x,y:x+y,[5, 10, 15, 20, 25, 30]))