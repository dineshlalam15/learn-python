class A:
    def feature1(self):
        print("Feature 1 working!")
        
class B(A):
    
    def feature1(self):
        print("Feature 1 not working")
    def feature2(self):
        print("Feature 2 working!")
    def feature3(self):
        print("Feature 3 working!")

class C(A,B):
    #If B inherits A class, C(A,B) throws errror, it needs to be C(B,A). | MRO (Method Resolution Order).
    #Order of the class given inside the paranthesis decide which function will be called/overridden. 
    def feature5(self):
        print("Feature 5 working!")


obj_c = C()
obj_c.feature1() 
#C(A,B): feature1 of class A gets executed. 
#C(B,A): feature1 of class B gets executed. 
obj_c.feature5()