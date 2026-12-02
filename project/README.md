# Capstone · Expense report CLI


Parse a UTF-8 CSV file, validate expenses, and report exact currency totals by category with an optional month filter.

[Full project source](expenses.py)

## Build and run

```sh
python project/expenses.py project/sample.csv
python project/expenses.py project/sample.csv --month 2026-01
```


## Example result

```text
books	10.50
food	5.20
TOTAL	15.70
books	10.50
food	2.25
TOTAL	12.75
```


## Input contract

The first row is exactly `date,category,amount`. Dates use canonical `YYYY-MM-DD` and must be real calendar dates. Categories begin with a lowercase letter and use up to 24 lowercase ASCII letters, digits, underscores, or dashes. Amounts are nonnegative decimals with one to eight whole digits and exactly two decimal places.

The optional filter uses an actual calendar month written `YYYY-MM`. Validate all input even when a record is outside the selected month. The report is tab-separated, ordered by category, and always ends with a `TOTAL` line.

## Build it in stages

Start with `argparse` and use `csv.reader` with `newline=''`, UTF-8 and strict parsing. Keep validation in a function returning a frozen dataclass. Include the physical CSV reader line number in errors. Separate aggregation from printing so malformed input never produces a partial report.

Represent currency as integer cents. Convert the incoming decimal digits into cents once and use `divmod` for formatting. This preserves arithmetic exactly with no floating-point rounding step.

## Trace and test

January has 10.50 for books and 2.25 for food, or 12.75 total. Including February adds 2.95 to food. A nonexistent date gives a validation error even if its month would have been outside a requested filter.

For B bytes and U output categories, time is O(B + U log U) excluding string-comparison detail. Working memory is O(U + largest record). Add a descending-amount output option or design a signed refund policy.
