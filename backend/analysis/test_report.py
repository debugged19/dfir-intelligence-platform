from report_generator import ForensicReportGenerator

# Sample events
events = [
    {"timestamp": "10:00", "event_type": "admin_login"},
    {"timestamp": "10:05", "event_type": "suspicious_process"},
    {"timestamp": "10:10", "event_type": "external_connection"}
]

frg = ForensicReportGenerator()
report = frg.generate_report(events)

print("FORENSIC REPORT GENERATED:")
print(report)
