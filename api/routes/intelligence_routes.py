from fastapi import APIRouter
from datetime import datetime, timezone
from typing import List, Dict

router = APIRouter()

# 🔹 In-memory store (temporary)
event_store: List[Dict] = []


# 🔍 ANALYSIS ENGINE
def analyze_events(events: List[Dict]):
    findings = []

    for event in events:
        if event["type"] == "auth_failure":
            findings.append({
                "issue": "Authentication Failure",
                "severity": "high",
                "event_id": event["id"]
            })

        elif event["type"] == "timeout":
            findings.append({
                "issue": "API Timeout",
                "severity": "medium",
                "event_id": event["id"]
            })

    return findings


# 📥 INGEST EVENT
@router.post("/intelligence/ingest")
def ingest_event(event: dict):

    required_fields = ["type", "message"]

    for field in required_fields:
        if field not in event:
            return {"error": f"Missing required field: {field}"}

    enriched_event = {
        "id": len(event_store) + 1,
        "type": event["type"],
        "message": event["message"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "metadata": {
            k: v for k, v in event.items() if k not in ["type", "message"]
        }
    }

    event_store.append(enriched_event)

    return {
        "status": "event_received",
        "event_id": enriched_event["id"],
        "total_events": len(event_store)
    }


# 📊 RUN ANALYSIS
@router.get("/intelligence/analyze")
def run_analysis():

    results = analyze_events(event_store)

    return {
        "total_events": len(event_store),
        "issues_detected": len(results),
        "findings": results
    }


# 🔧 FIX ENGINE (🔥 DAY 52 CORE)
@router.post("/intelligence/fix/{event_id}")
def fix_issue(event_id: int):

    event = next((e for e in event_store if e["id"] == event_id), None)

    if not event:
        return {"error": "Event not found"}

    fix_report = []

    if event["type"] == "auth_failure":
        fix_report.append("Reset authentication token")
        fix_report.append("Revalidated login session")
        fix_report.append("Cleared invalid credentials cache")

    elif event["type"] == "timeout":
        fix_report.append("Increased API timeout threshold")
        fix_report.append("Optimized backend response handling")
        fix_report.append("Added retry logic")

    return {
        "status": "fix_applied",
        "event_id": event_id,
        "fixes": fix_report
    }