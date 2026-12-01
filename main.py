from pathlib import Path

from src.parser import read_logs
from src.success_failure import count_success_and_failure
from src.auto_renewal import auto_renewal_sub
from src.weekdays import sub_renewal_by_day

BASE_DIR = Path(__file__).resolve().parent

LOG_FILE = BASE_DIR / "data" / "auto_purchase.log"
RESULTS_DIR = BASE_DIR / "results"

AUTO_RENEWAL_FILE = RESULTS_DIR / "auto_renewal_sub.txt"
WEEKDAYS_FILE = RESULTS_DIR / "weekdays.txt"

def main():
    if not LOG_FILE.is_file():
        raise FileNotFoundError(f"Файл не найден: {LOG_FILE}")

    entries = list(read_logs(LOG_FILE))

    successes, failures = count_success_and_failure(entries)
    total = successes + failures

    print(f"Обработано записей: {len(entries)}")

    print("\nСтатистика продлений:")
    print(f"Всего попыток: {total}")
    print(f"Успешные: {successes}")
    print(f"Неуспешные: {failures}")

    if total:
        print(f"Доля успешных: {successes / total:.2%}")
        print(f"Доля неуспешных: {failures / total:.2%}")

    auto_renewal_sub(entries, AUTO_RENEWAL_FILE)
    sub_renewal_by_day(entries, WEEKDAYS_FILE)

    print("\nРезультаты сохранены:")
    print(AUTO_RENEWAL_FILE)
    print(WEEKDAYS_FILE)

if __name__ == "__main__":
    main()