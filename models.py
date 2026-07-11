from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Candidate:
    name: str
    party: str
    number: int 

@dataclass
class Vote:
    numberCandidate: int
    id: int
    timestamp: datetime = field(default_factory=datetime.now)