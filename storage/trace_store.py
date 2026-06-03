"""
Persist execution traces to disk.

This enables:
- replay
- reproducibility
- offline evaluation
- benchmarking
"""

import json
from pathlib import Path

from schemas.trace import ExecutionTrace


OUTPUT_DIR = Path("data/traces")


def store_trace(
    execution_trace: ExecutionTrace,
):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    trace_path = (
        OUTPUT_DIR / f"{execution_trace.trace_id}.json"
    )

    with open(trace_path, "w") as file:

        json.dump(
            execution_trace.model_dump(
                mode="json"
            ),
            file,
            indent=2,
        )

    print(f"\nTrace stored at: {trace_path}")