from core.silent_whisper.correlation_engine import detect_failure_correlations
from core.silent_whisper.root_cause_engine import infer_root_causes
from core.silent_whisper.component_instability_engine import detect_component_instability
from core.silent_whisper.failure_frequency_engine import detect_failure_frequency
from core.silent_whisper.flaky_test_engine import detect_flaky_tests


def score_root_cause_evidence(events):
    """
    Evaluate supporting signals for each inferred root cause
    and assign a confidence score.
    """

    correlations = detect_failure_correlations(events)
    root_causes = infer_root_causes(correlations)
    instability = detect_component_instability(events)
    frequency = detect_failure_frequency(events)
    flaky_tests = detect_flaky_tests(events)

    scored_results = []

    unstable_components = {c["component"] for c in instability}

    flaky_test_names = {t["test"] for t in flaky_tests}

    for cause in root_causes:

        component = cause.get("component", "unknown")

        evidence = []
        score = 0

        if correlations:
            evidence.append("failure_correlation")
            score += 0.3

        if component in unstable_components:
            evidence.append("component_instability")
            score += 0.3

        if frequency:
            evidence.append("failure_frequency")
            score += 0.2

        if flaky_test_names:
            evidence.append("flaky_tests_detected")
            score -= 0.2

        confidence = max(0, min(1, round(score, 2)))

        scored_results.append({
            "component": component,
            "confidence": confidence,
            "supporting_evidence": evidence
        })

    return scored_results