class OutcomeEvaluator:

    @staticmethod
    def evaluate(system_state):
        """
        Determine if action was successful
        """

        import random

        status = system_state.get("status")

        # Simulate realistic outcomes

        if status == "escalated":
            # Mostly successful, sometimes not
            return random.choice([True, True, False])

        if status == "retrying":
            # Often fails
            return False

        if status == "investigating":
            # Uncertain / mixed
            return random.choice([True, False])

        return None