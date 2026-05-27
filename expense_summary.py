import csv
from collections import defaultdict
from pathlib import Path


def read_expenses(filename: str) -> list[dict]:
    """Read expense records from a CSV file."""
    expenses = []
    file_path = Path(filename)

    if not file_path.exists():
        raise FileNotFoundError(f"Could not find {filename}")

    with file_path.open("r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)

        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)

    return expenses


def summarize_expenses(expenses: list[dict]) -> None:
    """Print total spending, category totals, and the largest expense."""
    if not expenses:
        print("No expense records found. Add data rows to expenses.csv and try again.")
        return

    total_spending = sum(expense["amount"] for expense in expenses)

    totals_by_category = defaultdict(float)
    for expense in expenses:
        totals_by_category[expense["category"]] += expense["amount"]

    largest_expense = max(expenses, key=lambda expense: expense["amount"])

    print("=" * 50)
    print("CONTRACTOR EXPENSE SUMMARY REPORT")
    print("=" * 50)

    print(f"\nTotal spending: ${total_spending:,.2f}")

    print("\nSpending by category:")
    for category, total in sorted(
        totals_by_category.items(),
        key=lambda item: item[1],
        reverse=True,
    ):
        print(f"- {category}: ${total:,.2f}")

    print("\nLargest expense:")
    print(
        f"- {largest_expense['vendor']} | "
        f"{largest_expense['category']} | "
        f"${largest_expense['amount']:,.2f}"
    )

    print("\nReport completed.")
    print("=" * 50)


def main() -> None:
    expenses = read_expenses("expenses.csv")
    summarize_expenses(expenses)


if __name__ == "__main__":
    main()
