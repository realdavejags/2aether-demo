from collections import defaultdict


def detect_failure_correlations(events):
    """
    Detect groups of tests that fail together in the same build.
    """

    build_failures = defaultdict(list)

    for event in events:
        if event.status == "failed" and event.build_id:
            build_failures[event.build_id].append(event.test_name)

    correlations = []

    for build_id, tests in build_failures.items():

        unique_tests = list(set(tests))

        if len(unique_tests) >= 2:
            correlations.append({
                "pattern": "correlated_failures",
                "build_id": build_id,
                "tests": unique_tests,
                "risk_level": "high" if len(unique_tests) >= 3 else "medium"
            })

    return correlations