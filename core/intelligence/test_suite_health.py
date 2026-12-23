"""
2Aether QA Intelligence Platform
Day 21 — Test Suite Health Intelligence

Evaluates the health of a test suite using signals
from the Silent Whisper reasoning pipeline.
"""

from typing import Dict, Any
from core.silent_whisper.reasoning_pipeline import run_reasoning_pipeline


class TestSuiteHealthAnalyzer:
    """
    Computes a health score for a test suite using Silent Whisper signals.
    """

    def analyze(self, events: list) -> Dict[str, Any]:
        """
        Run the Silent Whisper reasoning pipeline and compute test suite health.
        """

        # Run the reasoning pipeline
        reasoning_results = run_reasoning_pipeline(events)

        # Extract signals from pipeline output
        flaky_tests = reasoning_results.get("flaky_tests", [])
        repeated_failures = reasoning_results.get("patterns", [])
        unstable_components = reasoning_results.get("instability", [])
        risk_data = reasoning_results.get("system_risk", {})
        risk_score = risk_data.get("risk_score", 0)

        # Compute health score
        health_score = self._compute_health_score(
            flaky_tests,
            repeated_failures,
            unstable_components,
            risk_score
        )

        # Determine status
        status = self._classify_health(health_score)

        return {
            "health_score": health_score,
            "status": status,
            "signals": {
                "flaky_tests": len(flaky_tests),
                "repeated_failures": len(repeated_failures),
                "unstable_components": unstable_components,
                "risk_score": risk_score
            }
        }

    def _compute_health_score(
        self,
        flaky_tests,
        repeated_failures,
        unstable_components,
        risk_score
    ) -> int:
        """
        Calculate a health score for the test suite.
        """

        score = 100

        score -= len(flaky_tests) * 5
        score -= len(repeated_failures) * 7
        score -= len(unstable_components) * 10
        score -= int(risk_score * 20)

        return max(0, score)

    def _classify_health(self, score: int) -> str:
        """
        Convert score into a health classification.
        """

        if score >= 90:
            return "healthy"

        if score >= 70:
            return "minor_issues"

        if score >= 50:
            return "unstable"

        return "critical"