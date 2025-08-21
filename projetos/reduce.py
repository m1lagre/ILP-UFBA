from functools import reduce

def reducer(acc, var):
    return acc+var

numbers = [1, 2, 3, 4] 

print (reduce(sum, numbers))