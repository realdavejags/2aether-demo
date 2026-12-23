# Day 18 — Flaky Test Detection Engine

**Project:** 2Aether QA Intelligence Platform
**Engine:** Silent Whisper — Flaky Test Detection Engine
**Date:** March 10, 2026

---

# Overview

Day 18 introduces the **Flaky Test Detection Engine**, a reasoning module within the Silent Whisper intelligence system designed to detect unreliable tests that pass and fail intermittently without underlying code changes.

Flaky tests are a major problem in real-world QA environments because they generate **false failure signals**, slow down CI/CD pipelines, and reduce developer trust in automated test suites.

This engine enables Silent Whisper to identify tests that show inconsistent behavior across multiple runs and flag them as **likely flaky**.

---

# Why Flaky Tests Matter

Flaky tests create several challenges in QA systems:

• They produce **false-positive failures** in CI pipelines
• Developers waste time investigating issues that are not real bugs
• Engineers may begin ignoring failing tests
• Real defects may become hidden behind noisy failures

Detecting flaky tests early allows teams to focus on **real system issues** rather than unreliable tests.

---

# Flaky Test Detection Signals

The engine evaluates three signals to determine whether a test is likely flaky.

## 1. Pass/Fail Switching

Flaky tests frequently alternate between passing and failing.

Example test history:

```
PASS
FAIL
PASS
FAIL
PASS
```

This pattern indicates unstable test behavior.

---

## 2. Failure Rate

Tests that fail sometimes but not consistently are suspicious.

Example:

```
Runs: 10
Failures: 4
Failure Rate: 0.40
```

Failure rates between **20% and 60%** are common indicators of flaky behavior.

---

## 3. Run Count

A test must run enough times before it can be classified as flaky.

Example:

```
Runs: 20
Failures: 8
Passes: 12
```

Higher run counts provide stronger statistical confidence.

---

# Engine Implementation

The Flaky Test Detection Engine was implemented as a new module within the Silent Whisper engine directory.

Engine location:

```
core/silent_whisper/flaky_test_engine.py
```

The engine processes historical test results and identifies tests that:

• show high pass/fail switching
• maintain a moderate failure rate
• have sufficient execution history

Tests meeting these conditions are classified as **likely_flaky**.

---

# Example Output

Example API response:

```json
{
  "test": "test_login",
  "runs": 10,
  "failures": 4,
  "passes": 6,
  "failure_rate": 0.4,
  "switch_rate": 0.5,
  "classification": "likely_flaky"
}
```

This indicates the test shows unstable behavior across multiple executions.

---

# API Integration

Two new endpoints were added to expose flaky test intelligence.

---

## Whisper Engine Endpoint

```
GET /whisper/flaky-tests
```

This endpoint returns the **raw output of the flaky detection engine**.

Example response:

```json
{
  "flaky_tests_detected": [],
  "total_flaky_tests": 0
}
```

---

## Intelligence API Endpoint

```
GET /intelligence/flaky-tests
```

This endpoint exposes structured intelligence suitable for dashboards and integrations.

Example response:

```json
{
  "intelligence_type": "flaky_tests",
  "total_flaky_tests": 1,
  "data": [...]
}
```

---

# Architecture Improvement — FastAPI Dependency Injection

Day 18 also introduced a significant architecture improvement to the backend.

The API previously used manual database session access:

```
db: Session = next(get_db())
```

This approach was replaced with **FastAPI dependency injection**.

Updated pattern:

```
db: Session = Depends(get_db)
```

Benefits include:

• automatic database session management
• cleaner endpoint definitions
• improved scalability and maintainability
• alignment with production FastAPI best practices

This change removed manual session handling across all endpoints.

---

# Silent Whisper Engine Stack (Day 18)

The reasoning engine now includes the following modules:

```
pattern_detector.py
correlation_engine.py
root_cause_engine.py
risk_engine.py
component_instability_engine.py
failure_frequency_engine.py
flaky_test_engine.py
```

Total reasoning engines implemented: **7**

---

# Reasoning Pipeline (Current)

The Silent Whisper reasoning pipeline now operates as follows:

```
QA Signals
   ↓
Event Ingestion
   ↓
Event Database
   ↓
Silent Whisper Engines
   ├ Pattern Detection
   ├ Failure Correlation
   ├ Root Cause Inference
   ├ System Risk Scoring
   ├ Component Instability Detection
   ├ Failure Frequency Analysis
   └ Flaky Test Detection
   ↓
Intelligence API
```

---

# Impact of Day 18

Day 18 significantly improves the system's ability to distinguish between **real system failures** and **test instability**.

The addition of flaky test detection reduces noise in the QA signal pipeline and enables more accurate reasoning across other Silent Whisper engines.

---

# Next Development Phase

The next reasoning module planned for Silent Whisper is the **Evidence Scoring Engine**.

Planned module:

```
core/silent_whisper/evidence_scoring_engine.py
```

This engine will assign confidence levels to inferred root causes and improve the reliability of Silent Whisper's analytical output.

---

# Summary

Day 18 introduces the **Flaky Test Detection Engine**, a key intelligence capability for identifying unreliable automated tests.

Combined with the introduction of **FastAPI dependency injection**, the backend architecture is now more robust, maintainable, and aligned with professional FastAPI development practices.

The Silent Whisper reasoning engine continues to evolve toward a fully capable **QA intelligence system** capable of detecting patterns, correlations, system risk, instability, and test reliability issues.
