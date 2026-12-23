class ScoringModel:

	def __init__(self):
		self.weights = {
			"escalate": 8,
			"investigate": 6,
			"retry": 5,
			"ignore": 3
		}

	def evaluate(self, context):
		severity = context.get("severity", "low")
		frequency = context.get("failure_count", 0)
		trend = context.get("trend", "stable")

		scores = {action: 0 for action in self.weights}

		# Base weights
		for action in scores:
			scores[action] += self.weights[action]

		# Context influence
		if severity == "high":
			scores["escalate"] += 3

		if trend == "worsening":
			scores["investigate"] += 5

		if frequency > 5:
			scores["escalate"] += 2

		return scores

	def reward(self, action, amount=1):
		if action in self.weights:
			self.weights[action] = min(self.weights[action] + amount, 20)

	def penalize(self, action, amount=1):
		if action in self.weights:
			self.weights[action] = max(self.weights[action] - amount, 1)

	def explain(self, context):
		return {
			"weights": self.weights,
			"context": context
		}