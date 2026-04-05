# api/schemas.py

from pydantic import BaseModel, Field
from typing import List, Dict, Any


class ActionRequest(BaseModel):
    action: str = Field(..., example="enable_caching")


class StateResponse(BaseModel):
    build_time: float
    success_rate: float
    cache_enabled: bool
    parallel_jobs: int
    failed_steps: List[str]


class StepResponse(BaseModel):
    state: StateResponse
    reward: float
    done: bool


class SimulationResponse(BaseModel):
    predicted_state: Dict[str, Any]
    predicted_reward: float


class MetricsResponse(BaseModel):
    build_time: float
    success_rate: float


class HistoryItem(BaseModel):
    action: str
    state: Dict[str, Any]
    reward: float


class AutoRunResponse(BaseModel):
    summary: Dict[str, Any]
    actions_taken: List[Dict[str, Any]]
    score: Dict[str, Any]
    confidence_score: float
    total_steps: int