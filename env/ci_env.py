import copy
from env.state_manager import StateManager
from env.action_engine import ActionEngine
from env.reward_engine import RewardEngine
from env.simulator import Simulator
from env.history import History

class CIEnvironment:
    def __init__(self):
        self.state_manager = StateManager()
        self.action_engine = ActionEngine()
        self.reward_engine = RewardEngine()
        self.simulator = Simulator(self.action_engine, self.reward_engine)
        self.history = History()

    def reset(self):
        self.history.clear()
        return self.state_manager.reset()

    def get_actions(self):
        return [
            "enable_caching",
            "increase_parallelism",
            "fix_tests",
            "optimize_resources"
        ]

    def step(self, action):
        old_state = copy.deepcopy(self.state_manager.get_state())

        new_state = self.action_engine.apply(old_state, action)
        reward = self.reward_engine.calculate(
            self.state_manager.get_state(), new_state
        )

        self.state_manager.update(new_state)
        self.history.add(action, new_state, reward)

        done = self.reward_engine.is_done(new_state)

        return new_state, reward, done, {}

    def simulate(self, action):
        return self.simulator.simulate(
            self.state_manager.get_state(), action
        )

    def get_history(self):
        return self.history.get()

    def get_metrics(self):
        state = self.state_manager.get_state()
        return {
            "build_time": state["build_time"],
            "success_rate": state["success_rate"]
        }