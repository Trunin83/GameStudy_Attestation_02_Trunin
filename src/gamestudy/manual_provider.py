
import json

from pydantic import (
    BaseModel,
    ConfigDict,
    Field
)

from .schemas import (
    AssessmentRequest,
    AssessmentResponse,
    CriterionAssessment
)

from .validation import (
    validate_assessment_response
)


class ManualPayload(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        strict=True
    )

    assessments: list[
        CriterionAssessment
    ] = Field(min_length=1)


def import_manual_response(
    request: AssessmentRequest,
    raw_json: str,
    provider_id: str,
    model_id: str = "unknown",
    is_mock: bool = True
) -> AssessmentResponse:

    payload = ManualPayload.model_validate_json(
        raw_json
    )

    response = AssessmentResponse(

        request_id=request.request_id,

        provider_id=provider_id,

        model_id=model_id,

        rubric_version=request.rubric_version,

        is_mock=is_mock,

        assessments=payload.assessments
    )

    checks = validate_assessment_response(

        request=request,

        response=response,

        expected_mock=is_mock
    )

    failed = [
        name
        for name, passed in checks.items()
        if not passed
    ]

    if failed:

        raise ValueError(
            "Response validation failed: "
            + ", ".join(failed)
        )

    return response
