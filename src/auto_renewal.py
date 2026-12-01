from datetime import date
from pathlib import Path

from .parser import read_logs, classify_event, EventType

import heapq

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

def cumulative_median(values: list[int]) -> list[float]:
    lower: list[int] = []
    upper: list[int] = []
    result: list[float] = []

    for value in values:
        if not lower or value <= -lower[0]:
            heapq.heappush(lower, -value)
        else:
            heapq.heappush(upper, value)

        if len(lower) > len(upper) + 1:
            heapq.heappush(
                upper, -heapq.heappop(lower)
            )

        elif len(upper) > len(lower):
            heapq.heappush(
                lower, -heapq.heappop(upper)
            )

        if len(lower) == len(upper):
            median = (-lower[0] + upper[0]) / 2
        else:
            median = float(-lower[0])

        result.append(median)

    return result