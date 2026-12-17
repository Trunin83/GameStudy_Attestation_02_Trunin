
import json

from .schemas import (
    AssessmentRequest,
    CriterionAssessment
)


def build_priority_messages(
    request: AssessmentRequest,
    criteria_records: list[dict],
    rubric_records: list[dict],
    system_prompt: str
) -> list[dict]:

    requested_criteria = set(request.criteria)

    criteria = [
        {
            "criterion_id": row["criterion_id"],
            "name_ru": row["name_ru"],
            "description": row["description"]
        }
        for row in criteria_records
        if row["criterion_id"] in requested_criteria
    ]

    rubrics = [
        {
            "criterion_id": row["criterion_id"],
            "score": row["score"],
            "assessment_rule": row["assessment_rule"]
        }
        for row in rubric_records
        if row["criterion_id"] in requested_criteria
        and row["rubric_version"] == request.rubric_version
    ]

    criterion_ids = [
        row["criterion_id"]
        for row in criteria
    ]

    if (
        set(criterion_ids) != requested_criteria
        or len(criterion_ids) != len(requested_criteria)
    ):

        raise ValueError(
            "Incomplete or duplicate criteria"
        )

    expected_rubric_keys = {
        (criterion_id, score)
        for criterion_id in requested_criteria
        for score in range(5)
    }

    actual_rubric_keys = [
        (row["criterion_id"], row["score"])
        for row in rubrics
    ]

    if (
        set(actual_rubric_keys) != expected_rubric_keys
        or len(actual_rubric_keys)
        != len(expected_rubric_keys)
    ):

        raise ValueError(
            "Incomplete or duplicate rubrics"
        )

    payload = {

        "request": request.model_dump(
            mode="json"
        ),

        "criteria_definitions": criteria,

        "assessment_rubrics": rubrics,

        "response_schema": {

            "type": "object",

            "additionalProperties": False,

            "required": ["assessments"],

            "properties": {

                "assessments": {

                    "type": "array",

                    "items":
                        CriterionAssessment
                        .model_json_schema()
                }
            }
        }
    }

    return [

        {
            "role": "system",
            "content": system_prompt
        },

        {
            "role": "user",
            "content": json.dumps(
                payload,
                ensure_ascii=False,
                indent=2
            )
        }
    ]
