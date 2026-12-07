"""Classify fictional protection observations without accessing credentials."""
import json

def classify(observation):
    if observation.get("error"):
        return "inconclusive"
    if observation.get("verified_protection") is True:
        return "protection_observed"
    return "not_verified"

if __name__ == "__main__":
    samples = [{"verified_protection": True}, {"error": "unsupported_format"}, {}]
    print(json.dumps([classify(sample) for sample in samples], indent=2))
