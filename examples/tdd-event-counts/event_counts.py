from collections import Counter
from collections.abc import Iterable, Mapping


def count_events_by_kind(events: Iterable[Mapping[str, str]]) -> dict[str, int]:
    """Count events by kind, using the first record for each event ID."""
    counts: Counter[str] = Counter()
    seen_ids: set[str] = set()
    for event in events:
        event_id = event["event_id"]
        if event_id not in seen_ids:
            seen_ids.add(event_id)
            counts[event["kind"]] += 1
    return dict(counts)
