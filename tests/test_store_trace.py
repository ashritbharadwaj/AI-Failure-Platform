"""
Test execution trace persistence.
"""

from storage.trace_store import store_trace

from generators.synthetic_incidents import (
    generate_sample_incident,
)


if __name__ == "__main__":

    result = generate_sample_incident()

    execution_trace = result["execution_trace"]

    store_trace(execution_trace)