class ActionEngine:
    def apply(self, state, action):
        if action == "enable_caching" and not state["cache_enabled"]:
            state["cache_enabled"] = True
            state["build_time"] *= 0.7

        elif action == "increase_parallelism":
            state["parallel_jobs"] += 1
            state["build_time"] *= 0.8

        elif action == "fix_tests" and "test" in state["failed_steps"]:
            state["failed_steps"].remove("test")
            state["success_rate"] += 0.2

        elif action == "optimize_resources":
            state["build_time"] *= 0.9

        state["success_rate"] = min(state["success_rate"], 1.0)
        return state