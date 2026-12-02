"""Summarize validated expenses as integer cents."""
import argparse
import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path
import re
import sys


@dataclass(frozen=True)
class Expense:
    day: date
    category: str
    cents: int


def parse_expense(fields: list[str]) -> Expense:
    if len(fields) != 3:
        raise ValueError("expected three fields")
    day_text, category, amount = fields
    try:
        day = date.fromisoformat(day_text)
        if day.isoformat() != day_text:
            raise ValueError
    except ValueError:
        raise ValueError("invalid date") from None
    if not re.fullmatch(r"[a-z][a-z0-9_-]{0,23}", category):
        raise ValueError("invalid category")
    if not re.fullmatch(r"[0-9]{1,8}\.[0-9]{2}", amount):
        raise ValueError("invalid amount")
    dollars, cents = amount.split(".")
    return Expense(day, category, int(dollars) * 100 + int(cents))


def parse_month(text: str) -> tuple[int, int]:
    try:
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}", text):
            raise ValueError
        first_day = date.fromisoformat(text + "-01")
    except ValueError:
        raise argparse.ArgumentTypeError("month must be YYYY-MM") from None
    return first_day.year, first_day.month


def summarize(path: Path, month: tuple[int, int] | None) -> dict[str, int]:
    totals: dict[str, int] = {}
    with path.open(encoding="utf-8", newline="") as data:
        rows = csv.reader(data, strict=True)
        try:
            if next(rows, None) != ["date", "category", "amount"]:
                raise ValueError("expected header date,category,amount")
            for fields in rows:
                try:
                    expense = parse_expense(fields)
                except ValueError as error:
                    raise ValueError(f"line {rows.line_num}: {error}") from error
                if month is None or (expense.day.year, expense.day.month) == month:
                    totals[expense.category] = totals.get(expense.category, 0) + expense.cents
        except csv.Error as error:
            raise ValueError(f"line {rows.line_num}: invalid CSV: {error}") from error
    return totals


def money(cents: int) -> str:
    whole, fractional = divmod(cents, 100)
    return f"{whole}.{fractional:02d}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--month", type=parse_month)
    options = parser.parse_args()
    try:
        totals = summarize(options.path, options.month)
    except (OSError, UnicodeError) as error:
        print(f"cannot read expenses: {error}", file=sys.stderr)
        return 1
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    for category, amount in sorted(totals.items()):
        print(f"{category}\t{money(amount)}")
    print(f"TOTAL\t{money(sum(totals.values()))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
