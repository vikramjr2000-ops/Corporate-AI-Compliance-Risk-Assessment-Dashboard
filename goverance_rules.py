"""Rules for a preliminary AI ethics and governance assessment."""


def assess_ai_system(data):
    """Return a list of governance issues identified from the submitted data."""
    issues = []

    if data.get("automated_decision_making", False) and not data.get(
        "human_review", False
    ):
        issues.append(
            "The AI system makes automated decisions without human review, which "
            "may create bias, unfair outcomes, or accountability risks."
        )

    risk_level = str(data.get("risk_level", "")).lower()
    if risk_level == "high":
        issues.append(
            "The AI system is classified as high risk and requires additional "
            "scrutiny and compliance review. Add measures to support transparency, "
            "accountability, and fairness."
        )

    if data.get("personal_data", False) or data.get("sensitive_data", False):
        issues.append(
            "The system processes personal or sensitive data. Review privacy, "
            "security, and data protection safeguards."
        )

    return issues
