from phase_correlator import PhaseCorrelator

events = [
    {"timestamp": "10:00", "event_type": "admin_login"},
    {"timestamp": "10:05", "event_type": "suspicious_process"},
    {"timestamp": "10:10", "event_type": "external_connection"}
]

pc = PhaseCorrelator()
timeline = pc.correlate(events)

for t in timeline:
    print(t)
