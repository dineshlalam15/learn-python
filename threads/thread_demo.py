from time import sleep
from threading import Thread

# class Hello(Thread):
#     def run(self):
#         for i in range(5):
#             print("Hello",i+1)
#             sleep(0.3)

# class Hi(Thread):
#     def run(self):
#         for i in range(5):
#             print("Hi",i+1)
#             sleep(0.4)
            
# if __name__ == '__main__':
#     t1 = Hello()
#     t2 = Hi()
#     t1.start() #starting the threads
#     t2.start()

"""
Given the system power and the capacity - threads execute. 
They are not meant to be runned sequentially one after the other. 
We can't control the order of their execution, but we can atleast make them sleep/delay for sometime. 
by Implementing sleep() function. 

Executing threads we can a class approach or a function approach. 
the above mentioned method is the class approach. 
"""


def Hello1():
    for i in range(5):
        print("Hello1",i+1)
def Hi1():
    for i in range(5):
        print("Hi1",i+1)

if __name__ == '__main__':
    t1 = Thread(target=Hello1)
    sleep(0.2)
    t2 = Thread(target=Hi1)
    t1.start()
    t2.start()
    print("bye")