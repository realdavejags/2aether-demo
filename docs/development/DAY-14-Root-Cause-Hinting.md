# Day 14 — Root Cause Hinting

**Project:** 2Aether QA Intelligence Platform
**Engine:** Silent Whisper
**Date:** March 6, 2026

---

# Overview

Day 14 introduced **Root Cause Hinting**, the third reasoning capability of the Silent Whisper engine.

This feature allows the system to infer **which system component may be responsible for correlated test failures**.

Previously, Silent Whisper could detect:

• repeated failures
• correlated failures

With this update, the system can now suggest **possible root causes**.

---

# Motivation

Detecting that tests fail together is helpful, but engineers ultimately want to know:

> What part of the system is likely causing these failures?

Root Cause Hinting attempts to answer this by analyzing which system component is associated with the failing tests.

---

# Root Cause Inference Strategy

The engine uses a simple knowledge mapping between **tests and system components**.

Example mapping:

```text
test_login → authentication_service
test_auth_token → authentication_service
test_session_refresh → authentication_service

test_db_connection → database_service
test_user_fetch → database_service
```

If multiple failing tests are associated with the same component, the system infers that component as the **likely root cause**.

---

# Root Cause Engine

A new module was implemented:

```text
core/silent_whisper/root_cause_engine.py
```

Responsibilities:

• analyze correlated failures
• map tests to system components
• infer the most likely component responsible
• calculate a confidence score

---

# Confidence Score

Confidence is calculated using the proportion of failing tests associated with a specific component.

Formula:

```text
confidence = matching_tests / total_tests
```

Example:

```text
2 tests mapped to authentication_service
2 total failing tests

confidence = 2 / 2 = 1.0
```

Confidence values are normalized as floating-point numbers to ensure consistent output.

Example:

```text
1.0
0.75
0.5
```

---

# New API Endpoint

A new endpoint was added to expose root cause inference results.

Endpoint:

```text
GET /whisper/root-causes
```

Purpose:

Analyze stored test events and return inferred root causes.

---

# Example Response

```json
{
  "root_causes_detected": [
    {
      "build_id": "build_200",
      "likely_component": "authentication_service",
      "confidence": 1.0,
      "tests": [
        "test_login",
        "test_auth_token"
      ]
    }
  ],
  "total_root_causes": 1
}
```

---

# Silent Whisper Capabilities

At the end of Day 14, the reasoning engine now supports three layers of analysis.

### v0.1 Pattern Detection

Detects repeated failures of the same test.

Endpoint:

```
GET /whisper/patterns
```

---

### v0.2 Failure Correlation

Detects tests that fail together within the same build.

Endpoint:

```
GET /whisper/correlations
```

---

### v0.3 Root Cause Hinting

Infers likely system components responsible for failures.

Endpoint:

```
GET /whisper/root-causes
```

---

# Current System Pipeline

```
Test Runner
     ↓
Event Ingestion (FastAPI)
     ↓
SQLite Event Storage
     ↓
Silent Whisper Reasoning Engine
     ├── Pattern Detection
     ├── Correlation Detection
     └── Root Cause Hinting
```

---

# Outcome

By the end of Day 14, Silent Whisper gained the ability to **infer potential root causes of test failures**.

This marks the first step toward **AI-assisted QA analysis** within the 2Aether platform.

---

# Next Steps

Future development will focus on expanding the reasoning capabilities of Silent Whisper.

Possible improvements include:

• risk scoring models
• component instability detection
• failure trend analysis
• QA intelligence dashboards
