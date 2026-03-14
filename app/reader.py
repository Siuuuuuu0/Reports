import csv
from pathlib import Path

from app.models import StudentRecord


def read_records(file_paths: list[str]) -> list[StudentRecord]:
    records: list[StudentRecord] = []

    for file_path in file_paths:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        with path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                records.append(
                    StudentRecord(
                        student=row["student"],
                        date=row["date"],
                        coffee_spent=int(row["coffee_spent"]),
                        sleep_hours=float(row["sleep_hours"]),
                        study_hours=int(row["study_hours"]),
                        mood=row["mood"],
                        exam=row["exam"],
                    )
                )

    return records