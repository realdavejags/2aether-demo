# Recent Failures Engine

Evidence Layer — Silent Whisper

---

# 🧠 Overview

The Recent Failures Engine is the **entry point into the intelligence pipeline**.

It transforms raw test execution events into structured **failure evidence**, which is used by all higher-level reasoning engines.

---

# 🎯 Purpose

Convert raw event data into:

* Structured failure records
* Aggregated failure counts
* Component-level impact
* Test-level failure tracking

---

# 📂 Source File

```text
core/intelligence/recent_failures.py
```

---

# 🧱 Input

```python
events: List[Dict[str, Any]]
```

Each event may include:

* test_name
* component
* status (passed / failed)

---

# 🏗️ Output

```json
{
  "failure_evidence": {
    "recent_failures": [],
    "failure_counts_by_test": {},
    "failure_counts_by_component": {},
    "unique_tests_affected": 0,
    "unique_components_affected": 0,
    "total_failures": 0
  }
}
```

---

# 🔧 Processing Logic

---

## 1. Filter Failed Events

Only events where:

```text
status == "failed"
```

---

## 2. Build Failure Records

Each failure includes:

* test_name
* component

---

## 3. Aggregate Metrics

### Failure Counts by Test

```text
test_name → number of failures
```

---

### Failure Counts by Component

```text
component → number of failures
```

---

### Unique Counts

* Unique tests affected
* Unique components affected

---

### Total Failures

```text
Total number of failed events
```

---

# 🧠 Role in Pipeline

```text
Events
  ↓
Recent Failures (THIS ENGINE)
  ↓
Root Cause Analysis
  ↓
Correlation
  ↓
Prediction
```

---

# 🔗 Dependencies

None — this is the **first intelligence layer**

---

# ⚠️ Design Notes

* Must remain lightweight and fast
* Should not include reasoning logic
* Pure data transformation only

---

# 🚀 Importance

This engine enables:

* Root cause analysis
* Failure correlation
* Instability detection

Without this layer, higher intelligence cannot function.

---

# 🔮 Future Enhancements

* Time-based filtering (recent N builds)
* Severity weighting
* Failure categorization

---
