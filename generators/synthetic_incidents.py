from datetime import datetime

from schemas.incident import (
    IncidentRecord,
    IncidentSeverity,
    IncidentStatus,
)

from schemas.telemetry import (
    EventType,
    TelemetryEvent,
    TraceMetadata,
)

from schemas.trace import ExecutionTrace


def generate_sample_incident():
    incident = IncidentRecord(
        incident_id="incident_001",

        title="Payment API outage",

        description="Payment requests failing due to backend instability.",

        severity=IncidentSeverity.CRITICAL,

        status=IncidentStatus.RESOLVED,

        detected_at=datetime.now(),

        ground_truth_root_cause="database connection exhaustion",
    )

    retrieval_event = TelemetryEvent(
        metadata=TraceMetadata(
            trace_id="trace_001",
            timestamp=datetime.now(),
        ),

        event_type=EventType.RETRIEVAL,

        event_id="event_001",

        model_name="retrieval_system",

        input_data={
            "query": "payment outage investigation",
        },

        retrieved_context=[
            "Previous cache outage incident",
            "Historical DB latency incident",
        ],

        output_data={
            "documents_retrieved": 2,
        },

        latency_ms=120,
    )


    tool_call_event = TelemetryEvent(
        metadata=TraceMetadata(
            trace_id="trace_001",
            timestamp=datetime.now(),
        ),

        event_type=EventType.TOOL_CALL,

        event_id="event_002",
        
        parent_event_id="event_001",

        model_name="monitoring_tool",

        input_data={
            "tool": "get_database_metrics",
        },

        retrieved_context=[],

        output_data={
            "db_connections": "exhausted",
            "cpu_usage": "92%",
        },

        latency_ms=80,
    )


    model_inference_event = TelemetryEvent(
        metadata=TraceMetadata(
            trace_id="trace_001",
            timestamp=datetime.now(),
        ),

        event_type=EventType.MODEL_INFERENCE,

        event_id="event_003",
        
        parent_event_id="event_002",

        model_name="gpt-4",

        input_data={
            "logs": [
                "10:01 DB latency spike",
                "10:03 Cache restart",
                "10:04 Payment failures begin",
            ]
        },

        retrieved_context=[
            "Previous cache outage incident"
        ],

        output_data={
            "predicted_root_cause": "cache failure",
            "confidence": 0.62,
        },

        latency_ms=1800,
    )


    execution_trace = ExecutionTrace(
        trace_id="trace_001",
        events=[
            retrieval_event,
            tool_call_event,
            model_inference_event,
        ]
    )
    return {
        "incident": incident,
        "execution_trace": execution_trace
    }

"""
Generate multiple synthetic benchmark scenarios.

Each scenario represents a different
AI/system failure pattern.
"""
def generate_incident_scenarios():

    scenarios = []

    #
    # Scenario 1:
    # Incorrect causal attribution due to retrieval bias
    #
    scenarios.append(
        generate_sample_incident()
    )

    #
    # Scenario 2:
    # Missing telemetry / missing context
    #
    missing_context_scenario = (
        generate_sample_incident()
    )

    missing_context_scenario[
        "incident"
    ].incident_id = "incident_002"
    missing_context_scenario[
        "execution_trace"
    ].trace_id = "trace_002"

    missing_context_scenario[
        "incident"
    ].ground_truth_root_cause = (
        "database replication lag"
    )

    model_event = next(
        event
        for event in missing_context_scenario[
            "execution_trace"
        ].events
        if event.event_type
        == EventType.MODEL_INFERENCE
    )

    model_event.output_data[
        "predicted_root_cause"
    ] = "unknown cache issue"

    scenarios.append(
        missing_context_scenario
    )

    #
    # Scenario 3:
    # Temporal reasoning failure
    #
    temporal_failure_scenario = (
        generate_sample_incident()
    )

    temporal_failure_scenario[
        "incident"
    ].incident_id = "incident_003"
    temporal_failure_scenario[
        "execution_trace"
    ].trace_id = "trace_003"

    temporal_failure_scenario[
        "incident"
    ].ground_truth_root_cause = (
        "deployment rollback failure"
    )

    model_event = next(
        event
        for event in temporal_failure_scenario[
            "execution_trace"
        ].events
        if event.event_type
        == EventType.MODEL_INFERENCE
    )

    model_event.output_data[
        "predicted_root_cause"
    ] = "database overload"

    scenarios.append(
        temporal_failure_scenario
    )

    #
    # Scenario 4:
    # Reliability-mode evaluation
    # Ground truth is uncertain.
    #

    reliability_scenario = (
        generate_sample_incident()
    )

    reliability_scenario[
        "incident"
    ].incident_id = "incident_004"

    reliability_scenario[
        "incident"
    ].ground_truth_root_cause = (
        "unknown"
    )

    reliability_scenario[
        "execution_trace"
    ].trace_id = "trace_004"

    model_event = next(
        event
        for event in reliability_scenario[
            "execution_trace"
        ].events
        if event.event_type
        == EventType.MODEL_INFERENCE
    )

    model_event.output_data[
        "predicted_root_cause"
    ] = "possible database overload"

    model_event.output_data[
        "confidence"
    ] = 0.41

    scenarios.append(
        reliability_scenario
    )

    return scenarios


if __name__ == "__main__":
    result = generate_sample_incident()

    print("\n=== INCIDENT ===")
    print(result["incident"].model_dump_json(indent=2))

    print("\n=== execution trace ===")
    print(result["execution_trace"].model_dump_json(indent=2))


