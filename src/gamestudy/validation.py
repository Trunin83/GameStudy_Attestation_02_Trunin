
from .schemas import (
    AssessmentRequest,
    AssessmentResponse
)


def validate_assessment_response(
    request: AssessmentRequest,
    response: AssessmentResponse,
    expected_mock: bool = False
):

    expected_keys = {

        (entity.entity_id, criterion_id)

        for entity in request.entities

        for criterion_id in request.criteria
    }

    actual_keys = [

        (record.entity_id, record.criterion_id)

        for record in response.assessments
    ]

    checks = {

        "request_id_matches": (
            request.request_id
            == response.request_id
        ),

        "rubric_version_matches": (
            request.rubric_version
            == response.rubric_version
        ),

        "expected_record_count": (
            len(actual_keys)
            == len(expected_keys)
        ),

        "unique_assessment_keys": (
            len(actual_keys)
            == len(set(actual_keys))
        ),

        "all_expected_keys_present": (
            expected_keys
            == set(actual_keys)
        ),

        "mock_status_matches": (
            response.is_mock == expected_mock
        ),

        "provider_mode_consistent": (
            (response.provider_id == "mock_provider")
            == response.is_mock
        )
    }

    return checks
