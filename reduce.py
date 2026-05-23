# Use functools.reduce() with a lambda to find the largest number from a given
# list Dynamically.

from functools import reduce
l = reduce(lambda x,y: x if x>y else y,map (int,input().split()))
print(l)
