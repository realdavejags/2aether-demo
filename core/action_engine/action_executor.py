class ActionExecutor:

    @staticmethod
    def execute(action, context):
        """
        Executes the chosen action
        """

        system_state = context.get("system_state", {})
        executed = False

        if action == "escalate":
            system_state["severity"] = "high"
            system_state["status"] = "escalated"
            executed = True

        elif action == "retry":
            system_state["retry_count"] = system_state.get("retry_count", 0) + 1
            system_state["status"] = "retrying"
            executed = True

        elif action == "investigate":
            system_state["status"] = "investigating"
            executed = True

        elif action == "ignore":
            system_state["status"] = "stable"
            executed = False

        return executed, system_state