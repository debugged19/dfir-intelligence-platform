from incident_intelligence import IncidentIntelligence

# Sample simulated events
events = [
    {"timestamp": "10:00", "event_type": "admin_login"},
    {"timestamp": "10:05", "event_type": "suspicious_process"},
    {"timestamp": "10:10", "event_type": "external_connection"}
]

ii = IncidentIntelligence()
result = ii.analyze(events)

print("SEVERITY RESULT:")
print(result["severity"])
print("\nEXPLANATION:")
print(result["explanation"])
print("\nATTACK TIMELINE:")
for event in result["timeline"]:
    print(event)
