tup = [1,2,34,54,5,67,8,99,9009]
print(type(tup))

tup = (22,22,3,4,5,6,6,77,8,8)
print(type(tup))

tup = 22,3,4,5,11,222,32,12123
print(type(tup))
print(max(tup))
print(min(tup))

tup=len("Dinesh"),11,23212
print(type(tup))
print(tup)
print(min(tup)) 
print(max(tup))

"""
1. If different types of datatypes present in a tuple, you can't use max/min. 
2. Tuples are immutable. 
"""

tup = 0,1,2,3,4,5,6,7,8,9,10,11
print(tup[3])
# tup[3] = 22
# print(tup[3]) - Gives Error because tuple is immutable.

tupA = ('navin', 29, 69000)
print("tupA:",tupA)
name, age, salary = tupA #Three values will be assigned to respective values of tupA
print("name:",name)
print("age:",age)
print("salary:",salary)

#tup.count() is for how many times a element occurs in a tuple 
tupB = (1,2,3,3,3,3,3,3,3,3,4,4,4,4,5,6,6,6,6,6,67,88,99,909009)
print("tupB", tupB)
print("Number of times 3 appeared:", tupB.count(3))
print("Number of times 4 appeared:", tupB.count(4))
