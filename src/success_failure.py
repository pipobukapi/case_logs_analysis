from pathlib import Path

from .parser import read_logs, classify_event, EventType

def count_success_and_failure(
    file_path: str | Path
) -> tuple[int, int]:
    attempts = 0
    failures = 0

    for entry in read_logs(file_path):
        event = classify_event(entry)

        if event == EventType.RENEWAL_ATTEMPT:
            attempts += 1

        elif event == EventType.PAYMENT_ERROR:
            failures += 1

    successes = attempts - failures

    return successes, failures