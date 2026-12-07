"""Audit fictional cookie policy metadata without reading browser profiles."""
import json

def audit(record):
    return {
        "secure": record.get("secure") is True,
        "httponly": record.get("httponly") is True,
        "samesite": record.get("samesite") in ("Strict", "Lax"),
    }

if __name__ == "__main__":
    samples = [{"secure": True, "httponly": True, "samesite": "Lax"},
               {"secure": False, "httponly": False, "samesite": "None"}]
    for sample in samples:
        print(json.dumps(audit(sample)))
