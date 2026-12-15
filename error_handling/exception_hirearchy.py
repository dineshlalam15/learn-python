"""
Base Exception is the root of all the exceptions.

⭐️ When the error belongs to BaseException (like KeyboardInterrupt, sys.exit()...)
    if you use normal Exception, the code inside the Except block doesn't execute and straightly goes to the terminal.
"""



def bad_catch():
    try:
        # raise KeyboardInterrupt("User clicked on Ctrl+C")
        raise ValueError("Incorrect Value")
    except Exception as e:
        print(f"Caught Exception: {e}")
    except BaseException as e: 
        print(f"Caught BaseException:{type(e).__name__}: {e}")
        
def swallowed():
    """
    This type of execution where exception gets caught and still it is ignored,
    without stopping the program. Because there is no raise, KeyboardInterrupt stops 
    right there and disappears—it was swallowed.
    """
    while True:
        try:
            text = input("Type Something: ")
        except BaseException:
            print("oops..! trying again...")
            raise #if you don't use raise here, the code goes in infinite loop. 
        # except Exception as e:
        #     print("ERRORRRRRRRRR!!!!!!!!") #This won't be printed in the terminal.
        #     raise e 

if __name__ == "__main__":
    swallowed()