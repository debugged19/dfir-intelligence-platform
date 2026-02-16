import json

def load_logs_from_file(file_path):
    with open(file_path, "r") as f:
        data = json.load(f)

    events = []

    for entry in data:
        events.append({
            "timestamp": entry.get("timestamp"),
            "event_type": entry.get("event_type"),
            "source": entry.get("source", "unknown"),
            "details": entry.get("details", "")
        })

    return events
