"""
Persist evaluation results to disk.

This enables:
- benchmark history
- model comparisons
- offline analytics
- reliability tracking
"""

import json
from pathlib import Path

from schemas.evaluation import (
    EvaluationResult,
)


OUTPUT_DIR = Path("data/evaluations")


def store_evaluation(
    evaluation_result: EvaluationResult,
):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    evaluation_path = (
        OUTPUT_DIR
        /
        f"{evaluation_result.trace_id}.json"
    )

    with open(evaluation_path, "w") as file:

        json.dump(
            evaluation_result.model_dump(
                mode="json"
            ),
            file,
            indent=2,
        )

    print(
        f"\nEvaluation stored at: "
        f"{evaluation_path}"
    )