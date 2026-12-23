from typing import List, Dict, Any
from collections import Counter


class RecentFailuresAnalyzer:
    """
    Extracts structured failure evidence from QA events.

    This module feeds downstream reasoning systems such as:
    - root cause ranking
    - correlation analysis
    - instability detection
    """

    def analyze(self, events: List[Dict[str, Any]]) -> Dict[str, Any]:

        # -------------------------------------------
        # Filter failure events
        # -------------------------------------------
        failures = [
            e for e in events if e.get("status") == "failed"
        ]

        # -------------------------------------------
        # Sort by most recent (if timestamp exists)
        # -------------------------------------------
        failures = sorted(
            failures,
            key=lambda x: x.get("timestamp", ""),
            reverse=True
        )

        # -------------------------------------------
        # Extract fields
        # -------------------------------------------
        test_names = [
            f.get("test_name", "unknown") for f in failures
        ]

        components = [
            f.get("component", "unknown") for f in failures
        ]

        # -------------------------------------------
        # Count occurrences
        # -------------------------------------------
        test_counts = Counter(test_names)
        component_counts = Counter(components)

        # -------------------------------------------
        # Build structured evidence
        # -------------------------------------------
        failure_evidence = {
            "recent_failures": failures[:10],  # latest 10
            "failure_counts_by_test": dict(test_counts),
            "failure_counts_by_component": dict(component_counts),
            "unique_tests_affected": len(test_counts),
            "unique_components_affected": len(component_counts),
            "total_failures": len(failures),
        }

        return {
            "failure_evidence": failure_evidence
        }