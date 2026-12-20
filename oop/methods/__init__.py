"""
3 types of methods: 
1. Class Method 
2. Static Method
3. Instance Method

In variables, class variables and static variables are same, here the story is different. 
"""

import math

class Student: 
    
    school = "Etasi Timpany"
    
    # def __init__(self):
    #     pass
    #Method overloading is not possible in constructors - python.
    
    # def __init__(self, sub1=None, sub2=None, sub3=None):
    #     self.sub1 = sub1
    #     self.sub2 = sub2
    #     self.sub3 = sub3
    
    def __init__(self, *sub):
        self.sub = sub
        
    # def average(self): 
    #     return (self.sub1 + self.sub2 + self.sub3)/3
    
    def average(self, *sub):
        # self.sub = sub
        # if not self.sub:
        #     raise ValueError("No marks available")
        return sum(self.sub)/len(self.sub)
    
    # def find_avg(self, sub1, sub2, sub3):
    #     self.sub1 = sub1
    #     self.sub2 = sub2
    #     self.sub3 = sub3
    #     return (self.sub1 + self.sub2 + self.sub3)/3
    
    def roundoff_average(self):
        avg = (self.sub1 + self.sub2 + self.sub3) / 3
        decimal_part = avg - int(avg)
        if decimal_part > 0.5:
            return math.ceil(avg)   
        else:
            return math.floor(avg)
    
    def info(cls):
        return cls.school
    
    def modify_school(self, new_school: str):
        self.school = new_school
    


# nitish = Student()
# print(nitish.find_avg(22,33,44))
# print(nitish.sub1)

# dinesh = Student(32,11,22)
# print(dinesh.average())

priya = Student(2,2,2,2,2,2,2)
print(type(priya))
print(priya.average())
print(priya.average(21,11,222,454,445,333,111))