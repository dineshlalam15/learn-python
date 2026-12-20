from typing import Any
from abc import ABC, abstractmethod

class ETLPipeline(ABC):
    
    @property #as we are using this we can treat source_name method as an attribute now.
    @abstractmethod
    def source_name(self) -> str:
        """Human readable identifier for logs and metrics."""
        
    @abstractmethod
    def extract(self) -> list[dict[str, Any]]:
        """Pull raw records from the upstream source."""
        
    @abstractmethod
    def transform(self, raw_data: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Clean, filter, and normalize records."""
        
    @abstractmethod
    def load(self, clean_data: list[dict[str, Any]]) -> int:
        """Persist records and return count written."""
    
    def run(self) -> int: 
        """Concrete template method enforcing the pipelie lifecycle."""
        print(f"[{self.source_name}] Starting Pipeline...")
        raw = self.extract()
        if not raw: 
            print(f"[{self.source_name} Empty extract; short-circutuing]")
            return 0
        cleaned = self.transform(raw_data=raw)
        loaded_count = self.load(clean_data=cleaned)
        print(f"[{self.source_name}] Loaded {loaded_count} records")
        return loaded_count
    
class CSVUserPipeline(ETLPipeline):
    
    @property
    def source_name(self) -> str:
        return "users.csv"
    
    def extract(self) -> list[dict[str, Any]]:
        return [
            {
                "name": "alice", "active": "true"
            },
            {
                "name": "bob", "active": "false"
            }
        ]
    
    def transform(self, raw_data: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return [
            {"name": row["name"].strip().title()}
                for row in raw_data
                if row["active"] == "true"
            ]
        
    def load(self, clean_data: list[dict[str, Any]]) -> int:
        return len(clean_data)
    
CSVUserPipeline().run()