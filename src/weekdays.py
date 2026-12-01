from pathlib import Path

from .parser import read_logs, classify_event, EventType

WEEKDAYS = (
    "Понедельник",
    "Вторник",
    "Среда",
    "Четверг",
    "Пятница",
    "Суббота",
    "Воскресенье"
)


def count_renewals_by_weekday(
    file_path: str | Path
) -> dict[str, int]:
    counts = [0] * 7

    for entry in read_logs(file_path):
        event = classify_event(entry)
        weekday = entry.timestamp.weekday()

        if event == EventType.RENEWAL_ATTEMPT:
            counts[weekday] += 1

        elif event == EventType.PAYMENT_ERROR:
            counts[weekday] -= 1

    return dict(zip(WEEKDAYS, counts))