from pydantic import BaseModel, Field
from typing import Dict, List, Optional, Any
from datetime import datetime

class CreditState(BaseModel):
    trace_id: str
    user_id: str
    consent_status: str = "unknown"
    inputs: Dict[str, Any] = {}
    features: Dict[str, float] = {}
    risk_scores: Dict[str, float] = {}
    policy_citations: List[str] = []
    decision: Optional[str] = None
    offer: Optional[Dict[str, Any]] = None
    rationale: str = ""
    audit_log: List[Dict[str, Any]] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)
