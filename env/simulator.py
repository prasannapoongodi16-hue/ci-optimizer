import copy

class Simulator:
    def __init__(self, action_engine, reward_engine):
        self.action_engine = action_engine
        self.reward_engine = reward_engine

    def simulate(self, state, action):
        temp_state = copy.deepcopy(state)
        old = copy.deepcopy(state)

        new_state = self.action_engine.apply(temp_state, action)
        reward = self.reward_engine.calculate(old, new_state)

        return {
            "predicted_state": new_state,
            "predicted_reward": reward
        }