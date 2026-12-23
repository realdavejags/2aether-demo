# DAY 27 — Failure Evidence Layer

**Date:** 2026-03-18

---

# 🧠 Objective

Build the **Failure Evidence Layer** for the 2Aether platform.

This layer transforms raw QA events into **structured failure evidence** that can be used by downstream reasoning systems in Silent Whisper.

---

# 🧱 System Context

```text
events → evidence → reasoning → intelligence → UI
```

Day 27 focuses on:

```text
EVIDENCE LAYER
```

---

# 🎯 Purpose

The goal of this module is to:

* Extract failure-related signals from QA events
* Structure them into reusable intelligence inputs
* Provide a foundation for:

  * Root cause analysis (Day 28)
  * Correlation detection (Day 29)
  * Instability detection (Day 30)

---

# 📂 File Created

```text
core/intelligence/recent_failures.py
```

---

# 🏗️ Module Design

## Class

```python
class RecentFailuresAnalyzer:
```

---

## Input

```python
events: List[Dict[str, Any]]
```

---

## Output

```json
{
  "failure_evidence": {
    "recent_failures": [...],
    "failure_counts_by_test": {...},
    "failure_counts_by_component": {...},
    "unique_tests_affected": 0,
    "unique_components_affected": 0,
    "total_failures": 0
  }
}
```

---

# 🔧 Implementation Summary

Key logic implemented:

* Filter failed events
* Sort by timestamp (most recent first)
* Extract:

  * test names
  * components
* Count occurrences using `Counter`
* Generate structured evidence output

---

# 🔌 Integration Layer

## File Updated

```text
api/routes/dashboard_routes.py
```

---

## Changes Made

### 1. Added Analyzer Import

```python
from core.intelligence.recent_failures import RecentFailuresAnalyzer
```

---

### 2. Executed Analyzer

```python
events = []
recent_failures = recent_failures_analyzer.analyze(events=events)
```

---

### 3. Injected into Dashboard

```python
dashboard_data["failure_evidence"] = recent_failures["failure_evidence"]
```

---

### 4. Final Response Structure

```python
return {
    "dashboard": dashboard_data
}
```

---

# 🧠 Architecture Clarification

## Separation of Responsibilities

| Layer     | Responsibility                   |
| --------- | -------------------------------- |
| Analyzer  | Extract and process intelligence |
| Routes    | Shape API response               |
| Dashboard | Aggregate signals                |
| UI        | Display data                     |

---

## Key Rule

```text
Analyzers NEVER control API structure
Routes ALWAYS control API structure
```

---

# 🚨 Issue Encountered

## Problem

* `failure_evidence` was not appearing in API response

## Root Cause

* Duplicate endpoint:

  ```text
  /dashboard/overview
  ```

  existed in:

  * `dashboard_routes.py` ✅
  * `intelligence_routes.py` ❌

## Resolution

* Removed duplicate route from `intelligence_routes.py`
* Ensured only one owner for `/dashboard/overview`

---

# 🧪 Final Output (Working)

```json
{
  "dashboard": {
    "system_health": {...},
    "test_suite_health": {...},
    "build_stability": {...},
    "component_health": {...},
    "failure_trends": {...},
    "summary": {...},
    "failure_evidence": {
      "recent_failures": [],
      "failure_counts_by_test": {},
      "failure_counts_by_component": {},
      "unique_tests_affected": 0,
      "unique_components_affected": 0,
      "total_failures": 0
    }
  }
}
```

---

# 🧠 Key Learnings

* Importance of **route ownership and separation**
* Avoiding **endpoint collisions**
* Clean layering:

  * intelligence vs aggregation vs API
* Debugging runtime vs code issues

---

# 🚀 Outcome

After Day 27:

✅ Evidence layer implemented
✅ Dashboard integration complete
✅ API structure clean and stable
✅ System ready for reasoning layer

---

# 🔜 Next Step

**Day 28 — Root Cause Ranking Engine**

This will introduce:

```text
WHY failures are happening
```

and mark the beginning of true **AI-driven reasoning** in Silent Whisper.

---
