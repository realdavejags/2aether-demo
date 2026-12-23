# Day 13 — Silent Whisper v0.2 (Failure Correlation Engine)

**Project:** 2Aether QA Intelligence Platform
**Date:** March 5, 2026
**Milestone:** Correlated Failure Detection

---

# Overview

Day 13 introduced the **Failure Correlation Engine**, expanding the capabilities of the Silent Whisper reasoning system.

Previously, the system could detect **repeated test failures**.
With this update, the platform can now detect **tests that fail together within the same build**.

This is the first step toward **automatic root cause analysis**.

---

# Motivation

Repeated failure detection helps identify unstable tests, but it does not explain relationships between failures.

In many real-world software systems, multiple tests fail simultaneously due to a **shared underlying issue** such as:

• a broken service
• an authentication failure
• a database outage
• a misconfigured environment

Detecting these correlations helps engineers quickly identify the **probable source of system instability**.

---

# Correlation Detection Logic

The Failure Correlation Engine analyzes stored test events and applies the following logic:

1. Retrieve stored test events from the database
2. Group test failures by `build_id`
3. Identify builds containing multiple failed tests
4. Generate a correlated failure cluster
5. Assign a risk level based on the number of failures

Conceptual workflow:

```
Test Events
     ↓
Group by Build ID
     ↓
Identify Multiple Failures
     ↓
Generate Correlated Failure Pattern
     ↓
Assign Risk Level
```

---

# Risk Classification

Risk levels are determined based on the number of unique failing tests detected in a build.

| Failing Tests      | Risk Level |
| ------------------ | ---------- |
| 2 failures         | Medium     |
| 3 or more failures | High       |

---

# Implementation

A new module was created:

```
core/silent_whisper/correlation_engine.py
```

This module analyzes test events and detects correlated failure clusters.

Example core logic:

```python
def detect_failure_correlations(events):
```

The function groups failed tests by build ID and produces correlation signals when multiple failures occur within the same build.

---

# New API Endpoint

The API was extended with a new endpoint for retrieving correlated failures.

Endpoint:

```
GET /whisper/correlations
```

Purpose:

Analyze stored test events and return detected correlated failure patterns.

---

# Example API Response

Example response produced by the system:

```json
{
  "correlations_detected": [
    {
      "pattern": "correlated_failures",
      "build_id": "build_200",
      "tests": [
        "test_auth_token",
        "test_login"
      ],
      "risk_level": "medium"
    }
  ],
  "total_correlations": 1
}
```

Interpretation:

Two tests failed in the same build, indicating a possible shared failure cause.

---

# Silent Whisper Capabilities (Current)

At the end of Day 13, Silent Whisper now supports two analysis layers:

### v0.1 — Pattern Detection

Detects repeated test failures.

Endpoint:

```
GET /whisper/patterns
```

Example signal:

```
test_login failed repeatedly
```

---

### v0.2 — Failure Correlation

Detects tests that fail together.

Endpoint:

```
GET /whisper/correlations
```

Example signal:

```
test_login + test_auth_token failed together
```

---

# Platform Architecture

Current system pipeline:

```
Test Execution
      ↓
Event Ingestion (FastAPI)
      ↓
SQLite Event Storage
      ↓
Silent Whisper Reasoning Engine
      ↓
Pattern Detection
      ↓
Correlation Detection
```

This architecture enables the platform to begin reasoning about **relationships between test failures**, not just individual events.

---

# Development Outcome

By the end of Day 13, the 2Aether platform now includes:

• event ingestion pipeline
• persistent test event storage
• repeated failure detection
• correlated failure detection
• API endpoints for retrieving analysis results

Silent Whisper now performs **multi-layer analysis of QA signals**.

---

# Next Milestone

## Day 14 — Root Cause Hinting

The next step is to introduce **root cause inference signals**.

Instead of only detecting correlated failures, Silent Whisper will begin suggesting possible system components responsible for failures.

Example future signal:

```
Correlated Failures Detected

Tests:
test_login
test_auth_token
test_session_refresh

Likely Component:
authentication_service

Confidence:
0.72
```

This will mark the beginning of **AI-assisted root cause analysis** within the 2Aether platform.

---

# Status

Day 13 is complete.

Silent Whisper v0.2 is operational and capable of detecting correlated test failures.
