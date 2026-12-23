from typing import Dict, Any
from collections import defaultdict

class FailureTrendsAnalyzer:

    def analyze(self, events) -> Dict[str, Any]:

        build_failures = defaultdict(int)
        build_totals = defaultdict(int)

        for event in events:

            build_id = getattr(event, "build_id", None)
            status = getattr(event, "status", None)

            if build_id is None:
                continue

            build_totals[build_id] += 1

            if status == "failed":
                build_failures[build_id] += 1

        trend_data = []

        for build_id in build_totals:

            total = build_totals[build_id]
            failures = build_failures.get(build_id, 0)

            failure_rate = (failures / total) * 100 if total > 0 else 0

            trend_data.append({
                "build_id": build_id,
                "failure_rate": round(failure_rate, 2),
                "failed_tests": failures,
                "total_tests": total
            })

        trend_data.sort(key=lambda x: x["build_id"])

        trend_direction = self._detect_trend(trend_data)

        return {
            "trend_direction": trend_direction,
            "build_trends": trend_data
        }

    def _detect_trend(self, trend_data):

        if len(trend_data) < 2:
            return "insufficient_data"

        first = trend_data[0]["failure_rate"]
        last = trend_data[-1]["failure_rate"]

        if last > first:
            return "increasing_failures"

        if last < first:
            return "decreasing_failures"

        return "stable"