from __future__ import annotations
from typing import Dict
import csv
from pathlib import Path

class CsvSink:
    def __init__(self, out_path: str):
        self.out_path = Path(out_path)
        self.out_path.parent.mkdir(parents=True, exist_ok=True)
        self._header_written = self.out_path.exists() and self.out_path.stat().st_size > 0

    def write(self, row: Dict[str, object]) -> None:
        header = list(row.keys())
        with self.out_path.open("a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=header)
            if not self._header_written:
                writer.writeheader()
                self._header_written = True
            writer.writerow(row)
