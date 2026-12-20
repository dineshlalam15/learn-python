"""
A notification system where calleres depend on Notifier rather than concreted delivery channels. 
Notifier is an abstract class, attempting directly to instantiate Abstract Class will throw you a Type Error. 
"""

from abc import ABC, abstractmethod

class Notifier(ABC):
    
    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        "Deliver a message to a recipient."
        
class EmailNotifier(Notifier):
    def send(self, recipient: str, message: str) -> None:
        print(f"[EMAIL] to {recipient}: {message}")
    
class SMSNotifier(Notifier):
    def send(self, recipient: str, message: str) -> None:
        print(f"[SMS] to {recipient}: {message}")

def alert_user(notifier: Notifier, user: str, msg: str) -> None:
    notifier.send(user, msg)

alert_user(EmailNotifier(), "Priya", "ID Generated.")
alert_user(SMSNotifier(), "Rakesh", "CPU Threshold Limit Exceeded")