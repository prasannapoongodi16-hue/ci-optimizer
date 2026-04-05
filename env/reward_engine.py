class RewardEngine:
    def calculate(self, old, new):
        time_gain = old["build_time"] - new["build_time"]
        success_gain = new["success_rate"] - old["success_rate"]

        reward = 0
        reward += time_gain * 5
        reward += success_gain * 10

        if new["cache_enabled"] and not old["cache_enabled"]:
            reward += 3

        if len(new["failed_steps"]) < len(old["failed_steps"]):
            reward += 5

        if time_gain <= 0 and success_gain <= 0:
            reward -= 2

        return round(reward, 2)

    # 🔥 ADD THIS
    def is_done(self, state):
        return (
            state["build_time"] < 5 and
            state["success_rate"] > 0.95
        )