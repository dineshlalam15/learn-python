"""
*args
In a function definition, *args collects any number of positional arguments into a tuple.
args is only a naming convention (*nums, *items work identically); the * operator is what packs the arguments.
If no extra positional arguments are passed, args is an empty tuple ().
"""

def add_all(*args):
    print(type(args), args)
    return sum(args)

# print(add_all())
# print(add_all(22,0.987,-55))
# print(add_all(1,2,3,4,5,6,6,7,88,9,9,9099,8))


"""
**kwargs collects any number of keyword arguments (key=value) into a dict (insertion-ordered).
kwargs ("keyword arguments") is also just a naming convention, the ** operator is what packs them.
If no extra keyword arguments are passed, kwargs is an empty dict {}.
"""

def build_user(**kwargs):
    print(type(kwargs), kwargs)
    print("Length of the input:",len(kwargs))

build_user()
build_user(user_id="u1",name="Vishal D", role="Sr Software Engineer") #Everything as a key-value pair. (3)


input_dict: dict = {"name":"Dinesh", "age": 24, "Company": "Accenture Solutions Pvt.Ltd"}
build_user(input_dict)