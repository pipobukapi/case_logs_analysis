from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterator
from enum import Enum
from collections.abc import Iterable

class EventType(Enum):
    CHECK_SUBSCRIPTIONS = "check_subscriptions"
    RENEWAL_COUNT = "renewal_count"
    RENEWAL_ATTEMPT = "renewal_attempt"
    PAYMENT_ERROR = "payment_error"
    SUBSCRIPTION_EXPIRED = "subscription_expired"
    PROGRAM_EXIT = "program_exit"
    UNKNOWN = "unknown"

@dataclass(slots=True)
class LogEntry:
    level: str
    timestamp: datetime
    filename: str
    line_number: int
    message: str

def parse_line(line: str) -> LogEntry:
    parts = line.strip().split("|", maxsplit=4)

    return LogEntry(
        level=parts[0].strip(),
        timestamp=datetime.strptime(
            parts[1].strip(),
            "%Y-%m-%d %H:%M:%S,%f"
        ),
        filename=parts[2].split(":", 1)[1].strip(),
        line_number=int(parts[3].split(":", 1)[1]),
        message=parts[4].strip()
    )

def read_logs(file_path: str | Path) -> Iterator[LogEntry]:
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                yield parse_line(line)

def classify_event(entry: LogEntry) -> EventType:
    message = entry.message.lower()

    if "истекающие премиум-пакеты" in message:
        return EventType.CHECK_SUBSCRIPTIONS

    if "количество людей с автопродлением подписки" in message:
        return EventType.RENEWAL_COUNT

    if "обновляем подписку пользователю" in message:
        return EventType.RENEWAL_ATTEMPT

    if entry.level == "ERROR" and "ошибка при списании" in message:
        return EventType.PAYMENT_ERROR

    if "истекает срок подписки" in message:
        return EventType.SUBSCRIPTION_EXPIRED

    if "выход из программы" in message:
        return EventType.PROGRAM_EXIT

    return EventType.UNKNOWN

def get_entries(
    source: str | Path | Iterable[LogEntry]
) -> Iterable[LogEntry]:
    """Возвращает записи из файла или готовой коллекции."""

    if isinstance(source, (str, Path)):
        return read_logs(source)

    return source