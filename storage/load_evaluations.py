"""
Load stored evaluation results.

This enables:
- historical benchmark analysis
- trend tracking
- reliability comparison
"""

import json
from pathlib import Path

from schemas.evaluation import (
    EvaluationResult,
)


EVALUATION_DIR = Path("data/evaluations")


def load_evaluations():

    evaluations = []

    if not EVALUATION_DIR.exists():

        return evaluations

    for file_path in EVALUATION_DIR.glob("*.json"):

        with open(file_path, "r") as file:

            data = json.load(file)

            evaluations.append(
                EvaluationResult(**data)
            )

    return evaluations


if __name__ == "__main__":

    evaluations = load_evaluations()

    print("\n=== LOADED EVALUATIONS ===")

    for evaluation in evaluations:

        print(
            evaluation.model_dump_json(
                indent=2
            )
        )