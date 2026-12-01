from pathlib import Path

from collections.abc import Iterable

from .parser import (
    get_entries,
    classify_event,
    EventType,
    LogEntry
)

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
    file_path: str | Path | Iterable[LogEntry]
) -> dict[str, int]:
    counts = [0] * 7

    for entry in get_entries(file_path):
        event = classify_event(entry)
        weekday = entry.timestamp.weekday()

        if event == EventType.RENEWAL_ATTEMPT:
            counts[weekday] += 1

        elif event == EventType.PAYMENT_ERROR:
            counts[weekday] -= 1

    return dict(zip(WEEKDAYS, counts))

def sub_renewal_by_day(
    file_path: str | Path,
    output_path: str | Path = "weekdays.txt"
) -> None:
    counts = count_renewals_by_weekday(file_path)

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        lines = [
            "Количество обновлений подписки по дням недели:"
        ]

        for day, count in counts.items():
            lines.append(f"{day}: {count}")

        output_path.write_text(
            "\n".join(lines),
            encoding="utf-8"
        )