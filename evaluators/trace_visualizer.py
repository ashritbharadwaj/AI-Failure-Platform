"""
Visualize execution trace relationships.

This helps inspect:
- event sequencing
- parent-child chains
- workflow structure
"""

from generators.synthetic_incidents import (
    generate_sample_incident,
)


def visualize_trace():

    result = generate_sample_incident()

    execution_trace = result["execution_trace"]

    print("\n=== TRACE GRAPH ===")

    for event in execution_trace.events:

        parent = (
            event.parent_event_id
            if event.parent_event_id
            else "ROOT"
        )

        print(
            f"{parent}"
            f" --> "
            f"{event.event_id}"
            f" ({event.event_type})"
        )


if __name__ == "__main__":
    visualize_trace()