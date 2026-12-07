import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class ResearchTests(unittest.TestCase):
    def test_telemetry(self):
        agent = load("01-C2-Payload-Analysis/agent.py")
        server = load("01-C2-Payload-Analysis/c2_server.py")
        self.assertEqual(server.summarize(map(json.dumps, agent.events())),
                         {"connection": 1, "process": 1, "file": 1})
        with self.assertRaises(ValueError):
            server.summarize(['{"event":"connection"}'])

    def test_cookie_policy(self):
        agent = load("02-Chromium-Cookie-Forensics/audit_agent.py")
        server = load("02-Chromium-Cookie-Forensics/audit_server.py")
        records = [agent.audit({"secure": True, "httponly": True, "samesite": "Lax"}),
                   agent.audit({})]
        self.assertEqual(server.summarize(map(json.dumps, records)),
                         {"records": 2, "policy_failures": 1})

    def test_protection(self):
        module = load("03-Credential-Extraction-Audit/credential_audit_tool.py")
        self.assertEqual(module.classify({"verified_protection": True}), "protection_observed")
        self.assertEqual(module.classify({"error": "unknown"}), "inconclusive")
        self.assertEqual(module.classify({}), "not_verified")
        self.assertEqual(module.classify({"error": "unknown", "verified_protection": True}), "inconclusive")
