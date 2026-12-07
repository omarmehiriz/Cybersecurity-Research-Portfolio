"""Summarize synthetic cookie policy checks offline."""
import json
import sys

def summarize(lines):
    counts = {"records": 0, "policy_failures": 0}
    for line in lines:
        record = json.loads(line)
        counts["records"] += 1
        if not all(record.get(k) is True for k in ("secure", "httponly", "samesite")):
            counts["policy_failures"] += 1
    return counts

if __name__ == "__main__":
    print(json.dumps(summarize(sys.stdin), indent=2))
