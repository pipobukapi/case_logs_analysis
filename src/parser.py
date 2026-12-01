from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterator

@dataclass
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