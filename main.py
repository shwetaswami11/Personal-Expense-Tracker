
from datetime import datetime
from expense import Expense
from expense_manager import ExpenseManager
from category import get_categories
from report import ExpenseReport
manager = ExpenseManager()
report = ExpenseReport(manager)
def main():
    while True:
        print("\n========== EXPENSE TRACKER SYSTEM ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expense")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Total Expenses")
        print("7. Category-wise Report")
        print("8. Monthly Report")
        print("9. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        try:

            if choice == "1":

                eid = input("Enter Expense ID: ").strip()
                title = input("Enter Expense Title: ").strip()
                amount = float(input("Enter Amount: "))

                print("\nAvailable Categories:")

                categories = get_categories()

                for i, category in enumerate(categories, start=1):
                    print(i, ".", category.display())

                category_choice = int(
                    input("Select Category (1-6): ")
                )

                if not 1 <= category_choice <= len(categories):
                    print("Invalid Category Choice!")
                    continue

                category = categories[category_choice - 1].display()

                date = input("Enter Date (DD-MM-YYYY): ").strip()

                datetime.strptime(date, "%d-%m-%Y")

                description = input("Enter Description: ").strip()

                if not eid or not title:
                    print("ID and Title cannot be empty.")
                    continue

                if amount <= 0:
                    print("Amount must be greater than zero.")
                    continue

                expense = Expense(
                    eid, title, amount,
                    category, date, description
                )

                manager.add_expense(expense)

            elif choice == "2":

                manager.view_expenses()

            elif choice == "3":

                eid = input("Enter Expense ID: ").strip()
                manager.search_expense(eid)

            elif choice == "4":

                eid = input("Enter Expense ID to Update: ").strip()
                manager.update_expense(eid)

            elif choice == "5":

                eid = input("Enter Expense ID to Delete: ").strip()
                manager.delete_expense(eid)

            elif choice == "6":

                report.total_expenses()

            elif choice == "7":

                report.category_report()

            elif choice == "8":

                report.monthly_report()

            elif choice == "9":

                print("Thank You! Application Closed.")
                break

            else:

                print("Invalid Choice! Please select 1 to 9.")

        except ValueError:

            print("Invalid Input! Please enter valid values.")

        except OSError as error:

            print("File Error:", error)


if __name__ == "__main__":
    main()
