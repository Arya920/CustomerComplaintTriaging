from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ComplaintIngest(BaseModel):
    customer_name: str
    text: str

class ComplaintRecord(BaseModel):
    id: str
    customer_name: str
    text: str
    category: str
    priority: str
    sla_deadline: str
    status: str
    team_routed_to: str
    created_at: Optional[str] = None
