class PhaseCorrelator:
    """
    Maps forensic events to DFIR attack phases.
    """

    PHASE_MAP = {
        "admin_login": "Initial Access",
        "suspicious_process": "Execution",
        "registry_persistence": "Persistence",
        "external_connection": "Command and Control"
    }

    def correlate(self, events):
        timeline = []

        for e in events:
            event_type = e.get("event_type", "unknown")

            timeline.append({
                "timestamp": e.get("timestamp", "N/A"),
                "event_type": event_type,
                "phase": self.PHASE_MAP.get(event_type, "Unknown")
            })

        return timeline
