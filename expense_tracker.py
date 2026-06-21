import csv
from pathlib import Path


DATA_FILE = Path("data") / "expenses.csv"
FIELDNAMES = ["date", "category", "description", "amount"]


def ensure_data_file():
    DATA_FILE.parent.mkdir(exist_ok=True)

    if not DATA_FILE.exists():
        with DATA_FILE.open("w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def read_expenses():
    ensure_data_file()

    with DATA_FILE.open("r", newline="") as file:
        reader = csv.DictReader(file)
        return [
            {
                "date": row["date"],
                "category": row["category"],
                "description": row["description"],
                "amount": float(row["amount"]),
            }
            for row in reader
            if row.get("amount")
        ]


def save_expense(date, category, description, amount):
    ensure_data_file()

    with DATA_FILE.open("a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow(
            {
                "date": date,
                "category": category,
                "description": description,
                "amount": f"{amount:.2f}",
            }
        )


def calculate_total(expenses):
    return sum(expense["amount"] for expense in expenses)


def group_by_category(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"].title()
        totals[category] = totals.get(category, 0) + expense["amount"]

    return totals


def ask_for_amount():
    while True:
        user_input = input("Amount: ").strip()

        try:
            amount = float(user_input)
        except ValueError:
            print("Please enter a number, like 12.50.")
            continue

        if amount <= 0:
            print("Amount must be greater than 0.")
            continue

        return amount


def add_expense():
    print("\nAdd Expense")
    date = input("Date (YYYY-MM-DD): ").strip()
    category = input("Category: ").strip()
    description = input("Description: ").strip()
    amount = ask_for_amount()

    save_expense(date, category, description, amount)
    print("Expense saved.\n")


def show_expenses():
    expenses = read_expenses()

    if not expenses:
        print("\nNo expenses saved yet.\n")
        return

    print("\nExpenses")
    print("-" * 60)

    for expense in expenses:
        print(
            f"{expense['date']} | "
            f"{expense['category']:<12} | "
            f"{expense['description']:<25} | "
            f"${expense['amount']:>8.2f}"
        )

    print("-" * 60)
    print(f"Total: ${calculate_total(expenses):.2f}\n")


def show_category_summary():
    expenses = read_expenses()

    if not expenses:
        print("\nNo expenses saved yet.\n")
        return

    print("\nSpending By Category")
    print("-" * 30)

    for category, total in sorted(group_by_category(expenses).items()):
        print(f"{category:<15} ${total:>8.2f}")

    print()


def show_menu():
    print("Expense Tracker")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. View category summary")
    print("4. Exit")


def main():
    ensure_data_file()

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            show_category_summary()
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Please choose 1, 2, 3, or 4.\n")


if __name__ == "__main__":
    main()

