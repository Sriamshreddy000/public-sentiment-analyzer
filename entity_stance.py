import config
from nli_model import classify

KINDS = ("support", "oppose", "neutral")


def _labels(entity: str):
    return [
        f"supports {entity}",
        f"opposes {entity}",
        f"is neutral or unclear about {entity}",
    ]


def stance_to_entity_batch(texts: list[str], entity: str):
    """Returns [('support'|'oppose'|'neutral', score), ...] for each text."""
    return [(KINDS[i], score) for i, score in classify(texts, _labels(entity))]


def stance_to_entity(text: str, entity: str):
    """
    Returns: ('support'|'oppose'|'neutral', score)
    """
    return stance_to_entity_batch([text], entity)[0]


def combine_two_entities(entity_a, stance_a, score_a, entity_b, stance_b, score_b,
                         thresh=None):
    """The most confident pro/anti call toward either entity wins.
    Calls below `thresh` don't count, so unsure comments end up neutral."""
    thresh = config.MIN_CONFIDENCE if thresh is None else thresh
    calls = [
        (score, f"{'pro' if stance == 'support' else 'anti'}-{entity}")
        for entity, stance, score in ((entity_a, stance_a, score_a), (entity_b, stance_b, score_b))
        if stance in ("support", "oppose") and score >= thresh
    ]
    if calls:
        score, label = max(calls)
        return label, score
    return "neutral", max(score_a, score_b)
