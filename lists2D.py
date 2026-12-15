from typing import Any
list4 = [[1,2,3,4,5,6,6,7],["sony","canon","nikon","hasselblad","zeiss"]]
print("Pre Combined list (2D list):", list4)
print("list4[0]:",list4[0])
print("list4[1]:",list4[1])
print("list4[0][0]:", list4[0][0])
print("list4[1][0]:",list4[1][0])
print(f"length of list4[0]: {len(list4[0])}, lenght of list4[1]: {len(list4[1])}")

#Club both the lists into a single list 
combined_list = []
for i in range(len(list4[0])):
    combined_list.append(list4[0][i])
for i in range(len(list4[1])):
    combined_list.append(list4[1][i])
print("Combined List:",combined_list)

extend_list = []
extend_list.extend(list4[0])
extend_list.extend(list4[1])
print("By using .extend():", extend_list)

new_list = list4[0] + list4[1]
print("By using + operator:", new_list)

# Combining inner lists witout any extra space:
list4[0].extend(list4[1])
list4.remove(list4[1])
print(list4) #list4 is still a 2d list. 
list4 = list4[0]
print("Un-wrapped list4:",list4)

"""
IMPORTANT 🚨
💡 Simple Rule:
    [] or [1,2,3] → always new list
    a = existing_list → always a reference, no new list
"""

def _in_place_combine(items: list[list[Any]]) -> list[Any]:
    #Check: Catches both None and []
    if not items:
        return []
    
    res = items[0] #this is the reference to the items[0] not the copy of items[0].
    for i in range(1,len(items)):
        res.extend(items[i])
        #When we do this, items[0] is also modified, but expected for in-place extension. 
    return res

items = [['a','s','d','f'],[1,2],["Sandhya","Ramya","Araadhya","Ankush"],[True,False],[]]
print("_in_place_combine output:",_in_place_combine(items))

def _comprimise_combine(items: list[list[int]]):
    result = items[0].copy()
    for i in range(1,len(items)):
        result.extend(items[i])
    return result
print("compromise combining: ", _comprimise_combine([[1,2,2],[11,22,33,44],[9099],[-9,-18,-27]]))

