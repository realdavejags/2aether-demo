from typing import Dict, Any
from core.silent_whisper.reasoning_pipeline import run_reasoning_pipeline


class BuildStabilityAnalyzer:

    def analyze(self, events) -> Dict[str, Any]:

        reasoning_results = run_reasoning_pipeline(events)

        failure_frequency = reasoning_results.get("failure_frequency", [])
        repeated_failures = reasoning_results.get("patterns", [])
        correlations = reasoning_results.get("correlations", [])
        risk_data = reasoning_results.get("system_risk", {})

        risk_score = risk_data.get("risk_score", 0)

        stability_score = self._compute_stability_score(
            failure_frequency,
            repeated_failures,
            correlations,
            risk_score
        )

        return {
            "stability_score": stability_score,
            "status": self._classify(stability_score),
            "signals": {
                "failure_frequency": len(failure_frequency),
                "repeated_failures": len(repeated_failures),
                "correlations": len(correlations),
                "risk_score": risk_score
            }
        }

    def _compute_stability_score(
        self,
        failure_frequency,
        repeated_failures,
        correlations,
        risk_score
    ):

        score = 100

        score -= len(failure_frequency) * 5
        score -= len(repeated_failures) * 7
        score -= len(correlations) * 5
        score -= int(risk_score * 20)

        return max(0, score)

    def _classify(self, score):

        if score >= 90:
            return "stable"

        if score >= 70:
            return "minor_instability"

        if score >= 50:
            return "unstable"

        return "critical"