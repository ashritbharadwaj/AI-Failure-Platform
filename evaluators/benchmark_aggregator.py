"""
Aggregate benchmark evaluation metrics.

This enables:
- reliability tracking
- failure analytics
- benchmark summaries
"""

from collections import Counter

from storage.load_evaluations import (
    load_evaluations,
)


def aggregate_benchmarks():

    evaluations = load_evaluations()

    total = len(evaluations)

    if total == 0:

        print("\nNo evaluations found.")

        return

    correct = sum(
        1
        for evaluation in evaluations
        if evaluation.is_correct
    )

    accuracy = correct / total

    failure_counter = Counter(
        str(evaluation.failure_type)
        for evaluation in evaluations
        if evaluation.failure_type
    )

    print("\n=== BENCHMARK SUMMARY ===")

    print(f"Total Evaluations : {total}")

    print(f"Accuracy          : {accuracy:.2%}")

    print("\nFailure Distribution:")

    for failure, count in failure_counter.items():

        print(f"- {failure}: {count}")


if __name__ == "__main__":

    aggregate_benchmarks()