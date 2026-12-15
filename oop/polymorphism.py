"""
Polymorphism means "many forms" and allows different classes to be treated as instances 
of the same class through a common interface. It enables a generic function or method to 
operate on vastly different types of objects, with each object executing the method call 
in its own specific way.
"""

class dog():
    def sound(self):
        return "bow"

class cat():
    def sound(self):
        return "meow"

def animal_sound(animal):
    print(animal.sound())

animal_sound(dog())
animal_sound(cat())