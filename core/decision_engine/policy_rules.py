class PolicyRules:

    @staticmethod
    def select_action(scores, context):
        """
        Select the best action based on scores
        """

        # Optional: context-aware override (future-ready)
        if context.get("pattern") == "auth_failure_spike":
            return "escalate"

        # Default behavior
        best_action = max(scores, key=scores.get)

        return best_action