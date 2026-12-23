class PolicyUpdater:

    @staticmethod
    def update(feedback_history, scorer, learning_rate=0.5):
        """
        Adjust scoring weights based on NEW feedback only
        """

        if not feedback_history:
            return

        for feedback in feedback_history:
            action = feedback.get("action")
            score = feedback.get("score")

            if action not in scorer.weights:
                continue

            if score is None:
                continue

            if score > 0:
                scorer.reward(action, learning_rate)

            elif score < 0:
                scorer.penalize(action, learning_rate)