from pathlib import Path

from collections.abc import Iterable

from .parser import (
    get_entries,
    classify_event,
    EventType,
    LogEntry
)
def count_success_and_failure(
    file_path: str | Path | Iterable[LogEntry]
) -> tuple[int, int]:
    attempts = 0
    failures = 0

    for entry in get_entries(file_path):
        event = classify_event(entry)

        if event == EventType.RENEWAL_ATTEMPT:
            attempts += 1

        elif event == EventType.PAYMENT_ERROR:
            failures += 1

    successes = attempts - failures

    return successes, failures