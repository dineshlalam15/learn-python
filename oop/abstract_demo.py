"""
ABC - Abstract Bases Class
1. You cannot create an object of an abstract class. 
2. When creating an Abstract Class you need to inherit ABC class into that class.
3. The reason is to prevent anyone from instantiating directly, only subclass that define that abstract class can be initialised. 
3. You cannot directly create an abstract method. You shall use @abstractmethod decorator. 
"""

from abc import ABC, abstractmethod

class A(ABC):
    
    @abstractmethod
    def show(self):
        print("Class A Show")

class B(A):
    def show(self):
        super().show()
        print("Show Method - Class B(inherited from A)")

obj1 = B()
obj1.show()