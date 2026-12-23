from collections import defaultdict

def detect_repeated_failures(events, threshold=3):
    """
    Detect tests that have failed repeatedly.
    """

    failure_counts = defaultdict(int)

    for event in events:
        if event.status == "failed":
            failure_counts[event.test_name] += 1

    patterns = []

    for test_name, count in failure_counts.items():
        if count >= threshold:
            patterns.append({
                "pattern": "repeated_failure",
                "test_name": test_name,
                "failures": count,
                "risk_level": "high" if count >= 5 else "medium"
            })

    return patterns