"""
Test evaluation persistence.
"""

from evaluators.benchmark_runner import (
    run_benchmark,
)

from storage.evaluation_store import (
    store_evaluation,
)


if __name__ == "__main__":

    evaluation_result = run_benchmark()

    store_evaluation(evaluation_result)