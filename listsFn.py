list1 = [5, 1, 3, 9, 7, 2, 0, 4, 6]

"""
len(list) - Length of the list 
sum(list) - Sum of all the elements in the list
max(list) - Maximum element in the list 
min(list) - Minimum element in the list
sorted(list) - Sort elements in the list - Creates a new list and returns. 
list.sort() - Modifies the existing list and returns. 
reversed(list) - Returns a reversed iterator for the list. So list(reversed(<name of the list>))
"""

print("Length of the list:", len(list1))
print("Sum of all the elements in the list: ", sum(list1))
print("Maximum element in the list:", max(list1))
print("Minimum element in the list:", min(list1))
print("List Sorted:", sorted(list1)) #New list is created. 
print("Reversed List:", list(reversed(list1))) #New list is created.
print("sort() fun used:", list1.sort())
print(list1)