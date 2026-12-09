
from datetime import datetime
class ExpenseReport:
    def __init__(self, manager):
        self.manager = manager

    # Calculate total expenses

    def total_expenses(self):
        expenses = self.manager.read_expenses()

        total = sum(
            float(row["Amount"]) for row in expenses
        )

        print("\nTotal Expenses:", total)

    # Category-wise expenses

    def category_report(self):
        expenses = self.manager.read_expenses()

        if not expenses:
            print("No Expense Records Found.")
            return

        totals = {}

        for row in expenses:
            category = row["Category"]
            amount = float(row["Amount"])

            totals[category] = totals.get(category, 0) + amount

        print("\n===== CATEGORY WISE REPORT =====")

        for category, amount in totals.items():
            print(category, ":", amount)

    # Monthly expense report

    def monthly_report(self):
        expenses = self.manager.read_expenses()

        month = input("Enter Month (MM): ").strip()
        year = input("Enter Year (YYYY): ").strip()

        if not month.isdigit() or not year.isdigit():
            print("Invalid Month or Year!")
            return

        if not 1 <= int(month) <= 12 or len(year) != 4:
            print("Invalid Month or Year!")
            return

        total = 0

        print("\n===== MONTHLY EXPENSE REPORT =====")

        for row in expenses:
            try:
                expense_date = datetime.strptime(
                    row["Date"], "%d-%m-%Y"
                )

                if (
                    expense_date.month == int(month)
                    and expense_date.year == int(year)
                ):
                    print(row["Title"], ":", row["Amount"])
                    total += float(row["Amount"])

            except ValueError:
                continue

        print("------------------------------")
        print("Monthly Total:", total)
