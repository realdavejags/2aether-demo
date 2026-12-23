from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from data.database import engine, get_db, Base
from core.models import TestEvent, TestEventRequest

from core.intelligence.test_suite_health import TestSuiteHealthAnalyzer

from core.silent_whisper.pattern_detector import detect_repeated_failures
from core.silent_whisper.correlation_engine import detect_failure_correlations
from core.silent_whisper.root_cause_engine import infer_root_causes
from core.silent_whisper.risk_engine import calculate_system_risk
from core.silent_whisper.component_instability_engine import detect_component_instability
from core.silent_whisper.failure_frequency_engine import detect_failure_frequency
from core.silent_whisper.flaky_test_engine import detect_flaky_tests
from core.silent_whisper.evidence_scoring_engine import score_root_cause_evidence
from core.intelligence.build_stability import BuildStabilityAnalyzer




# -----------------------------------------------------
# Database Initialization
# -----------------------------------------------------

Base.metadata.create_all(bind=engine)

app = FastAPI(title="2Aether QA Intelligence Platform")


# -----------------------------------------------------
# Helper Functions
# -----------------------------------------------------

def fetch_events(db: Session = Depends(get_db)):
    return db.query(TestEvent).all()


# -----------------------------------------------------
# Root Endpoint
# -----------------------------------------------------

@app.get("/")
def root():
    return {"message": "2Aether QA Intelligence Platform API is running"}


# -----------------------------------------------------
# Event Ingestion
# -----------------------------------------------------

@app.post("/events/test-result")
def create_test_event(event: TestEventRequest, db: Session = Depends(get_db)):

    new_event = TestEvent(
        test_name=event.test_name,
        status=event.status,
        duration=event.duration,
        build_id=event.build_id
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return {
        "message": "Test event recorded",
        "event_id": new_event.id
    }


# -----------------------------------------------------
# Event Retrieval
# -----------------------------------------------------

@app.get("/events")
def get_events(db: Session = Depends(get_db)):

    events = fetch_events(db)

    return {
        "total_events": len(events),
        "events": events
    }


# -----------------------------------------------------
# Silent Whisper: Pattern Detection
# -----------------------------------------------------

@app.get("/whisper/patterns")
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

@app.get("/whisper/correlations")
def get_failure_correlations(db: Session = Depends(get_db)):

    events = fetch_events(db)

    correlations = detect_failure_correlations(events)

    return {
        "correlations_detected": correlations,
        "total_correlations": len(correlations)
    }


# -----------------------------------------------------
# Silent Whisper: Root Cause Hinting
# -----------------------------------------------------

@app.get("/whisper/root-causes")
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

@app.get("/whisper/system-risk")
def get_system_risk(db: Session = Depends(get_db)):

    events = fetch_events(db)

    correlations = detect_failure_correlations(events)
    root_causes = infer_root_causes(correlations)
    risk = calculate_system_risk(root_causes)

    return risk


# -----------------------------------------------------
# Silent Whisper: Component Instability Detection
# -----------------------------------------------------

@app.get("/whisper/component-instability")
def get_component_instability(db: Session = Depends(get_db)):

    events = fetch_events(db)

    unstable_components = detect_component_instability(events)

    return {
        "unstable_components": unstable_components,
        "total_unstable_components": len(unstable_components)
    }


# -----------------------------------------------------
# Silent Whisper: Failure Frequency Detection
# -----------------------------------------------------

@app.get("/whisper/failure-frequency")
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

@app.get("/whisper/flaky-tests")
def get_flaky_tests(db: Session = Depends(get_db)):

    events = fetch_events(db)

    flaky = detect_flaky_tests(events)

    return {
        "flaky_tests_detected": flaky,
        "total_flaky_tests": len(flaky)
    }

@app.get("/whisper/evidence-score")
def get_evidence_scoring(db: Session = Depends(get_db)):

    events = fetch_events(db)

    scores = score_root_cause_evidence(events)

    return {
        "evidence_scores": scores,
        "total_scored_root_causes": len(scores)
    }


# -----------------------------------------------------
# Intelligence API (Platform-Level Endpoints)
# -----------------------------------------------------

@app.get("/intelligence/system-risk")
def intelligence_system_risk(db: Session = Depends(get_db)):

    events = fetch_events(db)

    correlations = detect_failure_correlations(events)
    root_causes = infer_root_causes(correlations)
    risk = calculate_system_risk(root_causes)

    return {
        "intelligence_type": "system_risk",
        "data": risk
    }


@app.get("/intelligence/root-causes")
def intelligence_root_causes(db: Session = Depends(get_db)):

    events = fetch_events(db)

    correlations = detect_failure_correlations(events)
    root_causes = infer_root_causes(correlations)

    return {
        "intelligence_type": "root_causes",
        "total_root_causes": len(root_causes),
        "data": root_causes
    }


@app.get("/intelligence/patterns")
def intelligence_patterns(db: Session = Depends(get_db)):

    events = fetch_events(db)

    patterns = detect_repeated_failures(events)

    return {
        "intelligence_type": "patterns",
        "total_patterns": len(patterns),
        "data": patterns
    }


@app.get("/intelligence/correlations")
def intelligence_correlations(db: Session = Depends(get_db)):

    events = fetch_events(db)

    correlations = detect_failure_correlations(events)

    return {
        "intelligence_type": "correlations",
        "total_correlations": len(correlations),
        "data": correlations
    }


@app.get("/intelligence/instability")
def intelligence_component_instability(db: Session = Depends(get_db)):

    events = fetch_events(db)

    unstable_components = detect_component_instability(events)

    return {
        "intelligence_type": "component_instability",
        "total_unstable_components": len(unstable_components),
        "data": unstable_components
    }


@app.get("/intelligence/failure-frequency")
def intelligence_failure_frequency(db: Session = Depends(get_db)):

    events = fetch_events(db)

    trends = detect_failure_frequency(events)

    return {
        "intelligence_type": "failure_frequency",
        "total_tests_analyzed": len(trends),
        "data": trends
    }


@app.get("/intelligence/flaky-tests")
def intelligence_flaky_tests(db: Session = Depends(get_db)):

    events = fetch_events(db)

    flaky = detect_flaky_tests(events)

    return {
        "intelligence_type": "flaky_tests",
        "total_flaky_tests": len(flaky),
        "data": flaky
    }

@app.get("/intelligence/evidence-score")
def intelligence_evidence_score(db: Session = Depends(get_db)):

    events = fetch_events(db)

    scores = score_root_cause_evidence(events)

    return {
        "intelligence_type": "root_cause_evidence_scoring",
        "total_scored_root_causes": len(scores),
        "data": scores
    }

# -----------------------------------------------------
# Intelligence: Test Suite Health (Day 21)
# -----------------------------------------------------

@app.get("/intelligence/test-suite-health")
def intelligence_test_suite_health(db: Session = Depends(get_db)):

    events = fetch_events(db)

    analyzer = TestSuiteHealthAnalyzer()

    result = analyzer.analyze(events)

    return {
        "intelligence_type": "test_suite_health",
        "data": result
    }

@app.get("/intelligence/build-stability")
def intelligence_build_stability(db: Session = Depends(get_db)):

    events = fetch_events(db)

    analyzer = BuildStabilityAnalyzer()

    result = analyzer.analyze(events)

    return {
        "intelligence_type": "build_stability",
        "data": result
    }