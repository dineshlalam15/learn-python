from datetime import datetime
from typing import Any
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