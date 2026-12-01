from datetime import date
from pathlib import Path

from collections.abc import Iterable

from .parser import (
    get_entries,
    classify_event,
    EventType,
    LogEntry
)

import heapq

def extract_daily_counts(
    file_path: str | Path | Iterable[LogEntry]
) -> dict[date, int]:
    daily_counts: dict[date, int] = {}

    for entry in get_entries(file_path):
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

def auto_renewal_sub(
    log_file_path: str | Path,
    output_path: str | Path = "auto_renewal_sub.txt"
) -> None:
    daily_counts = extract_daily_counts(log_file_path)
    values = list(daily_counts.values())

    mean_values = cumulative_mean(values)
    median_values = cumulative_median(values)

    mean_values = [round(value, 2) for value in mean_values]

    median_values = [int(value) for value in median_values]

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        file.write(f"Среднее: {mean_values}\n")
        file.write(f"Медиана: {median_values}")