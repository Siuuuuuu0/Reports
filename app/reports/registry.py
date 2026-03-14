from app.reports.base import BaseReport
from app.reports.median_coffee import MedianCoffeeReport


_REPORTS: dict[str, type[BaseReport]] = {
    MedianCoffeeReport.name: MedianCoffeeReport,
}


def get_report(report_name: str) -> BaseReport:
    report_class = _REPORTS.get(report_name)
    if report_class is None:
        raise ValueError(f"Unknown report: {report_name}")
    return report_class()