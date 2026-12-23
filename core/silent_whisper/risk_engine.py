from collections import defaultdict


def calculate_system_risk(root_causes):

    component_risk = defaultdict(float)

    for cause in root_causes:

        component = cause["likely_component"]
        confidence = cause["confidence"]

        component_risk[component] += confidence

    if not component_risk:
        return {
            "system_risk_score": 0.0,
            "risk_level": "low",
            "high_risk_components": []
        }

    total_risk = sum(component_risk.values())
    avg_risk = round(total_risk / len(component_risk), 2)

    if avg_risk >= 0.75:
        risk_level = "high"
    elif avg_risk >= 0.4:
        risk_level = "medium"
    else:
        risk_level = "low"

    high_risk_components = sorted(
        component_risk,
        key=component_risk.get,
        reverse=True
    )

    return {
        "system_risk_score": avg_risk,
        "risk_level": risk_level,
        "high_risk_components": high_risk_components
    }