# 2Aether – Non-Negotiable Constraints

This document defines rules that must not be violated during development.
They exist to protect the integrity, trust, and intent of 2Aether.

---

## Cloudless Constraints
- No cloud services of any kind
- No external APIs for inference or data processing
- No background uploads
- No telemetry or analytics
- No user data leaves the local environment

---

## Data Constraints
- All QA data is stored locally
- All learning happens locally
- All history persists across sessions
- No automatic data sharing

---

## Reasoning Constraints (Silent Whisper)
- Silent Whisper does not guess
- Silent Whisper does not hallucinate certainty
- Silent Whisper must explain *why* it says something
- Silent Whisper must express uncertainty when appropriate
- Silent Whisper never makes silent decisions

---

## Human-Centered Constraints
- QA judgment is never overridden
- Escalation is advisory, not authoritative
- Humans can ignore recommendations without penalty
- Calm communication over urgency

---

## Scope Constraints (For This Build)
- No full predictive ML
- No enterprise integrations
- No CI/CD automation
- No test execution frameworks
- No cloud sync

---

## Enforcement Rule
If a feature violates any constraint in this document, it does not ship.

---

The 4 Entities:

Entity 1: Issue

Represents a bug, defect, anomaly, or concern.

Purpose:

Anchor for QA memory
Source of patterns

Contains (conceptually):

ID
Title / summary
Type (bug, regression, UI issue, etc.)
Severity (human-assigned)
Timestamp
Context (freeform notes)
Status (open, closed, observed)

🚫 No reasoning
🚫 No risk score
🚫 No escalation logic

---

Entity 2: Pattern

Represents recurring similarities across issues.

Purpose:
Institutional memory
"We've seen this before."

Contains:
	Pattern ID
	Related issue IDS
	Pattern type (UI regression, state loss, etc.)
	Frequency
	Last seen timestamp

[x] No Decisions
[x] No UI logic

---

Entity 3: RiskSignal

PURPOSE:
	Input to Silent Whisper
	Basis for escalation

Contains:
	Linked Issue or Pattern
	Risk level (low/medium/high)
	Confidence level
	Reasoning reference (why this exists)

[x] No Alerts
[x] No UI Authority

---

Entity 4: Escalation Event

PURPOSE:
	Traceability
	Accountability
	Trust

Contains:
	Triggering Risk Signal
	Escalation level
	Timestamp
	Explanation shown to user
	User response (acknowledged/ignored)

[x] No Automation
[x] No Forced Action

