from typing import Dict, Any, List


class RootCauseRankingAnalyzer:
    """
    Analyzes failure evidence and ranks likely root causes.

    This is the first reasoning module in Silent Whisper.
    """

    def analyze(self, failure_evidence: Dict[str, Any]) -> Dict[str, Any]:

        component_counts = failure_evidence.get("failure_counts_by_component", {})
        test_counts = failure_evidence.get("failure_counts_by_test", {})

        root_causes: List[Dict[str, Any]] = []

        total_failures = failure_evidence.get("total_failures", 0)

        if total_failures == 0:
            return {"root_causes": []}

        # -------------------------------------------
        # Component-based causes
        # -------------------------------------------
        for component, count in component_counts.items():
            confidence = round(count / total_failures, 2)

            root_causes.append({
                "type": "component",
                "name": component,
                "failure_count": count,
                "confidence": confidence,
                "reason": "High concentration of failures in this component"
            })

        # -------------------------------------------
        # Test-based causes
        # -------------------------------------------
        for test, count in test_counts.items():
            confidence = round(count / total_failures, 2)

            root_causes.append({
                "type": "test",
                "name": test,
                "failure_count": count,
                "confidence": confidence,
                "reason": "Repeated failures in this test"
            })

        # -------------------------------------------
        # Sort by confidence
        # -------------------------------------------
        root_causes = sorted(
            root_causes,
            key=lambda x: x["confidence"],
            reverse=True
        )

        return {
            "root_causes": root_causes[:5]  # top 5
        }