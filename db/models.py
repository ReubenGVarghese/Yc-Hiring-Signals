from dataclasses import dataclass
from datetime import date

@dataclass
class JobSnapshot:
    company_id: int
    title: str
    location: str
    department: str
    snapshot_date: date
