# agent/llm_agent.py

class LLMAgent:
    def act(self, state):
        # Simulated intelligent reasoning (replace with OpenAI later)

        if state["success_rate"] < 0.8:
            return "fix_tests"

        if not state["cache_enabled"]:
            return "enable_caching"

        if state["parallel_jobs"] < 3:
            return "increase_parallelism"

        return "optimize_resources"