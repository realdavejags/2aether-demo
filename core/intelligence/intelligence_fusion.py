from typing import Dict, Any, List


class IntelligenceFusionAnalyzer:
    """
    Combines all intelligence layers into a single unified decision.
    """

    def analyze(
        self,
        system_health: Dict[str, Any],
        root_causes: List[Dict[str, Any]],
        correlations: List[Dict[str, Any]],
        instability: List[Dict[str, Any]],
    ) -> Dict[str, Any]:

        # -------------------------------------------
        # Base risk from system health
        # -------------------------------------------
        risk_score = 100 - system_health.get("system_health_score", 100)

        # -------------------------------------------
        # Boost risk from instability
        # -------------------------------------------
        for item in instability:
            if item["risk_level"] == "high":
                risk_score += 20

        # -------------------------------------------
        # Boost risk from correlations
        # -------------------------------------------
        if correlations:
            risk_score += 10

        # -------------------------------------------
        # Clamp
        # -------------------------------------------
        risk_score = max(0, min(100, risk_score))

        # -------------------------------------------
        # Determine status
        # -------------------------------------------
        if risk_score >= 70:
            status = "critical"
            priority = "high"
        elif risk_score >= 40:
            status = "unstable"
            priority = "medium"
        else:
            status = "stable"
            priority = "low"

        # -------------------------------------------
        # Key Insight
        # -------------------------------------------
        insight = "System operating normally"

        if instability:
            top = instability[0]
            insight = f"{top['component']} showing instability"

        elif root_causes:
            top = root_causes[0]
            insight = f"{top['name']} likely root cause"

        return {
            "fusion": {
                "overall_risk_score": risk_score,
                "system_status": status,
                "priority": priority,
                "key_insight": insight,
            }
        }