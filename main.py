from pathlib import Path
from collections import Counter

from src.parser import read_logs, classify_event, EventType
from src.success_failure import count_success_and_failure

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "data" / "auto_purchase.log"

def main():
    if not LOG_FILE.is_file():
        raise FileNotFoundError(f"Файл не найден: {LOG_FILE}")

    events = Counter()

    for entry in read_logs(LOG_FILE):
        event = classify_event(entry)
        events[event] += 1

    print(f"Всего событий: {sum(events.values())}")

    for event in EventType:
        print(f"{event.name}: {events[event]}")

    successes, failures = count_success_and_failure(LOG_FILE)

    print("\nСтатистика продлений:")
    print(f"Успешные: {successes}")
    print(f"Неуспешные: {failures}")
    print(f"Всего попыток: {successes + failures}")

if __name__ == "__main__":
    main()