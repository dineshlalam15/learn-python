# a = 3
# b = 4
# print(a+b)
# print(int.__add__(a,b))

#Method Overloading 
class Student:
    def __init__(self,m1,m2):
        self.m1 = m1
        self.m2 = m2 
    
    def sum(self, a=None, b=None, c=None):
        if a != None and b!= None and c != None:
            return a+b+c
        elif a!= None and b!= None:
            return a+b
        elif b != None and c != None:
            return b+c
        elif a != None and c != None:
            return a+c
        else:
            return a
    
s1 = Student(32,32)
print(s1.m1)
print(s1.sum(5,55))
print(s1.m1)

#Method Overriding: 
class A:
    def __init__(self):
        pass
    
    # def show(self):
    #     print("A Show")
    
    def helper(self):
        print("helper method of Class A")

class B(A):
    
    def show(self):
        print("B Show")
        
    def helper(self): #Overrides helper function in class A. 
        super().helper() #If I use super(), helper method of Parent class gets executed first. 
        print("helper method of Class B")
    
a1 = A()
# a1.show() #Can't use show() function because parent object can't use child class methods.

b1 = B()
b1.helper()
