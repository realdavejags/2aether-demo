from core.models import RiskSignal, EscalationEvent
from datetime import datetime
import uuid


class EscalationAdvisor:
    """
    Advisory escalation logic.

    This component:
    - Does NOT trigger actions
    - Does NOT notify users
    - Does NOT override humans
    - Only creates EscalationEvent records
    """

    def should_escalate(self, risk_signal: RiskSignal) -> bool:
        return (
            risk_signal.risk_level in ["medium", "high"]
            and risk_signal.confidence >= 0.5
        )

    def create_escalation(
        self,
        risk_signal: RiskSignal
    ) -> EscalationEvent:
        return EscalationEvent(
            id=str(uuid.uuid4()),
            risk_signal_id=risk_signal.id,
            escalation_level=risk_signal.risk_level,
            explanation=(
                "This risk meets advisory escalation criteria based on "
                "its assessed level and confidence. No action is required "
                "without human review."
            ),
            timestamp=datetime.utcnow(),
            acknowledged=False
        )