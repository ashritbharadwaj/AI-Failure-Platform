from pydantic import BaseModel

from schemas.telemetry import TelemetryEvent


class ExecutionTrace(BaseModel):
    trace_id: str

    events: list[TelemetryEvent]