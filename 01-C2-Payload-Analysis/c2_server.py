"""Offline analysis of synthetic endpoint telemetry."""
import json
import sys
from collections import Counter

def summarize(lines):
    counts = Counter()
    for line in lines:
        event = json.loads(line)
        if event.get("synthetic") is not True:
            raise ValueError("Only synthetic events are accepted")
        counts[event["event"]] += 1
    return dict(counts)

if __name__ == "__main__":
    print(json.dumps(summarize(sys.stdin), indent=2))
