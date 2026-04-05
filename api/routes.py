from fastapi import APIRouter
from api.schemas import ActionRequest
from env.ci_env import CIEnvironment
from agent.meta_agent import MetaAgent
router = APIRouter()

env = CIEnvironment()
agent = MetaAgent()
@router.post("/reset")
def reset():
    return {"state": env.reset()}

@router.get("/actions")
def actions():
    return {"actions": env.get_actions()}

from api.schemas import StepResponse

@router.post("/step", response_model=StepResponse)
def step(req: ActionRequest):
    state, reward, done, _ = env.step(req.action)
    return {
        "state": state,
        "reward": reward,
        "done": done
    }

from api.schemas import SimulationResponse

@router.post("/simulate", response_model=SimulationResponse)
def simulate(req: ActionRequest):
    return env.simulate(req.action)

@router.get("/auto_step")
def auto_step():
    state = env.state_manager.get_state()
    action = agent.choose_action(state)
    new_state, reward, done, _ = env.step(action)

    return {
        "action": action,
        "state": new_state,
        "reward": reward,
        "done": done
    }

def _confidence_numeric(level: str) -> float:
    return {"high": 0.86, "medium": 0.58, "low": 0.34}.get(level, 0.5)


@router.get("/auto_run")
def auto_run():
    try:
        initial_state = env.reset()

        initial_metrics = {
            "build_time": initial_state["build_time"],
            "success_rate": initial_state["success_rate"]
        }

        done = False
        steps = 0
        max_steps = 10
        actions_taken = []

        while not done and steps < max_steps:
            state = env.state_manager.get_state()
            action = agent.choose_action(state)
            new_state, reward, done, _ = env.step(action)

            actions_taken.append({
                "action": action,
                "reward": reward,
                "build_time": new_state["build_time"],
                "success_rate": new_state["success_rate"]
            })

            steps += 1

        final_metrics = env.get_metrics()
        before_bt = float(initial_metrics["build_time"])
        after_bt = float(final_metrics["build_time"])
        time_delta = before_bt - after_bt
        time_reduction = round(time_delta, 2)
        time_reduction_pct = (
            round((time_delta / before_bt) * 100, 1) if before_bt > 0 else 0.0
        )
        success_rate_gain = round(
            float(final_metrics["success_rate"])
            - float(initial_metrics["success_rate"]),
            3,
        )

        total_reward = sum(entry["reward"] for entry in actions_taken)
        avg_reward = round(total_reward / steps, 3) if steps > 0 else 0.0

        conf_level = calculate_confidence(
            env.state_manager.get_state(), env.get_history()
        )
        confidence_score = _confidence_numeric(conf_level)

        return {
            "summary": {
                "before": initial_metrics,
                "after": final_metrics,
                "improvement": {
                    "time_reduction": time_reduction,
                    "time_reduction_pct": time_reduction_pct,
                    "success_rate_gain": success_rate_gain,
                }
            },
            "actions_taken": actions_taken,
            "score": {
                "total_reward": round(total_reward, 2),
                "steps": steps,
                "avg_reward": avg_reward,
            },
            "confidence_score": confidence_score,
            "total_steps": steps
        }

    except Exception as e:
        print("🔥 ERROR:", str(e))
        return {"error": str(e)}

@router.get("/history")
def history():
    return env.get_history()

@router.get("/metrics")
def metrics():
    return env.get_metrics()
from openai import OpenAI

import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def calculate_confidence(state, history):
    score = 0

    # 📉 Build time improvement (strong signal)
    if state["build_time"] < 15:
        score += 2
    if state["build_time"] < 10:
        score += 2

    # 📈 Success rate improvement
    if state["success_rate"] > 0.8:
        score += 2
    if state["success_rate"] > 0.9:
        score += 2

    # 🔁 Reward trend (learning signal)
    rewards = [step["reward"] for step in history] if history else []
    if len(rewards) >= 2:
        if rewards[-1] > rewards[0]:
            score += 2
        if sum(rewards)/len(rewards) > 3:
            score += 2

    # 🧠 Stability
    if len(state["failed_steps"]) == 0:
        score += 2

    # 🎯 Normalize to 0–10 scale
    score = min(score, 10)

    # 🔥 Dynamic thresholds
    if score >= 7:
        return "high"
    elif score >= 4:
        return "medium"
    else:
        return "low"

@router.get("/explain")
def explain():
    state = env.state_manager.get_state()
    history = env.get_history()

    confidence = calculate_confidence(state, history)

    if not state["cache_enabled"]:
        return {
            "action": "enable_caching",
            "reason": f"Build time is high ({state['build_time']} min).",
            "impact": "Expected 30–40% faster builds",
            "confidence": confidence
        }

    return {
        "action": "optimize_resources",
        "reason": "Pipeline is already optimized",
        "impact": "Minor improvements",
        "confidence": confidence
    }