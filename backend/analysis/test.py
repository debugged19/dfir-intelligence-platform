print("TEST FILE IS RUNNING")
from severity_engine import SeverityEngine
from explanation_engine import ExplanationEngine

events = [
    {"event_type": "external_connection"},
    {"event_type": "suspicious_process"}
]

sev = SeverityEngine()
result = sev.calculate_severity(events)

exp = ExplanationEngine()
print("RESULT:", result)
print("EXPLANATION:")
print(exp.explain(result))
