from datetime import datetime

from schemas.telemetry import (
    EventType,
    TelemetryEvent,
    TraceMetadata,
)


event = TelemetryEvent(
    metadata=TraceMetadata(
        trace_id="trace_001",
        timestamp=datetime.now(),
    ),

    event_type=EventType.MODEL_INFERENCE,

    event_id="event_002",

    parent_event_id="event_001",

    model_name="gpt-4",

    input_data={
        "logs": [
            "10:01 DB latency spike",
            "10:03 Cache restart",
        ]
    },

    retrieved_context=[
        "Previous cache outage incident"
    ],

    output_data={
        "root_cause": "cache failure",
        "confidence": 0.62,
    },

    latency_ms=1820,
)

print(event.model_dump_json(indent=2))