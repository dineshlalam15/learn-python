
from ast import literal_eval
list1 = [21,3,33,44,23,23,90]
print(f"List1: {list1}, Length of List1: {len(list1)}")

#Accessing elements in the list
for i in range(len(list1)):
    print(f"list1[{i}]: {list1[i]}")

#Reverse Order
print(f"Last element: {list1[-1]}")
print(f"Second last element: {list1[-2]}")


"""
Accessing elements in reverse order:
Method 1: 
    range(start, stop, step)
    len1 = range(6,-1,-1) goes from 6 to 0. 
    
Method 2:
    iterated through direct reversed() function.

Method 3:
    Slicing [::-1]
    starts from end, go to beginning, step -1.
"""

print("METHOD 1:")
for i in range(len(list1)-1,-1,-1):
    print(f"list1[{i}]: {list1[i]}")  

print("METHOD 2:")
for element in reversed(list1):
    print(element)

print("METHOD 3:")
for element in list1[::-1]:
    print(f"Index: {list1.index(element)}, Element: {element}")
    
    
list2 = ["Dinesh",24,"Accenture"]
print(list2.index("Dinesh"))
print(list2.index("Accenture"))
# print(list2.index("Vihaan")) - Raises Value Error (element not found).

#Safe Approach: 
if "Dinesh" in list2:
    print("Index of Dinesh",list2.index("Dinesh"))
    
#Finding index what if there are duplicates in the list? 
list3 = [3,33,3,99,3,10,4,33]
print("index of 3 in list3:",[idx for idx in range(len(list3)) if  list3[idx]== 3])
print("index of 33 in list3:",[list3.index(element) for element in list3 if element == 33]) 
# In the above line both the times it return [1,1] because index() function always consider first occurence only. 

#Simplified form: 
idx = []
for i in range(len(list3)):
    if list3[i] == 3:
        idx.append(i)
print(idx)

list3a = [12,1,0,98,77,21,12,12,1,2,12,0,0,0,0,87]
"""
for element in list3a:
    idx3a = [list3a.index(element) if element == 0 else Continue]
print("Positions of 0 in list3a:",idx3a)

Problem 
    1: list.index() always returns the first occurance only. 
    2. Continue is a class - con't be used in list comprehensions. 

Always go with index iteration to find the index. 
"""
idx3a = [i for i in range(len(list3a)) if list3a[i] == 0]
print("Positions of 0 in list3a:",idx3a)
        