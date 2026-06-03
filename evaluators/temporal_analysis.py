"""
Analyze temporal ordering of execution traces.

This helps detect:
- execution flow ordering
- timing anomalies
- causal sequencing
"""

from generators.synthetic_incidents import (
    generate_sample_incident,
)


def analyze_temporal_flow():

    result = generate_sample_incident()

    execution_trace = result["execution_trace"]

    sorted_events = sorted(
        execution_trace.events,
        key=lambda event: event.metadata.timestamp,
    )

    print("\n=== TEMPORAL FLOW ANALYSIS ===")

    previous_timestamp = None

    for event in sorted_events:

        timestamp = event.metadata.timestamp

        print(
            f"{timestamp} "
            f"--> "
            f"{event.event_type}"
        )

        if previous_timestamp:

            delta = (
                timestamp - previous_timestamp
            ).total_seconds()

            print(
                f"   Time Delta: {delta:.6f} sec"
            )

        previous_timestamp = timestamp


if __name__ == "__main__":
    analyze_temporal_flow()