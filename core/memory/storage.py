import json
import os


def append_to_file(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "a") as f:
        f.write(json.dumps(data) + "\n")


def load_jsonl(path):
    if not os.path.exists(path):
        return []

    with open(path, "r") as f:
        return [json.loads(line) for line in f if line.strip()]