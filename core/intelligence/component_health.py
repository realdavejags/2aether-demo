from typing import Dict, Any

from core.silent_whisper.reasoning_pipeline import run_reasoning_pipeline


class ComponentHealthAnalyzer:

    def analyze(self, events) -> Dict[str, Any]:

        reasoning = run_reasoning_pipeline(events)

        instability = reasoning.get("instability", [])
        patterns = reasoning.get("patterns", [])
        failure_frequency = reasoning.get("failure_frequency", [])

        component_scores = {}

        # -----------------------------
        # Instability Signals
        # -----------------------------

        for component in instability:

            name = component.get("component")

            if name not in component_scores:
                component_scores[name] = 100

            component_scores[name] -= int(component.get("failure_rate", 0) * 2)

        # -----------------------------
        # Repeated Failure Patterns
        # -----------------------------

        for pattern in patterns:

            comp = pattern.get("component")

            if comp:

                if comp not in component_scores:
                    component_scores[comp] = 100

                component_scores[comp] -= 10

        # -----------------------------
        # Failure Frequency
        # -----------------------------

        for item in failure_frequency:

            comp = item.get("component")

            if comp:

                if comp not in component_scores:
                    component_scores[comp] = 100

                component_scores[comp] -= 5

        report = []

        for comp, score in component_scores.items():

            report.append({
                "component": comp,
                "health_score": max(score, 0),
                "status": self._classify(score)
            })

        return {
            "components_analyzed": len(report),
            "components": report
        }

    def _classify(self, score):

        if score >= 85:
            return "healthy"

        if score >= 65:
            return "moderate"

        if score >= 45:
            return "unstable"

        return "critical"