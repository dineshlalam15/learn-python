from typing import Self
class computer: 
    def config(self): #self is the object we are passing. 
        print("i5, 16GB RAM, 512SSD")
        
a = '8'
print(type(a))
com1 = computer() #Initialising computer object "() is necessary to create the instance."
print(type(com1))
print(type(computer()))

# config() - gives error 
computer.config(com1)  #If we want to use a method from a class, we need to mention the class.method(). 
com2 = computer()
computer.config(com2)
print(type(computer.config)) #With parentheses () — asks for the type of the return value.

#OR we can also call the config method using the object itself. 
com1.config()
com2.config() 
print(type(com1.config)) #With parentheses () — asks for the type of the return value.
#Both works because, com1 & com2 are computer class based objects only. so they take reference from the class. 

#For example: 
a = 5
len = a.bit_length()
print(len)


