from fastapi import APIRouter
from datetime import datetime
from typing import Dict

# 🔥 Import shared intelligence components
from api.routes.intelligence_routes import event_store, analyze_events

router = APIRouter()


@router.post("/event")
def ingest_event(event: Dict):

    # ✅ Validate required fields
    required_fields = ["type", "message"]

    for field in required_fields:
        if field not in event:
            return {"error": f"Missing required field: {field}"}

    # ✅ Normalize + enrich event
    enriched_event = {
        "id": len(event_store) + 1,
        "type": event["type"],
        "message": event["message"],
        "timestamp": datetime.utcnow().isoformat(),
        "metadata": {
            k: v for k, v in event.items() if k not in ["type", "message"]
        }
    }

    # ✅ Store event
    event_store.append(enriched_event)

    # 🔥 AUTO ANALYZE (this is the key line you were stuck on)
    findings = analyze_events(event_store)

    # ✅ Return real-time intelligence
    return {
        "status": "event_received",
        "event_id": enriched_event["id"],
        "total_events": len(event_store),
        "current_issues": findings
    }