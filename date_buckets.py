"""UTC event bucketing for aware datetimes and ISO-8601 strings."""
from collections import Counter
from datetime import datetime, timezone, timedelta


def to_utc(value):
    """Convert an aware datetime or ISO-format string with offset to UTC."""
    if isinstance(value, str):
        text = value.strip()
        if text.endswith("Z"):
            text = text[:-1] + "+00:00"
        value = datetime.fromisoformat(text)
    if not isinstance(value, datetime):
        raise TypeError("timestamp must be a datetime or ISO-format string")
    if value.utcoffset() is None:
        raise ValueError("timestamp must include an explicit UTC offset")
    return value.astimezone(timezone.utc)


def bucket_start(value, unit="day"):
    """Return the UTC datetime at the beginning of the requested bucket."""
    if unit not in ("hour", "day", "week"):
        raise ValueError("unit must be hour, day, or week")
    utc = to_utc(value)
    if unit == "hour":
        return utc.replace(minute=0, second=0, microsecond=0)
    start = utc.replace(hour=0, minute=0, second=0, microsecond=0)
    if unit == "week":
        start -= timedelta(days=start.weekday())
    return start


def count_events(timestamps, unit="day"):
    """Count events per observed bucket; return chronologically sorted ISO Z keys."""
    if unit not in ("hour", "day", "week"):
        raise ValueError("unit must be hour, day, or week")
    counts = Counter(bucket_start(t, unit) for t in timestamps)
    return {dt.isoformat().replace("+00:00", "Z"): counts[dt] for dt in sorted(counts)}
