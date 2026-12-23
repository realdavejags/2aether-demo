class FeedbackCollector:

    @staticmethod
    def collect(action, context, result):
        """
        Collect feedback after an action is executed
        """

        return {
            "action": action,
            "pattern": context.get("pattern"),
            "severity": context.get("severity"),
            "trend": context.get("trend"),
            "result": result,
            "timestamp": context.get("system_state", {}).get("timestamp")
        }