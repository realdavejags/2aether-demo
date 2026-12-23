from typing import Dict, Any, List
from collections import defaultdict


class FailureCorrelationAnalyzer:
    """
    Detects patterns and relationships between failures.

    Identifies clusters across:
    - components
    - tests
    """

    def analyze(self, failure_evidence: Dict[str, Any]) -> Dict[str, Any]:

        recent_failures = failure_evidence.get("recent_failures", [])

        correlations: List[Dict[str, Any]] = []

        if not recent_failures:
            return {"correlations": []}

        # -------------------------------------------
        # Group by component
        # -------------------------------------------
        component_map = defaultdict(list)

        for failure in recent_failures:
            component = failure.get("component", "unknown")
            test_name = failure.get("test_name", "unknown")

            component_map[component].append(test_name)

        # -------------------------------------------
        # Detect clusters
        # -------------------------------------------
        for component, tests in component_map.items():

            unique_tests = list(set(tests))

            if len(unique_tests) > 1:
                correlations.append({
                    "type": "component_cluster",
                    "component": component,
                    "affected_tests": unique_tests,
                    "failure_count": len(tests),
                    "pattern": "multiple tests failing in same component"
                })

        return {
            "correlations": correlations
        }