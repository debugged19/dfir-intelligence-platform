import json
from backend.analysis.incident_intelligence import IncidentIntelligence


class ForensicReportGenerator:
    """
    Generates structured forensic reports from incident intelligence results.
    """

    def __init__(self):
        self.intel = IncidentIntelligence()

    def generate_report(self, events, output_file="forensic_report.json"):
        result = self.intel.analyze(events)

        report = {
            "summary": {
                "severity_level": result["severity"]["level"],
                "severity_score": result["severity"]["score"]
            },
            "reasons": result["severity"]["reasons"],
            "explanation": result["explanation"],
            "attack_timeline": result["timeline"]
        }

        with open(output_file, "w") as f:
            json.dump(report, f, indent=4)

        return report
