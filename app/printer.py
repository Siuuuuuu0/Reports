from tabulate import tabulate


def print_table(headers: list[str], rows: list[list[object]]) -> None:
    print(tabulate(rows, headers=headers, tablefmt="github"))