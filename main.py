from pathlib import Path
from collections import Counter

from src.parser import read_logs, classify_event, EventType
from src.success_failure import count_success_and_failure
from src.auto_renewal import (
    extract_daily_counts,
    cumulative_mean,
    cumulative_median
)
from src.weekdays import count_renewals_by_weekday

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

    daily_counts = extract_daily_counts(LOG_FILE)

    print("\nКоличество пользователей с автопродлением:")
    print(f"Количество дней наблюдений: {len(daily_counts)}")

    for day, count in list(daily_counts.items())[:10]:
        print(f"{day}: {count}")

    values = list(daily_counts.values())
    mean_values = cumulative_mean(values)

    print("\nНакопительное среднее:")

    for day, mean in list(
        zip(daily_counts.keys(), mean_values)
    )[:10]:
        print(f"{day}: {mean:.2f}")

    median_values = cumulative_median(values)

    print("\nНакопительная медиана:")

    for day, median in list(
        zip(daily_counts.keys(), median_values)
    )[:10]:
        print(f"{day}: {median:.2f}")

    weekday_counts = count_renewals_by_weekday(LOG_FILE)

    print("\nУспешные продления по дням недели:")

    for day, count in weekday_counts.items():
        print(f"{day}: {count}")

    print(f"Всего: {sum(weekday_counts.values())}")

    assert sum(weekday_counts.values()) == successes, (
        "Количество успешных продлений не совпадает"
    )

if __name__ == "__main__":
    main()