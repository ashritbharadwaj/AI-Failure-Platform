"""
Replay execution traces event-by-event.

This helps make AI workflows:
- observable
- reproducible
- debuggable
"""

from generators.synthetic_incidents import (
    generate_sample_incident,
)


def replay_trace():

    result = generate_sample_incident()

    execution_trace = result["execution_trace"]

    print("\n=== TRACE REPLAY START ===")

    for index, event in enumerate(
        execution_trace.events,
        start=1,
    ):

        print(f"\nEvent #{index}")

        print(f"Event Type : {event.event_type}")

        print(f"Model      : {event.model_name}")

        print(f"Timestamp  : {event.metadata.timestamp}")

        print(f"Input Data : {event.input_data}")

        print(f"Output Data: {event.output_data}")

        print(f"Latency(ms): {event.latency_ms}")

    print("\n=== TRACE REPLAY END ===")


if __name__ == "__main__":
    replay_trace()