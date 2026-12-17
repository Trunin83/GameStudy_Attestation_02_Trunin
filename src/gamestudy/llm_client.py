
from abc import ABC, abstractmethod

from .schemas import (
    AssessmentRequest,
    AssessmentResponse,
    CriterionAssessment
)


class BaseLLMProvider(ABC):

    @abstractmethod
    def assess(
        self,
        request: AssessmentRequest
    ) -> AssessmentResponse:

        pass


class MockProvider(BaseLLMProvider):

    provider_id = "mock_provider"

    model_id = "mock-v1"

    def assess(
        self,
        request: AssessmentRequest
    ) -> AssessmentResponse:

        assessments = []

        for entity in request.entities:

            for criterion_id in request.criteria:

                assessment = CriterionAssessment(

                    entity_id=entity.entity_id,

                    criterion_id=criterion_id,

                    score=2,

                    justification=(
                        "MOCK TEST ONLY: "
                        "synthetic software test result"
                    )
                )

                assessments.append(assessment)

        return AssessmentResponse(

            request_id=request.request_id,

            provider_id=self.provider_id,

            model_id=self.model_id,

            rubric_version=request.rubric_version,

            is_mock=True,

            assessments=assessments
        )
