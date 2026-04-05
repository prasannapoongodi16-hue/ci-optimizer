# experiments/benchmarks/runner.py

from env.ci_env import CIEnvironment
from agent.rule_agent import RuleAgent
from agent.llm_agent import LLMAgent
from agent.rl_agent import RLAgent
from agent.scorer import Scorer


class BenchmarkRunner:
    def __init__(self):
        self.env = CIEnvironment()
        self.agents = {
            "rule": RuleAgent(),
            "llm": LLMAgent(),
            "rl": RLAgent()
        }
        self.scorer = Scorer()

    def run_episode(self, agent, max_steps=10):
        self.env.reset()
        done = False
        steps = 0

        while not done and steps < max_steps:
            state = self.env.state_manager.get_state()
            action = agent.act(state)
            _, _, done, _ = self.env.step(action)
            steps += 1

        history = self.env.get_history()
        score = self.scorer.evaluate(history)

        return score

    def run_all(self):
        results = {}

        for name, agent in self.agents.items():
            results[name] = self.run_episode(agent)

        return results