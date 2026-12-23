from collections import defaultdict


def detect_flaky_tests(events):
    """
    Detect tests that show flaky behavior based on
    pass/fail switching and inconsistent failure rates.
    """

    test_results = defaultdict(list)

    for event in events:

        test_name = getattr(event, "test_name", None)
        status = getattr(event, "status", None)

        if not test_name:
            continue

        test_results[test_name].append(status)

    flaky_tests = []

    for test_name, results in test_results.items():

        runs = len(results)

        if runs < 5:
            continue

        failures = results.count("failed")
        passes = results.count("passed")

        failure_rate = failures / runs

        switches = 0

        for i in range(1, len(results)):
            if results[i] != results[i - 1]:
                switches += 1

        switch_rate = switches / runs

        if 0.2 <= failure_rate <= 0.6 and switch_rate >= 0.3:

            flaky_tests.append({
                "test": test_name,
                "runs": runs,
                "failures": failures,
                "passes": passes,
                "failure_rate": round(failure_rate, 2),
                "switch_rate": round(switch_rate, 2),
                "classification": "likely_flaky"
            })

    return flaky_tests