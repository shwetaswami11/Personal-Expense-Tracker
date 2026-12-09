
import csv
import os
from expense import Expense
class ExpenseManager:
    def __init__(self):
        self.filename = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "expenses.csv"
        )
        self.create_file()

    # Create CSV file

    def create_file(self):
        if not os.path.exists(self.filename):
            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "ID", "Title", "Amount",
                    "Category", "Date", "Description"
                ])

    # Read all expenses

    def read_expenses(self):
        with open(self.filename, "r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)

    # Write expenses into CSV

    def write_expenses(self, expenses):
        fieldnames = [
            "ID", "Title", "Amount",
            "Category", "Date", "Description"
        ]

        with open(self.filename, "w", newline="") as file:
            writer = csv.DictWriter(
                file, fieldnames=fieldnames
            )
            writer.writeheader()
            writer.writerows(expenses)

    # Search expense record

    def search_expense_return(self, eid):
        for row in self.read_expenses():
            if row["ID"].strip() == eid.strip():
                return row

        return None

    # Add expense

    def add_expense(self, expense):
        eid = expense.get_eid().strip()

        if not eid:
            print("Expense ID cannot be empty.")
            return

        if self.search_expense_return(eid):
            print("Duplicate Expense ID!")
            return

        expenses = self.read_expenses()
        expenses.append(expense.to_dict())

        self.write_expenses(expenses)

        print("Expense Added Successfully!")

    # View all expenses

    def view_expenses(self):
        expenses = self.read_expenses()

        if not expenses:
            print("No Expense Records Found.")
            return

        print("\n========== EXPENSE RECORDS ==========")

        for row in expenses:
            expense = Expense(
                row["ID"],
                row["Title"],
                float(row["Amount"]),
                row["Category"],
                row["Date"],
                row["Description"]
            )

            expense.display()

    # Search expense

    def search_expense(self, eid):
        row = self.search_expense_return(eid)

        if row:
            expense = Expense(
                row["ID"],
                row["Title"],
                float(row["Amount"]),
                row["Category"],
                row["Date"],
                row["Description"]
            )

            print("\nExpense Found!")
            expense.display()

        else:
            print("Expense Not Found!")

    # Update expense

    def update_expense(self, eid):
        expenses = self.read_expenses()

        for row in expenses:
            if row["ID"].strip() == eid.strip():

                print("\nEnter Updated Details")

                title = input("Enter New Title: ").strip()
                amount = float(input("Enter New Amount: "))
                category = input("Enter New Category: ").strip()
                date = input("Enter New Date (DD-MM-YYYY): ").strip()
                description = input("Enter New Description: ").strip()

                if not title or not category:
                    print("Title and Category cannot be empty.")
                    return

                if amount <= 0:
                    print("Amount must be greater than zero.")
                    return

                row["Title"] = title
                row["Amount"] = str(amount)
                row["Category"] = category
                row["Date"] = date
                row["Description"] = description

                self.write_expenses(expenses)

                print("Expense Updated Successfully!")
                return

        print("Expense Not Found!")

    # Delete expense

    def delete_expense(self, eid):
        expenses = self.read_expenses()

        updated_expenses = [
            row for row in expenses
            if row["ID"].strip() != eid.strip()
        ]

        if len(expenses) == len(updated_expenses):
            print("Expense Not Found!")
            return

        self.write_expenses(updated_expenses)

        print("Expense Deleted Successfully!")
