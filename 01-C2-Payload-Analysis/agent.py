"""Generate synthetic endpoint events; no device access or network connection."""
import json

def events():
    return [
        {"event": "connection", "destination": "192.0.2.10", "synthetic": True},
        {"event": "process", "category": "discovery", "synthetic": True},
        {"event": "file", "category": "image", "synthetic": True},
    ]

if __name__ == "__main__":
    for event in events():
        print(json.dumps(event))
