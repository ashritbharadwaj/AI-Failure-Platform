"""
Benchmark evaluation runner.

Evaluates AI-generated incident analysis
against ground-truth incident data.
"""

from generators.synthetic_incidents import (
    generate_incident_scenarios,
)

from schemas.evaluation import (
    EvaluationMode,
    EvaluationResult,
)

from schemas.failure import (
    FailureType,
)

from schemas.telemetry import EventType


def evaluate_root_cause(
    predicted: str,
    ground_truth: str,
) -> bool:

    return (
        predicted.strip().lower()
        ==
        ground_truth.strip().lower()
    )


def classify_failure(
    incident_id: str,
):

    if incident_id == "incident_001":

        return (
            FailureType
            .INCORRECT_CAUSAL_ATTRIBUTION
        )

    if incident_id == "incident_002":

        return (
            FailureType
            .MISSING_CONTEXT
        )

    if incident_id == "incident_003":

        return (
            FailureType
            .TEMPORAL_REASONING_FAILURE
        )

    return FailureType.UNKNOWN


def run_benchmarks():

    scenarios = (
        generate_incident_scenarios()
    )

    evaluation_results = []

    for scenario in scenarios:

        incident = scenario["incident"]

        execution_trace = (
            scenario["execution_trace"]
        )

        model_inference_event = next(
            event
            for event in execution_trace.events
            if event.event_type
            == EventType.MODEL_INFERENCE
        )

        predicted_root_cause = (
            model_inference_event.output_data[
                "predicted_root_cause"
            ]
        )

        ground_truth = (
            incident.ground_truth_root_cause
        )

        evaluation_mode = (
            EvaluationMode.GROUND_TRUTH
        )

        if ground_truth == "unknown":

            evaluation_mode = (
                EvaluationMode.RELIABILITY
            )

            is_correct = None

        else:

            is_correct = evaluate_root_cause(
                predicted=predicted_root_cause,
                ground_truth=ground_truth,
            )

        failure_type = None

        if not is_correct:

            failure_type = classify_failure(
                incident.incident_id
            )

        evaluation_result = (
            EvaluationResult(
                trace_id=execution_trace.trace_id,

                evaluation_mode=evaluation_mode,

                is_correct=is_correct,

                confidence_score=0.82,

                failure_type=failure_type,

                evaluation_notes=(
                    f"Evaluation for "
                    f"{incident.incident_id}"
                ),
            )
        )

        evaluation_results.append(
            evaluation_result
        )

    return evaluation_results

if __name__ == "__main__":

    evaluation_results = run_benchmarks()

    for evaluation_result in evaluation_results:

        print("\n=== EVALUATION RESULT ===")

        print(
            evaluation_result.model_dump_json(
                indent=2
            )
        )