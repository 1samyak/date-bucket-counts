# Date bucket counts

Offset-qualified timestamps that appear to belong to the same local date may cross a UTC boundary. Use this small library when you need repeatable event counts grouped by a common UTC hour, day or week.

```python
from date_buckets import count_events

events = ["2026-01-01T01:15:00+05:30", "2025-12-31T20:10:00Z"]
print(count_events(events, "hour"))
```

```text
{'2025-12-31T19:00:00Z': 1, '2025-12-31T20:00:00Z': 1}
```

Inputs may be aware datetime objects or ISO strings with explicit offsets. Invalid or naive dates are rejected instead of guessing a timezone. Buckets have half-open UTC boundaries: hourly starts are on the hour, daily starts at midnight and weekly starts at Monday midnight. Results include observed buckets only, with chronologically sorted ISO Z timestamps.

Counting is a streaming pass followed by sorting b distinct buckets (O(n + b log b)). DST-local reports, month buckets, zero-fill and broader timestamp formats are outside scope.

Python 3.10+, standard library. `python -m unittest -v`. MIT.
