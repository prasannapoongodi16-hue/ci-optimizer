# agent/scorer.py

class Scorer:
    def evaluate(self, history):
        total_reward = sum(h["reward"] for h in history)

        return {
            "total_reward": round(total_reward, 3),
            "steps": len(history),
            "avg_reward": round(total_reward / max(1, len(history)), 3)
        }