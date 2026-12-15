def greater_first(func):
    """This is like a custom decorator. There will be inbuilt decorators also. """
    def wrap(a,b): #usually people use wrap as the inner function name in decorators. 
        if a < b:
            a,b = b,a #swapping
        return func(a,b)
    return wrap

def log_result(func):
    """
    The number of positional arguments you are taking in wrap should be equal with func. 
    variable length arguments is an issue. so here instead of using a,b we can use *args to accept more arguments. 
    """
    def wrap(a,b):
        print("print inputs:",a,",",b)
        return func(a,b)
    return wrap

@log_result
@greater_first
def sub(a,b):
    """
    1. Always subtract smaller number from a bigger number, so the result is +ve. 
    """
    # if a<b:
    #     a,b = b,a
    return a-b

@greater_first
def divide(a,b):
    """
    1. Always consider dividing bigger number by smaller number. So, a check is needed.
    """
    # if a < b:
    #     a,b = b,a
    return a//b

        
    
result1 = sub(0,9)
result2 = divide(33,11)
result3 = divide(11,22)
print(result1, result2, result3)

"""
Instead of using '@' we can also call the decorator like a function and pass arguments. 
But using @ is the modern way to inherit the decorator functionality.
"""
# subtract_answer = greater_first(sub)
# divide_answer = greater_first(divide)
# print(subtract_answer(11,22))
# print(divide_answer(0.5,66))

subtract_answer = greater_first(sub)(0.5,0.7)
divide_answer = greater_first(divide)(22,2321)
print(subtract_answer, divide_answer)