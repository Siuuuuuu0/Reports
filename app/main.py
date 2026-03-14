import argparse
import sys

from app.printer import print_table
from app.reader import read_records
from app.reports.registry import get_report


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    try:
        records = read_records(args.files)
        report = get_report(args.report)
    except FileNotFoundError as error:
        print(str(error), file=sys.stderr)
        return 1
    except ValueError as error:
        print(str(error), file=sys.stderr)
        return 1

    rows = report.build(records)
    print_table(report.headers, rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())