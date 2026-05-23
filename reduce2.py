#  Use reduce() to concatenate a list of characters into a single string.
# Example input: ['P', 'y', 't', 'h', 'o', 'n'].
from  functools import reduce
u=['P', 'y', 't', 'h', 'o', 'n']
print(reduce(lambda x,y:x+y,u))