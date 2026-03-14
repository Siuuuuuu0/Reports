from pathlib import Path

import pytest

from app.reader import read_records


def test_read_records_from_single_file(tmp_path: Path) -> None:
    file_path = tmp_path / "data.csv"
    file_path.write_text(
        (
            "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
            "Алексей Смирнов,2024-06-01,450,4.5,12,норм,Математика\n"
            "Дарья Петрова,2024-06-01,200,7.0,6,отл,Математика\n"
        ),
        encoding="utf-8",
    )

    records = read_records([str(file_path)])

    assert len(records) == 2
    assert records[0].student == "Алексей Смирнов"
    assert records[0].coffee_spent == 450
    assert records[1].student == "Дарья Петрова"


def test_read_records_raises_for_missing_file() -> None:
    with pytest.raises(FileNotFoundError):
        read_records(["missing.csv"])