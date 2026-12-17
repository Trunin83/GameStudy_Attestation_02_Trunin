"""GameStudy GIP v0.1: provenance-aware research records (Pydantic 2)."""
from datetime import datetime
from typing import Literal, Annotated
from pydantic import BaseModel, ConfigDict, Field, model_validator, StrictInt, StringConstraints

NonEmpty = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
GST = Annotated[str, StringConstraints(pattern=r'^GST-\d{6}$')]
AppID = Annotated[StrictInt, Field(gt=0)]
SHA = Annotated[str, StringConstraints(pattern=r'^[a-f0-9]{64}$')]
Mode = Literal['OBS01','OBS02','OBS03']
SOURCE_TYPES = {
    'STEAM_METADATA': 'Снимок структурированных метаданных Steam',
    'OFFICIAL_STORE': 'Официальное описание продукта',
    'OFFICIAL_DOCS': 'Документация, руководство, патчноуты разработчика',
    'COMMUNITY_WIKI': 'Редактируемая сообществом энциклопедия',
    'COMMUNITY_GUIDE': 'Руководство или обзор игрока',
    'GAMEPLAY_RECORD': 'Запись игрового процесса',
    'RESEARCH_PUBLICATION': 'Научная публикация',
    'EMPIRICAL_DATA': 'Первичные экспериментальные данные или телеметрия',
}
SourceType = Literal['STEAM_METADATA','OFFICIAL_STORE','OFFICIAL_DOCS','COMMUNITY_WIKI','COMMUNITY_GUIDE','GAMEPLAY_RECORD','RESEARCH_PUBLICATION','EMPIRICAL_DATA']
Block = Literal['game_concept','gameplay','game_elements','game_mechanics','game_interactions','design_patterns','game_systems','game_dynamics','design_principles','psychological_techniques','psychological_effects','technologies']
BLOCKS = list(Block.__args__)

class Record(BaseModel):
    model_config = ConfigDict(extra='forbid', strict=True, allow_inf_nan=False)

class GameSource(Record):
    source_id: NonEmpty
    app_id: AppID
    source_type: SourceType
    locator: NonEmpty  # URL or project-relative snapshot locator
    title: NonEmpty
    retrieved_at: datetime
    game_version: NonEmpty | None = None
    content_sha256: SHA
    snapshot_path: NonEmpty
    acquisition_method: NonEmpty
    origin_retrieved_at: datetime | None = None

    @model_validator(mode='after')
    def timezones(self):
        for dt in (self.retrieved_at,self.origin_retrieved_at):
            if dt is not None and dt.utcoffset() is None:
                raise ValueError('timestamp must be timezone aware')
        return self

class GameEvidence(Record):
    evidence_id: NonEmpty
    source_id: NonEmpty
    app_id: AppID
    evidence_text: NonEmpty
    locator: NonEmpty
    observation_mode: Mode
    context: NonEmpty
    content_sha256: SHA
    status: Literal['EXTRACTED_UNREVIEWED','REVIEWED'] = 'EXTRACTED_UNREVIEWED'

class GameClaim(Record):
    claim_id: NonEmpty
    app_id: AppID
    block: Block
    statement: NonEmpty
    evidence_ids: Annotated[list[NonEmpty], Field(min_length=1)]
    context: NonEmpty
    status: Literal['PROVISIONAL','REVIEW_REQUIRED'] = 'PROVISIONAL'

class EntityCandidate(Record):
    candidate_id: NonEmpty
    app_id: AppID
    entity_id: GST
    claim_ids: list[NonEmpty]
    evidence_ids: Annotated[list[NonEmpty], Field(min_length=1)]
    retrieval_method: NonEmpty
    context: NonEmpty

class EntityAnnotation(Record):
    annotation_id: NonEmpty
    app_id: AppID
    entity_id: GST
    context: NonEmpty
    claim_type: Literal['AVAILABLE','OBSERVED','DOCUMENTED','MEASURED','TECHNICAL']
    presence: Annotated[StrictInt, Field(ge=0,le=1)] | None
    intensity: Annotated[StrictInt, Field(ge=1,le=3)] | None = None
    observation_mode: Mode
    evidence_ids: list[NonEmpty]
    criterion_decisions: dict[str, Literal['MET','NOT_MET','UNKNOWN']]
    rationale: NonEmpty
    absence_basis: Literal['EXPLICIT_NEGATIVE','COMPLETE_SCOPED_AUDIT'] | None = None
    status: Literal['PROVISIONAL','REVIEW_REQUIRED'] = 'PROVISIONAL'

    @model_validator(mode='after')
    def consistency(self):
        if self.presence is not None and not self.evidence_ids:
            raise ValueError('non-null presence requires evidence')
        if self.presence == 0 and self.absence_basis is None:
            raise ValueError('absence requires scoped basis')
        if self.presence != 0 and self.absence_basis is not None:
            raise ValueError('absence basis only for absence')
        if self.intensity is not None:
            raise ValueError('intensity not calibrated')
        if self.presence == 1 and (not self.criterion_decisions or 'UNKNOWN' in self.criterion_decisions.values() or 'NOT_MET' in self.criterion_decisions.values()):
            raise ValueError('positive annotation requires all supplied criteria met')
        return self

class Identification(Record):
    app_id: AppID
    name: NonEmpty
    app_type: NonEmpty

class Metadata(Record):
    api_name: str | None = None
    short_description: str | None = None
    release_date: str | None = None
    is_free: bool | None = None
    total_positive: int | None = None
    total_negative: int | None = None
    health_tier: str | None = None
    peak_ccu: int | None = None
    avg_daily_peak: float | None = None
    min_daily_peak: int | None = None
    days_observed: int | None = None
    total_days: int | None = None
    coverage_pct: float | None = None
    genres_count: int | None = None
    categories_count: int | None = None
    total_reviews: int | None = None
    positive_review_pct: float | None = None
    description_chars: int | None = None
    description_words: int | None = None
    genre_list: list[str] | None = None
    category_list: list[str] | None = None
    source_ids: Annotated[list[NonEmpty], Field(min_length=1)]

class ClaimBlock(Record):
    status: Literal['NOT_ASSESSED','PROVISIONAL'] = 'NOT_ASSESSED'
    claim_ids: list[NonEmpty] = Field(default_factory=list)
    @model_validator(mode='after')
    def status_consistency(self):
        if (self.status == 'NOT_ASSESSED') != (not self.claim_ids):
            raise ValueError('block status inconsistent with claim references')
        return self

class ResearchMetadata(Record):
    gip_version: Literal['0.1-draft'] = '0.1-draft'
    taxonomy_version: NonEmpty
    codebook_sha256: SHA
    base_dataset_sha256: SHA
    profile_status: Literal['METADATA_ONLY','PROVISIONAL'] = 'METADATA_ONLY'
    target_level: Literal['L1','L2','L3']
    achieved_level: Literal['L1','L2','L3'] | None = None
    run_id: NonEmpty

class GameProfile(Record):
    identification: Identification
    metadata: Metadata
    game_concept: ClaimBlock = Field(default_factory=ClaimBlock)
    gameplay: ClaimBlock = Field(default_factory=ClaimBlock)
    game_elements: ClaimBlock = Field(default_factory=ClaimBlock)
    game_mechanics: ClaimBlock = Field(default_factory=ClaimBlock)
    game_interactions: ClaimBlock = Field(default_factory=ClaimBlock)
    design_patterns: ClaimBlock = Field(default_factory=ClaimBlock)
    game_systems: ClaimBlock = Field(default_factory=ClaimBlock)
    game_dynamics: ClaimBlock = Field(default_factory=ClaimBlock)
    design_principles: ClaimBlock = Field(default_factory=ClaimBlock)
    psychological_techniques: ClaimBlock = Field(default_factory=ClaimBlock)
    psychological_effects: ClaimBlock = Field(default_factory=ClaimBlock)
    technologies: ClaimBlock = Field(default_factory=ClaimBlock)
    evidence: list[NonEmpty] = Field(default_factory=list)
    research_metadata: ResearchMetadata

class ResearchRun(Record):
    run_id: NonEmpty
    created_at: datetime
    app_ids: list[AppID]
    input_sha256: SHA
    codebook_sha256: SHA
    api_requests: Annotated[StrictInt, Field(ge=0)] = 0


def validate_bundle(profile, sources, evidence, claims=(), candidates=(), annotations=(), taxonomy_ids=None, codebook_ids=None):
    """Validate local foreign keys; does not determine truth of claims."""
    app = profile.identification.app_id
    def index(records, key):
        records = list(records)
        result = {getattr(r,key):r for r in records}
        if len(result) != len(records) or any(r.app_id != app for r in records):
            raise ValueError(f'duplicate or foreign app: {key}')
        return result
    s=index(sources,'source_id'); e=index(evidence,'evidence_id'); c=index(claims,'claim_id')
    index(candidates,'candidate_id'); index(annotations,'annotation_id')
    def refs(ids, registry):
        if len(ids)!=len(set(ids)) or not set(ids).issubset(registry):
            raise ValueError('duplicate or unresolved reference')
    refs(profile.metadata.source_ids,s); refs(profile.evidence,e)
    if set(profile.evidence)!=set(e): raise ValueError('profile evidence inventory mismatch')
    for r in e.values(): refs([r.source_id],s)
    for r in c.values(): refs(r.evidence_ids,e)
    for block in BLOCKS:
        ids=getattr(profile,block).claim_ids; refs(ids,c)
        if any(c[i].block!=block for i in ids): raise ValueError('claim block mismatch')
    for r in candidates:
        refs(r.claim_ids,c); refs(r.evidence_ids,e)
        if taxonomy_ids is not None and r.entity_id not in taxonomy_ids: raise ValueError('unknown GST')
    for r in annotations:
        refs(r.evidence_ids,e)
        if codebook_ids is not None and r.entity_id not in codebook_ids: raise ValueError('GST outside operational Codebook')
    if profile.research_metadata.profile_status=='METADATA_ONLY' and (c or candidates or annotations or profile.research_metadata.achieved_level is not None):
        raise ValueError('metadata-only profile cannot contain interpreted results or achieved level')
    return True
