
a = "nitish"
# print(id(a))

#for every object/variable we initiate, an address is stored in the memory. 

class Student:
    def __init__(self,name, age):
        self.name = name
        self.age = age
        
    def student_details(self):
        print(f"name:{self.name}, age:{self.age}")
    

    class Laptop:
        def __init__(self,brand,model):
            self.brand = brand
            self.model = model
        
        def laptop_details(self):
            print(f"Brand:{self.brand}, Model:{self.model}")
        
    # You can instantiate a object only when the class execution is finished. 
#     vishal_laptop = Laptop("Apple", "Macbook M5")
#     vishal_laptop.laptop_details()
# vishal = Student("Vishal", 25)
# vishal.student_details()
    laptop1 = Laptop("Apple", "M4 Air")
    print(id(laptop1.brand))

student1 = Student("Navya",22)
student2 = Student("Kavya",24)
# print(id(student1.name))
# print(id(student2.name))
student1.laptop1.laptop_details()
print(student1.laptop1.model)
print(student1.name)
print(id(student1.laptop1.brand))