# Day 15 — System Risk Scoring & Platform Architecture

**Project:** 2Aether QA Intelligence Platform
**Engine:** Silent Whisper
**Date:** March 7, 2026

---

# Overview

Day 15 introduced two major improvements to the 2Aether platform:

1. **System Risk Scoring** within the Silent Whisper reasoning engine.
2. Structural architectural improvements including:

   * an **Evidence Layer**
   * **API validation using Pydantic**
   * introduction of the **three-subsystem architecture model**

These changes move the system closer to a true **QA Intelligence Platform** rather than a traditional QA reporting tool.

---

# Platform Vision

2Aether is designed to analyze **QA signals** and convert them into **system intelligence**.

Unlike traditional QA tools that simply report test results, 2Aether attempts to infer:

* instability patterns
* correlated failures
* potential root causes
* system risk levels

Conceptually the system operates as:

```
test signals
      ↓
evidence
      ↓
reasoning engines
      ↓
system intelligence
```

---

# The Three Subsystems of 2Aether

To support long-term scalability and clarity, the platform architecture is divided into **three primary subsystems**.

---

## 1. Signal Layer

The Signal Layer is responsible for **collecting signals from software systems**.

Examples of signals:

* automated test results
* build pipeline outcomes
* CI events
* system errors
* deployment events

Current implementation:

```
POST /events/test-result
```

Architecture:

```
Software Systems
      ↓
Signal Ingestion API
      ↓
Event Storage
```

Current storage system:

```
SQLite
```

Future scalable architecture could evolve into:

```
Signal API
      ↓
Event Stream
      ↓
Processing Workers
      ↓
Long-term Storage
```

Possible event streaming technologies:

* Kafka
* Redis Streams
* RabbitMQ

The key architectural advantage is that **2Aether already uses event ingestion**, meaning it can scale without redesigning the API.

---

## 2. Intelligence Layer — Silent Whisper

The Intelligence Layer is powered by the **Silent Whisper reasoning engine**.

Silent Whisper interprets incoming signals and attempts to infer system behavior.

Current reasoning modules include:

```
Pattern Detection
Failure Correlation
Root Cause Hinting
System Risk Scoring
```

Reasoning pipeline:

```
signals
   ↓
evidence
   ↓
hypotheses
   ↓
confidence
   ↓
risk signals
```

---

# Evidence Layer Introduction

Day 15 introduced the **Evidence Layer**, which fundamentally changes how the reasoning engines operate.

Instead of passing results between engines, the system now builds a shared **Evidence Store**.

Previous architecture:

```
events → patterns → correlations → root causes → risk
```

New architecture:

```
events
   ↓
evidence builder
   ↓
shared evidence store
   ↓
reasoning engines
```

Each reasoning engine now has access to the same pool of evidence.

This design allows Silent Whisper to scale into a more advanced reasoning system without redesigning the engines.

---

# Silent Whisper Reasoning Capabilities

At the end of Day 15, Silent Whisper provides four intelligence signals.

---

### Pattern Detection

Detects repeated test failures.

Endpoint:

```
GET /whisper/patterns
```

---

### Failure Correlation

Detects tests that fail together within the same build.

Endpoint:

```
GET /whisper/correlations
```

---

### Root Cause Hinting

Infers the most likely component responsible for failures.

Endpoint:

```
GET /whisper/root-causes
```

---

### System Risk Scoring

Evaluates the overall system risk based on detected root causes.

Endpoint:

```
GET /whisper/system-risk
```

Example response:

```
{
  "system_risk_score": 1.0,
  "risk_level": "high",
  "high_risk_components": [
    "authentication_service"
  ]
}
```

---

# API Validation Improvements

Day 15 also introduced **Pydantic request validation** for API ingestion.

The ingestion endpoint now uses a typed request schema:

```
class TestEventRequest(BaseModel):
    test_name: str
    status: str
    duration: Optional[float]
    build_id: str
```

This provides:

* automatic request validation
* OpenAPI schema generation
* improved Swagger documentation
* rejection of invalid payloads

Example valid request:

```
POST /events/test-result
```

```
{
  "test_name": "test_login",
  "status": "failed",
  "duration": 1.2,
  "build_id": "build_001"
}
```

Invalid payloads now return:

```
422 Validation Error
```

---

# Interaction Layer

The Interaction Layer is responsible for **delivering intelligence to engineers**.

Current interface:

* FastAPI endpoints
* Swagger UI

Future possibilities:

* dashboards
* CLI tools
* Slack alerts
* IDE plugins

---

# Current System Pipeline

The complete architecture now looks like this:

```
Software Systems
      ↓
Signal Layer
(Event Ingestion API)
      ↓
Event Storage
(SQLite)
      ↓
Evidence Builder
      ↓
Evidence Store
      ↓
Silent Whisper Engines
  ├ Pattern Detection
  ├ Failure Correlation
  ├ Root Cause Hinting
  └ System Risk Scoring
      ↓
Interaction Layer
(API / UI)
```

---

# Why This Architecture Is Unique

Most QA tools operate using the model:

```
tests → results → dashboards
```

2Aether instead operates as a **signal intelligence system**:

```
signals → evidence → reasoning → intelligence
```

This shifts the platform from simple reporting toward **automated QA reasoning**.

---

# Outcome of Day 15

By the end of Day 15, the platform now includes:

* event-based signal ingestion
* Pydantic API validation
* Evidence Layer architecture
* multi-stage reasoning engine
* system-level risk analysis

These improvements significantly strengthen the foundation of the 2Aether QA Intelligence Platform.

---

# Next Steps

Future development will focus on expanding Silent Whisper’s analytical capabilities.

Upcoming modules may include:

* component instability detection
* flaky test detection
* cross-build failure trend analysis
* incident detection
* intelligence-level API endpoints

These additions will continue evolving 2Aether into a full **QA intelligence platform**.
