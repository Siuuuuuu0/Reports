from app.models import StudentRecord
from app.reports.median_coffee import MedianCoffeeReport


def test_median_coffee_report_builds_sorted_rows() -> None:
    records = [
        StudentRecord("Иван", "2024-06-01", 600, 3.0, 15, "зомби", "Математика"),
        StudentRecord("Иван", "2024-06-02", 650, 2.5, 17, "зомби", "Математика"),
        StudentRecord("Иван", "2024-06-03", 700, 2.0, 18, "не выжил", "Математика"),
        StudentRecord("Мария", "2024-06-01", 100, 8.0, 3, "отл", "Математика"),
        StudentRecord("Мария", "2024-06-02", 120, 8.5, 2, "отл", "Математика"),
        StudentRecord("Мария", "2024-06-03", 150, 7.5, 4, "отл", "Математика"),
        StudentRecord("Павел", "2024-06-01", 380, 5.0, 10, "норм", "Математика"),
        StudentRecord("Павел", "2024-06-02", 420, 4.5, 11, "устал", "Математика"),
        StudentRecord("Павел", "2024-06-03", 470, 4.0, 13, "устал", "Математика"),
    ]

    report = MedianCoffeeReport()
    rows = report.build(records)

    assert rows == [
        ["Иван", 650],
        ["Павел", 420],
        ["Мария", 120],
    ]