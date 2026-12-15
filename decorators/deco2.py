def custom_logger(func):
    # import pdb; pdb.set_trace()
    def wrap(ans: str | None):
        print("Start greet() function")
        func(ans)
        print("end greet() function")
        return
    return wrap

@custom_logger
def greet(a):
    print(a)
    
# message = custom_logger(greet)
# message("Hello, Everyone!")
    
greet("Hello, Everyone!")