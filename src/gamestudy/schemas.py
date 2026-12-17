
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    StrictInt,
    field_validator,
    model_validator
)


CriterionID = Literal[
    "R01", "R02", "R03",
    "R04", "R05", "R06"
]


class StrictSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        strict=True
    )


class EntityInput(StrictSchema):

    entity_id: str = Field(
        pattern=r"^GST-\d{6}$"
    )

    display_code: str

    class_id: str

    name_ru: str

    definition_short: str = Field(
        min_length=1
    )


class CriterionAssessment(StrictSchema):

    entity_id: str = Field(
        pattern=r"^GST-\d{6}$"
    )

    criterion_id: CriterionID

    score: StrictInt | None = Field(
        ge=0,
        le=4
    )

    justification: str = Field(
        min_length=1
    )

    @field_validator("justification")
    @classmethod
    def validate_justification(cls, value):

        if not value.strip():

            raise ValueError(
                "Justification must not be empty"
            )

        return value


class AssessmentRequest(StrictSchema):

    request_id: str

    rubric_version: str

    observation_mode: Literal[
        "OBS01", "OBS02", "OBS03"
    ]

    entities: list[EntityInput] = Field(
        min_length=1
    )

    criteria: list[CriterionID] = Field(
        min_length=1
    )

    @model_validator(mode="after")
    def validate_unique_inputs(self):

        ids = [
            entity.entity_id
            for entity in self.entities
        ]

        if len(ids) != len(set(ids)):

            raise ValueError(
                "Duplicate entity IDs"
            )

        if len(self.criteria) != len(
            set(self.criteria)
        ):

            raise ValueError(
                "Duplicate criteria"
            )

        return self


class AssessmentResponse(StrictSchema):

    request_id: str

    provider_id: str

    model_id: str

    rubric_version: str

    is_mock: bool

    assessments: list[
        CriterionAssessment
    ] = Field(min_length=1)
