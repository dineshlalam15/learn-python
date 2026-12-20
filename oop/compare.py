class compare: 
    
    def __init__(self, age: int, name: str):
        self.age = age
        self.name = name 
        
    def comparing_objects(self, other):
        return self.name == other.name and self.age == other.age
    
c1 = compare("nitish",24)
c2 = compare("Vishal",45)
print(c1.comparing_objects(c2))


#There's no inbuilt compare function for objects. We need to create our own function based on our requirement.