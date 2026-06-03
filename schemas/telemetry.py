from datetime import datetime
from enum import Enum
from typing import Any

from pydantic import BaseModel


class EventType(str, Enum):
    MODEL_INFERENCE = "model_inference"
    RETRIEVAL = "retrieval"
    TOOL_CALL = "tool_call"
    EVALUATION = "evaluation"
    FAILURE = "failure"


class TraceMetadata(BaseModel):
    trace_id: str
    timestamp: datetime


class TelemetryEvent(BaseModel):
    metadata: TraceMetadata

    event_type: EventType

    event_id: str

    parent_event_id: str | None = None

    model_name: str

    input_data: dict[str, Any]

    retrieved_context: list[str] = []

    output_data: dict[str, Any]

    latency_ms: int