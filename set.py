"""
Set: Collection of unordered unique elements. 
Set stores elements based on their hash values. 
List []
Tuple ()
Set {}
"""

set1 = {34,56,22,1,90,221} 
print("set1:",set1)
print(21 in set1)
print(56 in set1)
print("Length:",len(set1))
print("Type:",type(set1))

#Initializing new set: 
set2={}
print("Type:",type(set2))

#There is a direct function to initialise set
set3 = set()
print("Type:",type(set3))

set2 = {'a','e','i','o','u'}
set3 = set('abcde')
print("set2",set2)
print("set3",set3)
print(f"set2 - set3: {set2-set3}, Length of set2 - set3: {len(set2-set3)}")
print(f"set2 | set3: {set2|set3}, Length of set2 | set3: {len(set2|set3)}")
print(f"set2 & set3: {set2&set3}, Length of set2 & set3: {len(set2&set3)}")
print(f"set2 ^ set3: {set2^set3}, Length of set2 ^ set3: {len(set2^set3)}")

"""
set2 - set3 = Removes all the common elements. 
set2 | set3 = clubs both the sets (considering set can't have duplicates).
set2 & set3 = Considers only common elements.
set2 ^ set3 = Removes all the common elements. 

set('abcde') - 'abcde' is a string that is iterable to set takes it as {'a','b','c','d','e'}
If you want set to consider 'abcde' as an entire single string, then set(['abcde'])
You can also give set = {'abcde'} takes like a single string only as we are giving directy in {}.
"""

set4 = set(['ab','cd','ef','gh'])
print("set4:",set4)
print("Length of set4:",len(set4))


