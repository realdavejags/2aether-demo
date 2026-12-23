from datetime import datetime, timedelta, UTC

def filter_failures(events, seconds, category=None):
    cutoff = datetime.now(UTC) - timedelta(seconds=seconds)

    results = []

    for e in events:
        # 🔥 SAFETY: skip bad events
        if "timestamp" not in e:
            continue

        try:
            event_time = datetime.fromisoformat(e["timestamp"])
        except ValueError:
            continue

        # timezone safety
        if event_time.tzinfo is None:
            event_time = event_time.replace(tzinfo=UTC)

        if event_time >= cutoff:
            if category is None or e.get("category") == category:
                results.append(e)

    return results