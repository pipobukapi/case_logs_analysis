from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "data" / "auto_purchase.log"

def main():
    if not LOG_FILE.is_file():
        raise FileNotFoundError(f"Файл не найден: {LOG_FILE}")

    print(f"Файл найден: {LOG_FILE}")
    print(f"Размер файла: {LOG_FILE.stat().st_size} байт")

if __name__ == "__main__":
    main()