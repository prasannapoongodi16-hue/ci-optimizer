# agent/meta_agent.py

from agent.rule_agent import RuleAgent
from agent.llm_agent import LLMAgent

class MetaAgent:
    def __init__(self):
        self.rule = RuleAgent()
        self.llm = LLMAgent()

    def choose_action(self, state):
        # Simple hybrid intelligence
        if state["success_rate"] < 0.75:
            return self.llm.act(state)
        return self.rule.act(state)