from backend.analysis.severity_engine import SeverityEngine
from backend.analysis.explanation_engine import ExplanationEngine
from backend.analysis.phase_correlator import PhaseCorrelator


class IncidentIntelligence:
    """
    Orchestrates automated DFIR incident analysis.
    """

    def __init__(self):
        self.severity_engine = SeverityEngine()
        self.explanation_engine = ExplanationEngine()
        self.phase_correlator = PhaseCorrelator()

    def analyze(self, events):
        severity = self.severity_engine.calculate_severity(events)
        explanation = self.explanation_engine.explain(severity)
        timeline = self.phase_correlator.correlate(events)

        return {
            "severity": severity,
            "explanation": explanation,
            "timeline": timeline
        }
