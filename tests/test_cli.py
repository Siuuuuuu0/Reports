import subprocess
import sys
from pathlib import Path


def test_cli_outputs_report(tmp_path: Path) -> None:
    data_file = tmp_path / "data.csv"
    data_file.write_text(
        (
            "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
            "Алексей Смирнов,2024-06-01,450,4.5,12,норм,Математика\n"
            "Алексей Смирнов,2024-06-02,500,4.0,14,устал,Математика\n"
            "Алексей Смирнов,2024-06-03,550,3.5,16,зомби,Математика\n"
            "Дарья Петрова,2024-06-01,200,7.0,6,отл,Математика\n"
            "Дарья Петрова,2024-06-02,250,6.5,8,норм,Математика\n"
            "Дарья Петрова,2024-06-03,300,6.0,9,норм,Математика\n"
        ),
        encoding="utf-8",
    )

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "app.main",
            "--files",
            str(data_file),
            "--report",
            "median-coffee",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )

    assert result.returncode == 0
    assert "Алексей Смирнов" in result.stdout
    assert "500" in result.stdout
    assert "Дарья Петрова" in result.stdout
    assert "250" in result.stdout


def test_cli_returns_error_for_unknown_report() -> None:
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "app.main",
            "--files",
            "missing.csv",
            "--report",
            "unknown-report",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )

    assert result.returncode == 1