import copy
import random

class StateManager:
    def __init__(self):
        self.initial_state = {
            "build_time": 12.0,
            "success_rate": 0.7,
            "cache_enabled": False,
            "parallel_jobs": 1,
            "failed_steps": ["test"]
        }
        self.state = copy.deepcopy(self.initial_state)

    def reset(self):
        self.state = copy.deepcopy(self.initial_state)
        # Slight jitter each episode so repeated /auto_run demos are not identical
        bt = self.state["build_time"] + random.uniform(-1.8, 2.2)
        self.state["build_time"] = round(max(5.0, min(28.0, bt)), 1)
        sr = self.state["success_rate"] + random.uniform(-0.07, 0.07)
        self.state["success_rate"] = round(max(0.55, min(0.98, sr)), 2)
        return self.state

    def get_state(self):
        return self.state

    def update(self, new_state):
        self.state = new_state