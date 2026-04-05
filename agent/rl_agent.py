# agent/rl_agent.py

import random

class RLAgent:
    def __init__(self):
        self.actions = [
            "enable_caching",
            "increase_parallelism",
            "fix_tests",
            "optimize_resources"
        ]

    def act(self, state):
        return random.choice(self.actions)