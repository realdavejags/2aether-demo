# core/silent_whisper/reasoning_pipeline.py

from core.silent_whisper.pattern_detector import detect_repeated_failures
from core.silent_whisper.correlation_engine import detect_failure_correlations
from core.silent_whisper.root_cause_engine import infer_root_causes
from core.silent_whisper.risk_engine import calculate_system_risk
from core.silent_whisper.component_instability_engine import detect_component_instability
from core.silent_whisper.failure_frequency_engine import detect_failure_frequency
from core.silent_whisper.flaky_test_engine import detect_flaky_tests
from core.silent_whisper.evidence_scoring_engine import score_root_cause_evidence


def run_reasoning_pipeline(events):
    """
    Central reasoning pipeline for Silent Whisper.
    Executes all reasoning engines and aggregates results.
    """

    patterns = detect_repeated_failures(events)

    correlations = detect_failure_correlations(events)

    root_causes = infer_root_causes(correlations)

    instability = detect_component_instability(events)

    frequency = detect_failure_frequency(events)

    flaky = detect_flaky_tests(events)

    evidence_scores = score_root_cause_evidence(events)

    risk = calculate_system_risk(root_causes)

    return {
        "patterns": patterns,
        "correlations": correlations,
        "root_causes": root_causes,
        "instability": instability,
        "failure_frequency": frequency,
        "flaky_tests": flaky,
        "evidence_scores": evidence_scores,
        "system_risk": risk
    }