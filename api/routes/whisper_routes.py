from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from data.database import get_db
from core.models import TestEvent

from core.silent_whisper.pattern_detector import detect_repeated_failures
from core.silent_whisper.correlation_engine import detect_failure_correlations
from core.silent_whisper.root_cause_engine import infer_root_causes
from core.silent_whisper.risk_engine import calculate_system_risk
from core.silent_whisper.component_instability_engine import detect_component_instability
from core.silent_whisper.failure_frequency_engine import detect_failure_frequency
from core.silent_whisper.flaky_test_engine import detect_flaky_tests
from core.silent_whisper.evidence_scoring_engine import score_root_cause_evidence


router = APIRouter()


# -----------------------------------------------------
# Helper Function
# -----------------------------------------------------

def fetch_events(db: Session):
    return db.query(TestEvent).all()


# -----------------------------------------------------
# Silent Whisper: Pattern Detection
# -----------------------------------------------------

@router.get("/whisper/patterns")
def get_failure_patterns(db: Session = Depends(get_db)):

    events = fetch_events(db)

    patterns = detect_repeated_failures(events)

    return {
        "patterns_detected": patterns,
        "total_patterns": len(patterns)
    }


# -----------------------------------------------------
# Silent Whisper: Failure Correlation
# -----------------------------------------------------

@router.get("/whisper/correlations")
def get_failure_correlations(db: Session = Depends(get_db)):

    events = fetch_events(db)

    correlations = detect_failure_correlations(events)

    return {
        "correlations_detected": correlations,
        "total_correlations": len(correlations)
    }


# -----------------------------------------------------
# Silent Whisper: Root Cause Inference
# -----------------------------------------------------

@router.get("/whisper/root-causes")
def get_root_causes(db: Session = Depends(get_db)):

    events = fetch_events(db)

    correlations = detect_failure_correlations(events)

    root_causes = infer_root_causes(correlations)

    return {
        "root_causes_detected": root_causes,
        "total_root_causes": len(root_causes)
    }


# -----------------------------------------------------
# Silent Whisper: System Risk Scoring
# -----------------------------------------------------

@router.get("/whisper/system-risk")
def get_system_risk(db: Session = Depends(get_db)):

    events = fetch_events(db)

    correlations = detect_failure_correlations(events)

    root_causes = infer_root_causes(correlations)

    risk = calculate_system_risk(root_causes)

    return risk


# -----------------------------------------------------
# Silent Whisper: Component Instability Detection
# -----------------------------------------------------

@router.get("/whisper/component-instability")
def get_component_instability(db: Session = Depends(get_db)):

    events = fetch_events(db)

    unstable_components = detect_component_instability(events)

    return {
        "unstable_components": unstable_components,
        "total_unstable_components": len(unstable_components)
    }


# -----------------------------------------------------
# Silent Whisper: Failure Frequency Analysis
# -----------------------------------------------------

@router.get("/whisper/failure-frequency")
def get_failure_frequency(db: Session = Depends(get_db)):

    events = fetch_events(db)

    trends = detect_failure_frequency(events)

    return {
        "failure_trends": trends,
        "total_tests_analyzed": len(trends)
    }


# -----------------------------------------------------
# Silent Whisper: Flaky Test Detection
# -----------------------------------------------------

@router.get("/whisper/flaky-tests")
def get_flaky_tests(db: Session = Depends(get_db)):

    events = fetch_events(db)

    flaky = detect_flaky_tests(events)

    return {
        "flaky_tests_detected": flaky,
        "total_flaky_tests": len(flaky)
    }


# -----------------------------------------------------
# Silent Whisper: Root Cause Evidence Scoring
# -----------------------------------------------------

@router.get("/whisper/evidence-score")
def get_evidence_scoring(db: Session = Depends(get_db)):

    events = fetch_events(db)

    scores = score_root_cause_evidence(events)

    return {
        "evidence_scores": scores,
        "total_scored_root_causes": len(scores)
    }