class Job:
    
    #Constructor
    #Initializing 2 variables. 
    def __init__(self, height, width):
        # self.height = height
        # self.width = width 
        
        #underscore is private by convention.
        self._height = height #_height is a private variable, shall be accessed only in this class. 
        self._width = width #_width is a private variable, shall be accessed only in this class. 
        
    
    """
    @property - getter decorator
    @x.setter - called for setter. obj.x = value
    @x.deleter - called for delete obj.x
    
    Rule: All three methods must have the same name as the property (width). 
    Only the decorator changes.
    """
    
    @property
    def width(self):
        return self._width
    
    @width.setter
    #Without @property decorator assigned above, this @width.setter would throw an error.
    def width(self, new_width):
        if new_width > 0:
            self._width = new_width
        else:
            print("Width should be greater than 0")
            
    @width.deleter
    def width(self):
        self._width = None

rectangle = Job(5,6)
# print("Height of the rectangle:",rectangle.height)
# print("Width of the rectangle:",rectangle.width)
print("Height of the rectangle:",rectangle._height)
print("Width of the rectangle:",rectangle._width) #But it is not a good practice to use the private variables outside the class Job. 

# print(rectangle.width()) - Gives an Error, width is not a function but an attribute. @property turns it like an attribute
print(rectangle.width)
# rectangle.width(5) - Giver error because we can't assign value for an attributor just like this.try
rectangle.width = 2
print(rectangle.width)

del rectangle.width
print(rectangle.width)
