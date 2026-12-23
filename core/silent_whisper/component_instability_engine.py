from collections import defaultdict


def detect_component_instability(events):
    """
    Analyze failure events and determine which system components
    appear to be unstable.

    Args:
        events: list of event objects containing test results

    Returns:
        list of unstable component summaries
    """

    component_failures = defaultdict(int)
    component_tests = defaultdict(set)

    # Simple test-to-component mapping
    # This will later evolve into a service registry or metadata model
    test_component_map = {
        "test_login": "authentication_service",
        "test_auth_token": "authentication_service",
        "test_session_refresh": "authentication_service",
        "test_payment_process": "payment_service",
        "test_payment_refund": "payment_service",
        "test_search_query": "search_service",
        "test_search_filters": "search_service",
    }

    for event in events:

        # Only analyze failed tests
        if getattr(event, "status", None) != "failed":
            continue

        test_name = getattr(event, "test_name", None)

        component = test_component_map.get(test_name)

        if component is None:
            continue

        component_failures[component] += 1
        component_tests[component].add(test_name)

    unstable_components = []

    for component, failure_count in component_failures.items():

        tests_affected = len(component_tests[component])

        if tests_affected == 0:
            continue

        failure_rate = failure_count / tests_affected

        if failure_rate >= 0.75:
            risk_level = "high"
        elif failure_rate >= 0.4:
            risk_level = "medium"
        else:
            risk_level = "low"

        unstable_components.append(
            {
                "component": component,
                "failure_rate": round(failure_rate, 2),
                "tests_impacted": list(component_tests[component]),
                "risk_level": risk_level,
            }
        )

    return unstable_components