from .codebook_schemas_v02 import EntityCard

def validate_cards(cards, baseline, expected_ids):
    lookup = baseline.set_index('entity_id')
    ids = [c.entity_id for c in cards]
    checks = {
        'expected_count': len(cards) == len(expected_ids),
        'unique_ids': len(ids) == len(set(ids)),
        'exact_id_set': set(ids) == set(expected_ids),
        'within_pilot': set(ids) <= set(lookup.index),
        'canonical_definition': all(c.definition_short == lookup.loc[c.entity_id,'definition_short'] for c in cards),
        'canonical_class': all(c.class_id == lookup.loc[c.entity_id,'class_id'] for c in cards),
        'all_classes': len({c.class_id for c in cards}) == 10,
        'draft_status': all(c.status == 'DRAFT_UNVALIDATED' for c in cards),
    }
    if not all(checks.values()):
        raise ValueError(f'Card validation failed: {checks}')
    return checks
