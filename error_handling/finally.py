"""
⭐️ return in a "finally" block will silence the unhadled exceptions.
⭐️ finally always executes, even if try or except executes a return or raises an unhandled exception.
⭐️ The Trap: A return inside finally silently overrides any previous return AND silently suppresses any unhandled exception! 
    Never put return, break, or continue inside a finally block (linters like ruff flag this as B012).
"""


def tricky_return() -> str:
    try:
        print("1. In try")
        raise ValueError("Something broke") #If this is not there, else block get's executed as there is no error raised in try block. 
    except ValueError as e:
        print(f"2. In except: {e}")
        return "from_except"
    else:
        print("In else (skipped)")
    finally:
        print("3. In finally")
        # pyrefly: ignore[invalid-syntax]
        return "from_finally" #This will override the return in ValueError.

result = tricky_return()
print("Returned:", result)