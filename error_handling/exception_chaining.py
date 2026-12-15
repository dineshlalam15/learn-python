"""
Explicit
Implicit
Suppressed

Under the hood, every exception object in Python has three attributes that control chaining:
__context__, __cause__, __supress_context__
"""


"""
Implicit Chaining: This exists primarily because unexpected bugs inside finally, except are not ignored due to the main exception.
"""

def load_user(data):
    try: 
        return data["user_id"]
    except KeyError as e: 
        log_msg = "Missing Key: " + e.missing_attr
        print(log_msg)
        
if __name__ == "__main__":
    data = {
        "username": "Dinesh",
        "age": 22
    }
    load_user(data)
    