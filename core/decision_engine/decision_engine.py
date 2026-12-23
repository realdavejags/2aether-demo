class DecisionEngine:
    def __init__(self, policy, scorer):
        self.policy = policy
        self.scorer = scorer

    def decide(self, context):
        """
        Main decision entry point

        Steps:
        1. Score all possible actions
        2. Select best action using policy
        """

        scores = self.scorer.evaluate(context)

        decision = self.policy.select_action(scores, context)

        return decision