from collections import defaultdict

# Simple test → component mapping (knowledge base prototype)
TEST_COMPONENT_MAP = {
    "test_login": "authentication_service",
    "test_auth_token": "authentication_service",
    "test_session_refresh": "authentication_service",
    "test_db_connection": "database_service",
    "test_user_fetch": "database_service",
}


def infer_root_causes(correlations):
    """
    Infer possible root causes from correlated test failures.
    """

    root_cause_signals = []

    for correlation in correlations:

        component_counts = defaultdict(int)

        for test in correlation["tests"]:
            component = TEST_COMPONENT_MAP.get(test)

            if component:
                component_counts[component] += 1

        if not component_counts:
            continue

        likely_component = max(component_counts, key=component_counts.get)
        count = component_counts[likely_component]

        confidence = round(count / len(correlation["tests"]), 2)

        root_cause_signals.append({
            "build_id": correlation["build_id"],
            "likely_component": likely_component,
            "confidence": confidence,
            "tests": correlation["tests"]
        })

    return root_cause_signals