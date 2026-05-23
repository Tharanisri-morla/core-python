# Use filter() to remove all vowels from a string and print the final string.

st = "Hello"
def vowels(x):
    l = "AEIOU aeiou"
    return x not in l

m=list(filter(vowels,st))
print(m)