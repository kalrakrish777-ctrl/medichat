from pydantic import BaseModel, Field
from typing import Optional, Literal, List
from datetime import datetime


class SymptomInput(BaseModel):
    session_id: Optional[str] = None
    message: str = Field(..., min_length=1, max_length=2000)


class TriageResult(BaseModel):
    triage_level: Literal["emergency", "urgent", "non_urgent", "self_care"]
    summary: str
    possible_conditions: List[str] = Field(..., max_length=5)
    recommendations: List[str]
    red_flags: List[str]
    disclaimer: str


class ChatResponse(BaseModel):
    session_id: str
    reply: str
    triage: Optional[TriageResult] = None
    is_emergency: bool = False


class MessageResponse(BaseModel):
    id: int
    role: str
    content: str
    triage_data: Optional[dict] = None
    created_at: datetime


class SessionResponse(BaseModel):
    id: str
    created_at: datetime
    updated_at: datetime
    message_count: int
