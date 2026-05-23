#  Given a list of numbers:
# [5, 10, 15, 20, 25, 30]
# Perform the following in a single pipeline:
# • Use map() to square each number
# • Use filter() to keep only numbers divisible by 5
# • Use reduce() to calculate the sum of remaining numbers
print(list(map(lambda x:x*x, [5, 10, 15, 20, 25, 30]  )))
print(list(filter(lambda x:x%5==0,[5, 10, 15, 20, 25, 30])))
from functools import reduce
print(reduce(lambda x,y:x+y,[5, 10, 15, 20, 25, 30]))