
from uuid import uuid4

from .schemas import (
    EntityInput,
    AssessmentRequest
)


def build_assessment_batches(
    entity_records: list[dict],
    criteria: list[str],
    rubric_version: str,
    observation_mode: str,
    batch_size: int = 5
) -> list[AssessmentRequest]:

    if type(batch_size) is not int or batch_size < 1:

        raise ValueError(
            "Batch size must be a positive integer"
        )

    entities = [

        EntityInput(**record)

        for record in entity_records
    ]

    entity_ids = [
        entity.entity_id
        for entity in entities
    ]

    if len(entity_ids) != len(set(entity_ids)):

        raise ValueError(
            "Duplicate source entity IDs"
        )

    batches = []

    for start in range(
        0,
        len(entities),
        batch_size
    ):

        batch_entities = entities[
            start:start + batch_size
        ]

        request = AssessmentRequest(

            request_id=str(uuid4()),

            rubric_version=rubric_version,

            observation_mode=observation_mode,

            entities=batch_entities,

            criteria=criteria
        )

        batches.append(request)

    return batches
