
class Computer: 

    #Constructor: 
    def __init__(self, cpu: str | None, ram: str | None): 
        self.cpu = cpu
        self.ram = ram
        
    def config(self): 
        print(f"cpu: {self.cpu}, ram: {self.ram}")
        
comp1 = Computer("i5","16gb")
comp1.config()

# comp2 = Computer()
# comp2.config() #Throws error as Computer class requires 2 arguments - cpu, ram.


class demo1: 
    def __init__(self): 
        self.name = "Navin"
        self.age = 33
    
    def update(self):
        self.age = 45
        
    def update_age(self, age):
        self.age = age
        
    def compare(self, new_object) -> bool:
        """Comparing two objects of the same class(demo1)."""
        return self.name == new_object.name and self.age == new_object.age

d1 = demo1()
print(d1.name)
d2 = demo1()
print(d2.name)

d3 = demo1()
d3.name="Dinesh"
print(d3.name)
print(d3.age)
d3.age = 32
d3.update()
print("update() method triggered:",d3.age)
d3.update_age(55)
print("update_age() method triggered:",d3.age)

obj1 = demo1()
obj2 = demo1()
# obj2.update_age(43)
print("compare method calling(1):", demo1.compare(obj1, obj2))
print("compare method calling(2):", obj1.compare(obj2))