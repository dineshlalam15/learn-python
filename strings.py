print(type(55))
print(type("Dinesh"))
print(type('name'))

num = 88
print(type(num))
print(isinstance(num, int)) #Boolean Value 

"""
ininstance(object, classinfo) - RETURNS BOOLEAN VALUE
"""

str1 = "Dinesh's MacBook"
# str2 = 'Dinesh's Macbook' - Gives Error 
print(str1)
print(type(str1))
if isinstance(str1, str):
    print("str1 is a STRING")
else: 
    print("It is not a string")

#I want to print Dinesh's "MacBook"
# print("'Dinesh's "MacBook"") - Gives Error
print("Dinesh's \"MacBook\"") 
#backward slash(\) before the character will avoid it's special meaning. 

print('Dinesh' 'MacBook') #Python undestands to Concatinate it. 
name1 = 'Dinesh'
name2 = 'MacBook'
# print(name1 name2) - Gives Error
print(name1 + name2)
print(name1 + " " + name2)
print(name1 + ' ' + name2)

text = 'telusko'
print(text[0]) #Accessing via index
# print(text[9]) #Index out of range err.
print("Length:",len(text))
print(text[0:4])
print(text[1:8])
print(text[0:-1])
print(text[0:-3]) #Minus(-) symbol removes that many characters from the corner.  
print(text[-1:7])
print(text[0:-7]) #Gives Empty String
print(text[0:len(text)])

#Changing the String:
# text[0:3] = 'TEL'
# print(text) #Gives Error because you can't change an existing string.

#(\n) for a new line 
print("Dinesh has a MacBook \nM4 16GB RAM, 512GB RAM")