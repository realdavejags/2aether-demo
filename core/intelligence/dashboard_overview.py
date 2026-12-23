from typing import Dict, Any


class DashboardOverviewAnalyzer:
    """
    Aggregates all intelligence signals into a unified structure.

    RULES:
    - No API formatting
    - No "dashboard" wrapper
    - Just return clean combined data
    """

    def analyze(
        self,
        system_health: Dict[str, Any],
        test_suite_health: Dict[str, Any],
        build_stability: Dict[str, Any],
        component_health: Dict[str, Any],
        failure_trends: Dict[str, Any],
    ) -> Dict[str, Any]:

        return {
            "system_health": system_health,
            "test_suite_health": test_suite_health,
            "build_stability": build_stability,
            "component_health": component_health,
            "failure_trends": failure_trends,
            "summary": {
                "overall_status": system_health.get("status", "unknown"),
                "risk_level": system_health.get("risk_level", "unknown"),
            }
        }