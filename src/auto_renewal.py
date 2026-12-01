from datetime import date
from pathlib import Path

from .parser import read_logs, classify_event, EventType

def extract_daily_counts(
    file_path: str | Path
) -> dict[date, int]:
    daily_counts: dict[date, int] = {}

    for entry in read_logs(file_path):
        if classify_event(entry) != EventType.RENEWAL_COUNT:
            continue

        day = entry.timestamp.date()
        count = int(entry.message.rsplit(":", 1)[1].strip())

        daily_counts[day] = max(
            daily_counts.get(day, 0),
            count
        )

    return dict(sorted(daily_counts.items()))

def cumulative_mean(values: list[int]) -> list[float]:
    result: list[float] = []
    total = 0

    for index, value in enumerate(values, start=1):
        total += value
        result.append(total / index)

    return result