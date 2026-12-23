from typing import Dict, Any, List


class InstabilityDetectionAnalyzer:
    """
    Detects unstable components based on failure patterns.

    This is the first predictive intelligence layer.
    """

    def analyze(
        self,
        failure_evidence: Dict[str, Any],
        correlations: List[Dict[str, Any]]
    ) -> Dict[str, Any]:

        instability_results = []

        failure_counts = failure_evidence.get("failure_counts_by_component", {})
        total_failures = failure_evidence.get("total_failures", 0)

        if total_failures == 0:
            return {"instability": []}

        for component, count in failure_counts.items():

            instability_score = int((count / total_failures) * 100)

            risk_level = self._classify(instability_score)

            reason = "Failure concentration detected"

            # Boost risk if part of correlation cluster
            for corr in correlations:
                if corr.get("component") == component:
                    instability_score += 10
                    reason = "Failure clusters detected (correlated failures)"

            instability_score = min(instability_score, 100)

            instability_results.append({
                "component": component,
                "instability_score": instability_score,
                "risk_level": risk_level,
                "reason": reason
            })

        return {
            "instability": instability_results
        }

    def _classify(self, score: int) -> str:

        if score >= 70:
            return "high"

        if score >= 40:
            return "medium"

        return "low"