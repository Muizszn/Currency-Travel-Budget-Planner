# Project: Currency & Travel Budget Planner
# File storage and report exports

import csv, io, json
from pathlib import Path

class DataStorage:
    """Reusable JSON file storage helper."""
    @staticmethod
    def load_json(path, default=None):
        file_path = Path(path)
        if not file_path.exists(): return [] if default is None else default
        try:
            with file_path.open("r", encoding="utf-8") as f: return json.load(f)
        except json.JSONDecodeError as exc: raise ValueError(f"{file_path} contains invalid JSON.") from exc

    @staticmethod
    def save_json(path, data):
        file_path = Path(path); file_path.parent.mkdir(parents=True, exist_ok=True)
        with file_path.open("w", encoding="utf-8") as f: json.dump(data, f, indent=4, ensure_ascii=False)


class BudgetReport:
    """Creates downloadable CSV reports from budget or expense records."""
    def __init__(self, rows): self.rows = rows if isinstance(rows, list) else [rows]
    def to_csv_bytes(self):
        if not self.rows: return b""
        output = io.StringIO(); writer = csv.DictWriter(output, fieldnames=list(self.rows[0].keys()))
        writer.writeheader(); writer.writerows(self.rows)
        return output.getvalue().encode("utf-8")


def load_json(path, default=None): return DataStorage.load_json(path, default)
def save_json(path, data): return DataStorage.save_json(path, data)
def export_csv(rows): return BudgetReport(rows).to_csv_bytes()
