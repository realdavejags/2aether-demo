class FeedbackScore:

    @staticmethod
    def score(feedback):
        """
        Assign score to action outcome
        """

        result = feedback.get("result")

        if result is True:
            return 10

        elif result is False:
            return -5

        return 0