class thread:
    def do(self):
        for i in range(5):
            print("Hello ", i+1)


class thread1:
    def do(self):
        for i in range(5):
            print("Hi ", i+1)
            
if __name__ =='__main__':
    t1 = thread()
    t2 = thread1()
    
    t1.do() #First executes do function in thread class. 
    t2.do() #Next executes do function in thread1 class.

"""
But what if I want to execute hello & hi simultaneously?
Executing different things at the same time. 
This is where we can use threads. Multiple things are executing at the same time. 
How we can implement thread? - By using a Thread Class. 
"""

