from typing import Literal, Annotated
from pydantic import BaseModel, ConfigDict, Field, model_validator

NonEmpty = Annotated[str, Field(min_length=1, pattern=r'\S')]
GST = Annotated[str, Field(pattern=r'^GST-\d{6}$')]
ClassID = Literal['GE','GM','GI','GD','GS','DY','DP','PT','PE','TS']
Mode = Literal['OBS01','OBS02','OBS03']

class StrictModel(BaseModel):
    model_config = ConfigDict(extra='forbid', strict=True)

class EntityCard(StrictModel):
    entity_id: GST
    class_id: ClassID
    definition_short: NonEmpty
    operational_definition: NonEmpty
    inclusion: list[NonEmpty] = Field(min_length=2)
    exclusions: list[NonEmpty] = Field(min_length=1)
    indicators: list[NonEmpty] = Field(min_length=2)
    observation_modes: list[Mode] = Field(min_length=1)
    evidence_requirement: NonEmpty
    absence_rule: NonEmpty
    measurement: NonEmpty
    positive_example: NonEmpty
    negative_example: NonEmpty
    boundary: NonEmpty
    status: Literal['DRAFT_UNVALIDATED'] = 'DRAFT_UNVALIDATED'
    version: Literal['0.1-draft'] = '0.1-draft'

class Annotation(StrictModel):
    app_id: int = Field(gt=0)
    entity_id: GST
    context: NonEmpty
    presence: Literal[0,1] | None
    intensity: Literal[1,2,3] | None = None
    confidence: float | None = Field(default=None,ge=0,le=1)
    observation_mode: Mode
    evidence_ids: list[NonEmpty]
    rationale: NonEmpty
    status: Literal['PROVISIONAL','REVIEW_REQUIRED'] = 'PROVISIONAL'
    @model_validator(mode='after')
    def check_evidence(self):
        if self.presence is not None and not self.evidence_ids:
            raise ValueError('Confirmed presence/absence requires evidence')
        if self.presence != 1 and self.intensity is not None:
            raise ValueError('Intensity requires confirmed presence')
        return self
