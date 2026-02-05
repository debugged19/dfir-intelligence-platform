class ExplanationEngine:
    """
    Generates human-readable forensic explanations from severity analysis.
    """

    def explain(self, severity):
        text = f"Severity is {severity['level']}.\nReasons:\n"
        for reason in severity["reasons"]:
            text += f"- {reason}\n"
        return text
