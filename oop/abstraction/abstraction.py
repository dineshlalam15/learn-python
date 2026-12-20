"""
Abstraction hides complex internal implementation details and exposes 
only the necessary, high-level features of an object. 
- abc (Abstract Base Classes) module. 
- abstract class cannot be instantiated directly.
"""

from abc import ABC, abstractmethod

class PaymentGateway(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass
    
class StripeGateway(PaymentGateway):
    def process_payment(self, amount):
        return f"Processed ${amount} via Stripe."
    
class PayPalGateway(PaymentGateway):
    def process_payment(self, amount):
        return f"Processed ${amount} via PayPal."

# gateway = PaymentGateway() #Raises error. can't instantiate ABC class. 
gateway = StripeGateway()
print(gateway.process_payment(100))