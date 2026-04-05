class RuleAgent:
    def act(self, state):
        if not state["cache_enabled"]:
            return "enable_caching"
        if "test" in state["failed_steps"]:
            return "fix_tests"
        if state["parallel_jobs"] < 3:
            return "increase_parallelism"
        return "optimize_resources"