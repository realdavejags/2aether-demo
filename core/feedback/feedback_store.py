class FeedbackStore:
    def __init__(self):
        self.history = []
        self.processed_index = 0

    def save(self, feedback):
        self.history.append(feedback)

    def get_new(self):
        new_feedback = self.history[self.processed_index:]
        self.processed_index = len(self.history)
        return new_feedback