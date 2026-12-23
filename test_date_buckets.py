import unittest
from datetime import datetime, timezone, timedelta
from date_buckets import bucket_start, count_events, to_utc


class TestDateBuckets(unittest.TestCase):
    def test_offsets_cross_midnight(self):
        self.assertEqual(count_events(["2026-01-01T01:00:00+05:30",
                                      "2025-12-31T21:00:00Z"], "day"),
                         {"2025-12-31T00:00:00Z": 2})

    def test_week_monday(self):
        self.assertEqual(bucket_start("2026-01-04T23:59:59Z", "week"),
                         datetime(2025, 12, 29, tzinfo=timezone.utc))

    def test_hour(self):
        self.assertEqual(count_events(["2026-03-01T02:49:00Z", "2026-03-01T02:10:59Z"], "hour"),
                         {"2026-03-01T02:00:00Z": 2})

    def test_datetime_input(self):
        dt = datetime(2026, 1, 1, 2, tzinfo=timezone(timedelta(hours=3)))
        self.assertEqual(to_utc(dt), datetime(2025, 12, 31, 23, tzinfo=timezone.utc))

    def test_naive_and_invalid(self):
        with self.assertRaises(ValueError):
            bucket_start("2026-01-01T12:00:00")
        with self.assertRaises(ValueError):
            bucket_start("not a timestamp")
        with self.assertRaises(ValueError):
            count_events([], "month")

    def test_order(self):
        events = ["2026-02-02T00:00:00Z", "2026-02-01T00:00:00Z"]
        self.assertEqual(list(count_events(events)), sorted(count_events(events)))

    def test_empty(self):
        self.assertEqual(count_events([], "hour"), {})


if __name__ == "__main__":
    unittest.main()
