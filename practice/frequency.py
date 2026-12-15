"""
Calculating frequencies of the elements in the [].
"""
from collections import Counter, defaultdict

numbers = [1,1,1,2,3,3,4,4,5,6,6,7,7,8,9,9,9,9,9,9]
frequencies = {}
for element in numbers:
    frequencies[element] = frequencies.get(element,0)+1
print(frequencies)

#Using if else: 
freq={}
for element in numbers:
    if element in freq:
        freq[element] += 1 
    else:
        freq[element] = 1
print(freq)


#A special Counter function is already available in collections to count frequencies. 
freq_count = Counter(numbers)
print(freq_count) #return Counter object. 
print("Using Counter() function:",dict(freq_count))

#Using defaultdict(int) from collections: 
default_dict_freq = defaultdict(int) #Initializes a dict with value 0
for element in numbers:
    default_dict_freq[element] += 1
print("Using defaultdict function:",dict(default_dict_freq))