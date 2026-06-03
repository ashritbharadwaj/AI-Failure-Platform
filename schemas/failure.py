from enum import Enum

from pydantic import BaseModel


class FailureType(str, Enum):
    HALLUCINATION = "hallucination"

    TEMPORAL_REASONING_FAILURE = "temporal_reasoning_failure"

    RETRIEVAL_BIAS = "retrieval_bias"

    INCORRECT_CAUSAL_ATTRIBUTION = (
        "incorrect_causal_attribution"
    )

    MISSING_CONTEXT = "missing_context"

    UNKNOWN = "unknown"


class FailureRecord(BaseModel):
    trace_id: str

    failure_type: FailureType

    description: str