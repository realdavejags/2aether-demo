from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from data.database import get_db
from core.models import TestEvent, TestEventRequest


router = APIRouter()


# -----------------------------------------------------
# Helper Function
# -----------------------------------------------------

def fetch_events(db: Session):
    return db.query(TestEvent).all()


# -----------------------------------------------------
# Event Ingestion
# -----------------------------------------------------

@router.post("/events/test-result")
def create_test_event(event: TestEventRequest, db: Session = Depends(get_db)):

    new_event = TestEvent(
        test_name=event.test_name,
        status=event.status,
        duration=event.duration,
        build_id=event.build_id
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return {
        "message": "Test event recorded",
        "event_id": new_event.id
    }


# -----------------------------------------------------
# Event Retrieval
# -----------------------------------------------------

@router.get("/events")
def get_events(db: Session = Depends(get_db)):

    events = fetch_events(db)

    return {
        "total_events": len(events),
        "events": events
    }