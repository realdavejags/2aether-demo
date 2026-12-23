from core.models import Issue, Pattern, RiskSignal
from typing import List
import uuid


class SilentWhisperEngine:
    """
    Silent Whisper reasoning engine.

    This engine interprets Issues in the context of known Patterns
    and produces RiskSignals with explanations.
    """

    def assess_risk(
        self,
        issue: Issue,
        patterns: List[Pattern]
    ) -> RiskSignal:
        related_patterns = [
            p for p in patterns
            if issue.id in p.issue_ids
        ]

        if related_patterns:
            risk_level = "medium"
            confidence = 0.6
            explanation = (
                "This issue resembles previous occurrences that formed a known pattern. "
                "While impact is not yet confirmed, similar issues have appeared before."
            )
        else:
            risk_level = "low"
            confidence = 0.3
            explanation = (
                "This issue does not currently match any known patterns. "
                "Risk is considered low based on available history."
            )

        return RiskSignal(
            id=str(uuid.uuid4()),
            source_id=issue.id,
            risk_level=risk_level,
            confidence=confidence,
            reasoning=explanation
        )