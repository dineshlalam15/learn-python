"""
OOP is used to build modular and reusable code. 

Encapsulation: 
- It is useful to restrict direct access to some of the components, hiding details & preventing accidental data modification. 
- private(__), protected(_): Both are used to achieve encapsulation only. 
- protected(_): this conveys that an attribute or method is for internal use only within classes & subclasses. 
                the attribute can be still read & modified directly from outside the class. 
- private(__): this restricts direct access from outside the class to hide modification and hide internal implementation details.

 
"""


from decimal import Decimal
from typing import Optional, List
import threading


class BankAccount:
    def __init__(self, owner, age: Optional[int], balance=0):
        self.owner = owner
        self.__balance = balance
        self._age = age
    
    def set_age(self, age):
        if age < 18 and age > 100:
            raise ValueError("Invalid age to open a bank account")
        self._age = age
        
    def get_age(self):
        return self._age
    
    def deposit(self, amount):
        if amount < 0:
            return ValueError("amount can't be <0")
        self.__balance += amount
        
    def get_balance(self):
        return self.__balance

class InsufficientFundsError(Exception):
    pass

class SecureWallet:
    def __init__(
        self, 
        owner_id: str, 
        initial_balance: Decimal = Decimal(0.0)
    ):
        self._owner_id = owner_id
        self.__balance = initial_balance
        self.__transactions: List[Decimal] = []
        self._lock = threading.Lock()
        
        """
        threading.Lock() is a synchronization tool used to prevent multiple threads 
        from simultaneously accessing and modifying shared data.
        When a thread (a sequence of programmed instructions) wants to run a 
        specific piece of code, it must acquire the lock first. 
        If another thread already holds the lock, any other thread must wait in line until the lock is released.

        If two threads try to withdraw money from the same account at the exact same millisecond without a lock, 
        they might both read the same initial balance, subtract the withdrawal amount, and write back the new balance independently. 
        This is called a "race condition" and results in incorrect final balances. 
        A lock guarantees concurrency safety by forcing threads to execute the sensitive code one at a time.
        """
    
    """
    @property is a decorator. This tranforms that particular method into a "getter", 
    allowing the method to be accessed just like a regular attribute.
    By defining @property, it becomes just read only to the outside world. 
    """
    @property
    def balance(self) -> Decimal:
        """Read only access to balance state"""
        with self._lock:
            return self.__balance
    
    def deposit(self, amount: Decimal) -> None:
        if amount <= Decimal("0.00"):
            raise ValueError("Amount can't be negative.")
        with self._lock:
            self.__balance += amount
            self.__transactions.append(amount)
    
    def withdraw(self, amount: Decimal) -> None:
        if amount <= Decimal("0.00"):
            raise ValueError("Amount can't be negative.")
        with self._lock:
            if self.__balance < amount:
                raise InsufficientFundsError("Transaction Declined. Insufficient Funds")
            self.__balance -= amount
            self.__transactions.append(-amount)
    
    @property
    def transaction_history(self) -> List[Decimal]:
        """Returns a shallow copy of transaction history"""
        with self._lock:
            """
            when with self._lock is there, it acquires the lock at the beginning of the code. 
            Automatically releases once job is done. 
            Most importantly, it guarantess when an error or exception is triggered, it releases the lock. 
            """
            return list(self.__transactions)
            
        
"""
In enterprise level, encapsulation is not just about prefixing variables. 
Encapsulation means building systems where the messy, sensitive data is locked inside, 
and the outside world is only given safe, simple buttons to interact with it.
"""

if __name__ == "__main__":
    account = BankAccount("Dinesh",50)
    account.set_age(24)
    print(account.get_age())
    account.deposit(500)
    print(account._age) #This will give you age because (protected _) variable.
    """
    Though age is protected you can still able to access here, because protected serves as an universal warning label 
    for developers rather than a strict mechanism. 
    """ 
    print(account.get_balance())
    # print(account.__balance) #Gives AttributeError as __balance can't be accessed outside the class. 
    
    wallet = SecureWallet("user-01", Decimal("910.00"))
    print(wallet.balance)
    # print(wallet.__balance) # Raises AttributeError: __balance is private and name-mangled.

