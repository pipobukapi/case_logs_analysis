from pathlib import Path
from collections import Counter

from src.parser import read_logs

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "data" / "auto_purchase.log"

def main():
    if not LOG_FILE.is_file():
        raise FileNotFoundError(f"Файл не найден: {LOG_FILE}")

    levels = Counter()

    for entry in read_logs(LOG_FILE):
        levels[entry.level] += 1

    print(f"Всего записей: {sum(levels.values())}")

    for level, count in levels.items():
        print(f"{level}: {count}")

if __name__ == "__main__":
    main()