"""
Structured evaluation results for AI execution traces.

Supports:
- deterministic evaluation
- probabilistic evaluation
- uncertainty-aware scoring
"""

from enum import Enum

from pydantic import BaseModel

from schemas.failure import FailureType


class EvaluationMode(str, Enum):
    GROUND_TRUTH = "ground_truth"

    RELIABILITY = "reliability"


class EvaluationResult(BaseModel):

    trace_id: str

    evaluation_mode: EvaluationMode

    is_correct: bool | None = None

    confidence_score: float

    failure_type: FailureType | None = None

    evaluation_notes: str