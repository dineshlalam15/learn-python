"""
3 types of methods: 
1. Class Method 
2. Static Method
3. Instance Method

In variables, class variables and static variables are same, here the story is different. 
"""

from typing import Any
from datetime import datetime, timezone
import math

class Student: 
    
    school = "Etasi Timpany"
    
    def __init__(self, sub1, sub2, sub3):
        self.sub1 = sub1
        self.sub2 = sub2
        self.sub3 = sub3
    
    def average(self): 
        return (self.sub1 + self.sub2 + self.sub3)/3
    
    def roundoff_average(self):
        avg = (self.sub1 + self.sub2 + self.sub3) / 3
        decimal_part = avg - int(avg)
        if decimal_part > 0.5:
            return math.ceil(avg)   
        else:
            return math.floor(avg)
    
    def info(cls):
        return cls.school
    
# rahul = Student(92,95,99)
# krithika = Student(99,70,94)
# print("Average of Rahul:",rahul.average())
# print("Average of krithika:", krithika.average())

# print(f"Round off averages - Rahul: {rahul.roundoff_average()}, Krithika: {krithika.roundoff_average()}")

# print(rahul.info())


"""
@classmethod - polymorphic behaviour 
@staticmethod 
"""

class WebhookEvent:
    def __init__(self, event_id: str | None, created_at: datetime | None, payload: dict[str, Any] | None):
        self.event_id = event_id
        self.created_at = created_at
        self.payload = payload
    
    @classmethod 
    def from_raw_json(cls, data: dict[str, Any]) -> "WebhookEvent": 
        if not cls.validate_signature_format(data.get("signature", "")):
            raise ValueError("Malformed webhook signature")
        return cls(
            event_id=str(data["id"]),
            created_at=data.get("timestamp"),
            payload=data
        )
            
    @staticmethod
    def validate_signature_format(sig: str) -> bool:
        return sig.startswith("whsec_") and len(sig) >= 16
    
    def todict(self):
        print(f"data: {self.event_id}, created_at: {self.created_at}, payload: {self.payload}")
    
class StripeWebhookEvent(WebhookEvent):
    data={
        "id": "evt_001",
        "timestamp": datetime.now().timestamp(),
        "name": "Priya Ravella",
        "age": 28,
        "sex": "female",
        "status": "married",
        "signature": "whsec_PriyaRavella123"
    }
    webhook = WebhookEvent(data.get("id"),data.get("timestamp"), data)
    webhook.from_raw_json(data).todict()