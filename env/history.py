class History:
    def __init__(self):
        self.logs = []

    def add(self, action, state, reward):
        self.logs.append({
            "action": action,
            "state": state,
            "reward": reward
        })

    def get(self):
        return self.logs

    def clear(self):
        self.logs = []