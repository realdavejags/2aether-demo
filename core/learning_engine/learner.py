from datetime import datetime, UTC


class LearningEngine:
    def __init__(self):
        self.pattern_stats = {}

    def record_pattern(self, pattern, severity):
        now = datetime.now(UTC).isoformat()

        if pattern not in self.pattern_stats:
            self.pattern_stats[pattern] = {
                "count": 0,
                "last_seen": now,
                "severity_history": []
            }

        self.pattern_stats[pattern]["count"] += 1
        self.pattern_stats[pattern]["last_seen"] = now
        self.pattern_stats[pattern]["severity_history"].append(severity)

    def get_pattern_count(self, pattern):
        if pattern in self.pattern_stats:
            return self.pattern_stats[pattern]["count"]
        return 0