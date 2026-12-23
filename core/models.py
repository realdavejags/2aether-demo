from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from data.database import Base

from pydantic import BaseModel
from datetime import datetime
from dataclasses import dataclass
from typing import Optional, List


# -----------------------------------------------------
# Database Model (SQLAlchemy)
# -----------------------------------------------------

class TestEvent(Base):
    __tablename__ = "test_events"

    id = Column(Integer, primary_key=True, index=True)
    test_name = Column(String, index=True)
    status = Column(String, index=True)
    duration = Column(Float, nullable=True)
    build_id = Column(String, index=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())


# -----------------------------------------------------
# API Request Models (Pydantic)
# -----------------------------------------------------

class TestEventRequest(BaseModel):
    """
    Request schema for POST /events/test-result
    """

    test_name: str
    status: str
    duration: Optional[float] = None
    build_id: str


# -----------------------------------------------------
# Silent Whisper Internal Reasoning Models
# -----------------------------------------------------

@dataclass
class Issue:
    id: str
    summary: str
    category: str
    context: Optional[str]
    timestamp: datetime
    status: str


@dataclass
class Pattern:
    id: str
    issue_ids: List[str]
    pattern_type: str
    frequency: int
    last_seen: datetime


@dataclass
class RiskSignal:
    id: str
    source_id: str
    risk_level: str
    confidence: float
    reasoning: str


@dataclass
class EscalationEvent:
    id: str
    risk_signal_id: str
    escalation_level: str
    explanation: str
    timestamp: datetime
    acknowledged: bool = False