"""GDP structured output contract (1.1)."""
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

Tool = Literal['paper','cards','board','messenger']
class StrictModel(BaseModel):
    model_config = ConfigDict(extra='forbid')
class GameMechanic(StrictModel):
    mechanic_id: str
    name: str
    design_type: Literal['ADAPTATION','COMBINATION','EXPERIMENTAL']
    entity_ids: list[str] = Field(min_length=1)
    topic_ids: list[str] = Field(min_length=1)
    educational_goal: str
    description: str
    rules: list[str] = Field(min_length=2)
    result_conditions: str
    feedback: str
    materials: list[str]
    limitations: list[str]
class TopicIntegration(StrictModel):
    topic_id: str
    educational_application: str
    mechanic_ids: list[str] = Field(min_length=1)
class GameResearchReference(StrictModel):
    app_id: int
    game_name: str
    entity_id: str
    evidence_ids: list[str] = Field(min_length=1)
    mechanic_ids: list[str] = Field(min_length=1)
    educational_transfer: str
class GamificationDesignPlan(StrictModel):
    schema_version: Literal['1.1']
    profile_id: str
    discipline: str
    concept_name: str
    concept_description: str
    educational_profile: str
    goals: list[str] = Field(min_length=1)
    expected_learning_outcomes: list[str]
    primary_genre_id: str
    secondary_genre_ids: list[str]
    genre_justification: str
    setting: str
    narrative: str
    player_roles: list[str]
    organization: str
    depth: int = Field(ge=1,le=5)
    competition: int = Field(ge=0,le=4)
    mechanics: list[GameMechanic] = Field(min_length=4,max_length=12)
    game_loop: list[str] = Field(min_length=3)
    progression: list[str]
    topic_integration: list[TopicIntegration]
    required_tools: list[Tool]
    implementation_plan: list[str]
    academic_assessment: str
    game_assessment: str
    separate_academic_assessment: Literal[True]
    teacher_workload: str
    risks: list[str]
    evaluation_indicators: list[str]
    game_research_references: list[GameResearchReference]
    research_justification: str
    limitations: list[str]
    validation_status: Literal['PENDING_HUMAN_REVIEW']
