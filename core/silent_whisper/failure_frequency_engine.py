from collections import defaultdict


def detect_failure_frequency(events):
    """
    Analyze test events and detect tests with high failure frequency.
    """

    failure_counts = defaultdict(int)
    total_counts = defaultdict(int)

    for event in events:

        test_name = getattr(event, "test_name", None)
        status = getattr(event, "status", None)

        if not test_name:
            continue

        total_counts[test_name] += 1

        if status == "failed":
            failure_counts[test_name] += 1

    failure_trends = []

    for test_name in total_counts:

        total_runs = total_counts[test_name]
        failures = failure_counts[test_name]

        failure_rate = failures / total_runs

        if failure_rate >= 0.75:
            trend = "critical"
        elif failure_rate >= 0.40:
            trend = "increasing"
        elif failure_rate >= 0.20:
            trend = "warning"
        else:
            trend = "stable"

        failure_trends.append(
            {
                "test": test_name,
                "total_runs": total_runs,
                "failures": failures,
                "failure_rate": round(failure_rate, 2),
                "trend": trend,
            }
        )

    return failure_trends