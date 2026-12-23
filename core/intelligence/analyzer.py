from core.memory.memory_manager import MemoryManager
from datetime import datetime, UTC
from core.pattern_engine.detector import detect_auth_spike
from core.learning_engine.learner import LearningEngine

# Decision Engine
from core.decision_engine.decision_engine import DecisionEngine
from core.decision_engine.scoring_model import ScoringModel
from core.decision_engine.policy_rules import PolicyRules

# Action Engine
from core.action_engine.action_executor import ActionExecutor

# Feedback System
from core.feedback.feedback_collector import FeedbackCollector
from core.feedback.outcome_evaluator import OutcomeEvaluator
from core.feedback.feedback_store import FeedbackStore
from core.feedback.feedback_score import FeedbackScore

# Learning
from core.learning_engine.policy_updater import PolicyUpdater


memory = MemoryManager()
learner = LearningEngine()

decision_engine = DecisionEngine(
    policy=PolicyRules(),
    scorer=ScoringModel()
)

action_executor = ActionExecutor()
feedback_store = FeedbackStore()
policy_updater = PolicyUpdater()


def analyze(system_state, previous_analysis, event=None):

    # -----------------------
    # STORE EVENT
    # -----------------------
    if event is None:
        event = {
            "category": "auth",
            "service": "auth-service",
            "endpoint": "/login",
            "error_code": "401",
            "timestamp": datetime.now(UTC).isoformat()
        }

    memory.store_failure(event)

    # -----------------------
    # MEMORY
    # -----------------------
    recent_failures = memory.get_recent_failures(seconds=300)
    failure_count = len(recent_failures)

    # -----------------------
    # PATTERN DETECTION
    # -----------------------
    spike_detected = detect_auth_spike(recent_failures)

    if spike_detected:
        pattern = "auth_failure_spike"
        severity = "high"

    elif failure_count >= 10:
        pattern = "persistent_failures"
        severity = "medium"

    elif failure_count >= 2:
        pattern = "increasing_failures"
        severity = "medium"

    else:
        pattern = "isolated_issue"
        severity = "low"

    # -----------------------
    # SYSTEM OVERRIDE
    # -----------------------
    if system_state.get("severity") == "high":
        severity = "high"

    if pattern == "auth_failure_spike":
        severity = "high"

    # -----------------------
    # LEARNING (Pattern)
    # -----------------------
    learner.record_pattern(pattern, severity)

    pattern_count = learner.get_pattern_count(pattern)
    print("Pattern:", pattern, "| Count:", pattern_count)

    # -----------------------
    # TREND
    # -----------------------
    trend_change = "stable"

    if previous_analysis:
        prev_failures = previous_analysis.get("patterns", {}).get("failure_count", 0)

        if failure_count > prev_failures:
            trend_change = "worsening"
        elif failure_count < prev_failures:
            trend_change = "improving"

    if system_state.get("retry_count", 0) > 0:
        trend_change = "worsening"

    # -----------------------
    # PREDICTION
    # -----------------------
    if pattern == "auth_failure_spike":
        prediction = "critical_failure_likely"
        confidence_level = "high"

    elif pattern == "persistent_failures":
        prediction = "failure_risk_increasing"
        confidence_level = "medium"

    elif trend_change == "worsening":
        prediction = "failure_risk_increasing"
        confidence_level = "medium"

    elif trend_change == "improving":
        prediction = "system_recovering"
        confidence_level = "medium"

    else:
        prediction = "stable_behavior"
        confidence_level = "low"

    # -----------------------
    # CONTEXT
    # -----------------------
    context = {
        "severity": severity,
        "failure_count": failure_count,
        "trend": trend_change,
        "pattern": pattern,
        "system_state": system_state
    }

    # -----------------------
    # DECISION
    # -----------------------
    auto_action = decision_engine.decide(context)
    print("Chosen Action:", auto_action)

    # -----------------------
    # EXECUTION
    # -----------------------
    auto_executed, system_state = action_executor.execute(auto_action, context)

    # -----------------------
    # FEEDBACK
    # -----------------------
    outcome = OutcomeEvaluator.evaluate(system_state)

    feedback = FeedbackCollector.collect(
        action=auto_action,
        context=context,
        result=outcome
    )

    score = FeedbackScore.score(feedback)
    feedback["score"] = score

    print("Feedback Score:", score)

    feedback_store.save(feedback)

    # -----------------------
    # 🧠 ADAPTIVE LEARNING
    # -----------------------
    new_feedback = feedback_store.get_new()
    policy_updater.update(new_feedback, decision_engine.scorer)

    print("Updated Weights:", decision_engine.scorer.weights)

    # -----------------------
    # SNAPSHOT
    # -----------------------
    updated_previous_analysis = {
        "patterns": {
            "failure_count": failure_count
        }
    }

    recommendation = auto_action if auto_action else "monitor"

    # -----------------------
    # RETURN
    # -----------------------
    result = {
        "summary": {
            "title": "Auth failures detected",
            "severity": severity,
            "recommended_action": recommendation
        },
        "insights": {
            "root_cause": "Authentication service instability",
            "impact": "Login failures affecting users",
            "confidence": 0.92,
            "pattern": pattern,
            "risk": severity
        },
        "patterns": {
            "failure_count": failure_count,
            "trend": "increasing" if failure_count >= 2 else "stable",
            "change": trend_change
        },
        "prediction": {
            "outcome": prediction,
            "confidence": confidence_level
        },
        "automation": {
            "auto_action": auto_action,
            "auto_executed": auto_executed
        }
    }

    return result, updated_previous_analysis, system_state