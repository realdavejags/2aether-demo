from core.memory.storage import append_to_file, load_jsonl
from core.memory.query_engine import filter_failures


class MemoryManager:
    def __init__(self):
        self.failures = load_jsonl("data/failures.jsonl")

    def store_failure(self, event):
        self.failures.append(event)
        append_to_file("data/failures.jsonl", event)

    def get_recent_failures(self, seconds=300, category=None):
        return filter_failures(self.failures, seconds, category)