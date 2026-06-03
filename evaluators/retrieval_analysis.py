"""
Analyze retrieval quality inside execution traces.

This helps detect:
- retrieval bias
- misleading context
- incomplete evidence
"""

from generators.synthetic_incidents import (
    generate_sample_incident,
)

from schemas.telemetry import EventType


def analyze_retrieval_quality():

    result = generate_sample_incident()

    execution_trace = result["execution_trace"]

    retrieval_events = [
        event
        for event in execution_trace.events
        if event.event_type == EventType.RETRIEVAL
    ]

    print("\n=== RETRIEVAL ANALYSIS ===")

    for retrieval_event in retrieval_events:

        retrieved_context = (
            retrieval_event.retrieved_context
        )

        print(
            f"\nRetrieved Documents: "
            f"{len(retrieved_context)}"
        )

        for document in retrieved_context:

            print(f"- {document}")

        if any(
            "cache" in document.lower()
            for document in retrieved_context
        ):

            print(
                "\nPotential Retrieval Bias Detected:"
            )

            print(
                "Retrieved cache-related incidents "
                "may have influenced model reasoning."
            )


if __name__ == "__main__":
    analyze_retrieval_quality()