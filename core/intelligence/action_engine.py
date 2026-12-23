from typing import Dict, Any, List


class ActionEngine:
    """
    Generates recommended actions based on system intelligence.
    """

    def analyze(
        self,
        root_causes: List[Dict[str, Any]],
        instability: List[Dict[str, Any]],
        fusion: Dict[str, Any],
    ) -> Dict[str, Any]:

        actions = []

        # -------------------------------------------
        # High priority: instability
        # -------------------------------------------
        for item in instability:
            if item["risk_level"] == "high":
                actions.append({
                    "action": "investigate_component",
                    "target": item["component"],
                    "priority": "high",
                    "reason": "High instability detected"
                })

        # -------------------------------------------
        # Medium priority: root causes
        # -------------------------------------------
        for cause in root_causes:
            actions.append({
                "action": "investigate_root_cause",
                "target": cause["name"],
                "priority": "medium",
                "reason": cause["reason"]
            })

        # -------------------------------------------
        # Fusion-based escalation
        # -------------------------------------------
        if fusion.get("priority") == "high":
            actions.append({
                "action": "escalate_issue",
                "target": "system",
                "priority": "high",
                "reason": "Overall system risk is high"
            })

        return {
            "actions": actions
        }