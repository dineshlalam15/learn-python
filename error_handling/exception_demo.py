def fact(num):
    if num == 1:
        return num
    return num * fact(num-1)

def divison(a: int, b: int):
    try:
        return a/b
    except Exception:
        print("Error: Denominator shouldn't be 0")

def multi_exception(a: int, b: int):
    try: 
        return a/b
    except ValueError as value_error:
        raise value_error
    except ZeroDivisionError as zero_division:
        raise zero_division
    except Exception as error: 
        raise error
    finally:
        print("resource closed.")
    
if __name__ == "__main__":
    a = int(input("Enter the value of a:"))
    b = int(input("Enter the value of b:"))
    # print("Result:",divison(a,b))
    # print("End of the function") 
    
    print(multi_exception(a,b))