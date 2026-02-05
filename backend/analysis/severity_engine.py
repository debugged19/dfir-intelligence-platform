class SeverityEngine:
    """
    Computes an incident severity score based on forensic events.
    """

    def calculate_severity(self, events):
        score = 0
        reasons = []

        for e in events:
            event_type = e.get("event_type", "")

            if event_type == "external_connection":
                score += 40
                reasons.append("External connection detected")

            elif event_type == "suspicious_process":
                score += 20
                reasons.append("Suspicious process executed")

        if score >= 50:
            level = "HIGH"
        elif score >= 20:
            level = "MEDIUM"
        else:
            level = "LOW"

        return {
            "score": score,
            "level": level,
            "reasons": reasons
        }
