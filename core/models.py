from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime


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
    source_id: str  # Issue ID or Pattern ID
    risk_level: str  # low / medium / high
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