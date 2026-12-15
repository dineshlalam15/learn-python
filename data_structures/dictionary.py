dict1 = {"a":1, "b":2, "c":12.90, "d":'Dinesh', "e":55.09}
print("Dictionary:", dict1)
print("Length of the dict:", len(dict1))
print("All keys in the dict:", dict1.keys()) #Returns dict object. 
print("Keys:",list(dict1.keys()))
print("All values in the dict:", dict1.values())
print("Values:",list(dict1.values()))
print("All items in the dict:", list(dict1.items()))

#Traversal in dictionary:
for element in dict1:
    #When iterating the dict, we get keys. 
    print(element) #element's are keys here. 
    print(dict1.get(element)) #Values
    
#Iterating keys directly: 
for element in dict1.keys():
    print(element)
    print(dict1.get(element))
    
#Iterating values: 
for element in dict1.values():
    print(element)

#Iterating both keys & values:
for key,value in dict1.items():
    print(f"Key: {key}, Value: {value}")
    
dict1.pop("a") #Key "a" is removed. 
print("Updated Dictionary:", dict1)
dict1.clear() #All elements will be cleared. 
print("Dict1:", dict1)