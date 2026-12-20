"""
Two types of variables: 
1. Class Variables(static variables) - common for entire class. 
2. Instance Variables - can alter for instance/object. 
"""

class Car: 
    
    mileage = 12 #Class Variable. 
    """
    If I change the class variable here, it will get changed to all the instances of the class. 
    """
    
    def __init__(self):
        #Instance Variables. 
        self.company = "Volkswagen"
        self.model = "Virtus"
        #the varible inside __init__ will override the same variable present in the class scope. 
    
    def print_details(self):
        print(f"company: {self.company}, model: {self.model }, mileage: {self.mileage}")

car1 = Car()
car1.print_details()
car2 = Car()
car2.print_details()

car1.company = "Toyata"
car1.model = "Fortuner"
car2.model = "Taigun"
car1.print_details()
car2.print_details()

#using the instance I can access the class variable and alter it! 
car2.mileage = 10
car2.print_details()
car1.print_details() #As I only changed car2 mileage value, car1 will still be the default mileage value only. 


"""
Here, when you say car2.mileage = 10, you are not altering the original mileage class variable. 
You are creating a car2.__mileage__ in that car2 instance and shadowing the original mileage class variable.
"""

del car2.mileage
car2.print_details() #car2 fallbacks to original class variable mileage value as shadowed value is deleted. 