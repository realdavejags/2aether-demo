"""
2Aether Intelligence Module

System Health Summary

This module aggregates multiple intelligence signals into a single
platform-wide health score.

Signals used:

- Test Suite Health
- Build Stability
- Component Health
- Failure Trends

This score will power the primary health indicator on the
2Aether dashboard.
"""

from typing import Dict, Any


class SystemHealthSummaryAnalyzer:

    def analyze(
        self,
        test_suite_health: Dict[str, Any],
        build_stability: Dict[str, Any],
        component_health: Dict[str, Any],
        failure_trends: Dict[str, Any],
    ) -> Dict[str, Any]:

        score = 100

        # -------------------------------------------
        # Test Suite Health
        # -------------------------------------------

        test_score = test_suite_health.get("health_score", 100)
        score -= (100 - test_score) * 0.3

        # -------------------------------------------
        # Build Stability
        # -------------------------------------------

        stability_score = build_stability.get("stability_score", 100)
        score -= (100 - stability_score) * 0.3

        # -------------------------------------------
        # Component Health
        # -------------------------------------------

        components = component_health.get("components", [])

        avg_component_score = 100

        if components:

            component_scores = [
                c.get("health_score", 100) for c in components
            ]

            avg_component_score = sum(component_scores) / len(component_scores)

            score -= (100 - avg_component_score) * 0.25

        # -------------------------------------------
        # Failure Trends
        # -------------------------------------------

        trend_direction = failure_trends.get("trend_direction")

        if trend_direction == "increasing_failures":
            score -= 10

        elif trend_direction == "decreasing_failures":
            score += 5

        # -------------------------------------------
        # Normalize Score
        # -------------------------------------------

        score = int(max(0, min(100, score)))

        status = self._classify(score)

        return {
            "system_health_score": score,
            "status": status,
            "signals": {
                "test_suite_health": test_score,
                "build_stability": stability_score,
                "component_health_avg": round(avg_component_score, 2),
                "failure_trend": trend_direction,
            },
        }

    def _classify(self, score):

        if score >= 85:
            return "healthy"

        if score >= 70:
            return "minor_issues"

        if score >= 50:
            return "unstable"

        return "critical"