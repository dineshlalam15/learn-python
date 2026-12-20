"""
If you create object of subclass, it will first try to find init of subclass,
if it is not found, then it will call init of super class. 
"""

class A:
    def __init__(self):
        print("Class A __init__")
        
# class B(A):
class B:
    def __init__(self):
        # super().__init__()
        print("Class B __init__")
        
# b = B() 
#prints class B __init__ without super keyword. 
#prints class A & B __init__ with super keyword. 

class C(B,A):
    #MRO - which class is first, that function only gets executed on super() keyword.
    def __init__(self):
        super().__init__() 
        print("Class C __init__")

c1 = C()