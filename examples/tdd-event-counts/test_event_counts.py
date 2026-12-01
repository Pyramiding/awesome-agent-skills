from unittest import TestCase

from event_counts import count_events_by_kind


class EventCountsTests(TestCase):
    def test_counts_distinct_events_by_kind(self):
        events = [
            {"event_id": "evt-1", "kind": "opened"},
            {"event_id": "evt-2", "kind": "closed"},
            {"event_id": "evt-3", "kind": "opened"},
        ]

        self.assertEqual(count_events_by_kind(events), {"opened": 2, "closed": 1})

    def test_keeps_first_record_for_a_replayed_event(self):
        events = [
            {"event_id": "evt-1", "kind": "opened"},
            {"event_id": "evt-1", "kind": "closed"},
            {"event_id": "evt-2", "kind": "closed"},
        ]

        self.assertEqual(count_events_by_kind(events), {"opened": 1, "closed": 1})
