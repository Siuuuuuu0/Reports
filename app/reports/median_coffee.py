from collections import defaultdict
from statistics import median

from app.models import StudentRecord
from app.reports.base import BaseReport


class MedianCoffeeReport(BaseReport):
    name = "median-coffee"

    @property
    def headers(self) -> list[str]:
        return ["student", "median_coffee_spent"]

    def build(self, records: list[StudentRecord]) -> list[list[object]]:
        coffee_by_student: dict[str, list[int]] = defaultdict(list)

        for record in records:
            coffee_by_student[record.student].append(record.coffee_spent)

        rows = [
            [student, median(coffee_values)]
            for student, coffee_values in coffee_by_student.items()
        ]

        rows.sort(key=lambda row: row[1], reverse=True)
        return rows