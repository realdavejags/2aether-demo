from datetime import datetime, timedelta, UTC


def detect_auth_spike(events, threshold=3, window_seconds=60):
    now = datetime.now(UTC)
    window_start = now - timedelta(seconds=window_seconds)

    count = 0

    for e in events:
        event_time = datetime.fromisoformat(e["timestamp"])

        # ensure timezone safety
        if event_time.tzinfo is None:
            event_time = event_time.replace(tzinfo=UTC)

        if event_time >= window_start:
            count += 1

    return count >= threshold