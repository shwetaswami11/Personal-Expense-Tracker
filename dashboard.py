import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import csv
import os

from expense import Expense
from expense_manager import ExpenseManager
from category import get_categories


# ---------------- COLORS ----------------

BG = "#F5F6FC"
SIDEBAR = "#20245F"
PURPLE = "#6848E8"
BLUE = "#3985F6"
GREEN = "#16A879"
RED = "#ED5263"
TEXT = "#252747"
WHITE = "#FFFFFF"


# ---------------- MAIN APPLICATION ----------------

class ExpenseDashboard:

    def __init__(self, root):
        self.root = root
        self.root.title("Personal Expense Tracker")
        self.root.geometry("1400x850")
        self.root.minsize(1100, 700)
        self.root.configure(bg=BG)

        self.manager = ExpenseManager()

        self.income_file = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "income.csv"
        )

        self.create_income_file()
        self.setup_styles()
        self.create_layout()
        self.refresh_dashboard()

    # ---------------- INCOME CSV ----------------

    def create_income_file(self):
        if not os.path.exists(self.income_file):
            with open(self.income_file, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Month", "Year", "Amount"])

    def read_income(self):
        with open(self.income_file, "r", newline="") as file:
            return list(csv.DictReader(file))

    # ---------------- STYLES ----------------

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=WHITE,
            foreground=TEXT,
            rowheight=38,
            fieldbackground=WHITE,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#ECEBFA",
            foreground=SIDEBAR,
            font=("Arial", 10, "bold"),
            padding=10
        )

        style.map(
            "Treeview",
            background=[("selected", "#DED9FF")],
            foreground=[("selected", TEXT)]
        )

    # ---------------- MAIN LAYOUT ----------------

    def create_layout(self):

        self.sidebar = tk.Frame(
            self.root, bg=SIDEBAR, width=245
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="💰 Expense Tracker",
            bg=SIDEBAR,
            fg=WHITE,
            font=("Arial", 19, "bold")
        ).pack(pady=(30, 5))

        tk.Label(
            self.sidebar,
            text="Manage Your Finances Smartly",
            bg=SIDEBAR,
            fg="#C9C9E8",
            font=("Arial", 9)
        ).pack(pady=(0, 35))

        self.sidebar_button("🏠  Dashboard", self.refresh_dashboard)
        self.sidebar_button("➕  Add Expense", self.add_expense)
        self.sidebar_button("📋  View Expenses", self.show_all)
        self.sidebar_button("🔍  Search Expense", self.search_expense)
        self.sidebar_button("✏️  Update Expense", self.update_expense)
        self.sidebar_button("🗑  Delete Expense", self.delete_expense)
        self.sidebar_button("💵  Manage Income", self.manage_income)

        tk.Label(
            self.sidebar,
            text="REPORTS",
            bg=SIDEBAR,
            fg="#B9B9D8",
            font=("Arial", 9, "bold")
        ).pack(anchor="w", padx=22, pady=(25, 8))

        self.sidebar_button("📊  Reports & Analytics", self.show_report)

        tk.Button(
            self.sidebar,
            text="⏻  Exit Application",
            bg="#E74759",
            fg=WHITE,
            activebackground="#C82E43",
            activeforeground=WHITE,
            font=("Arial", 11, "bold"),
            relief="flat",
            command=self.root.destroy,
            cursor="hand2"
        ).pack(side="bottom", fill="x", padx=18, pady=25, ipady=10)

        # Main content
        self.main = tk.Frame(self.root, bg=BG)
        self.main.pack(side="left", fill="both", expand=True)

        self.create_header()

        self.content = tk.Frame(self.main, bg=BG)
        self.content.pack(fill="both", expand=True, padx=25, pady=15)

        self.create_summary_cards()
        self.create_charts()
        self.create_transaction_table()

    def sidebar_button(self, text, command):
        tk.Button(
            self.sidebar,
            text=text,
            bg=SIDEBAR,
            fg=WHITE,
            activebackground=PURPLE,
            activeforeground=WHITE,
            font=("Arial", 11),
            anchor="w",
            relief="flat",
            command=command,
            cursor="hand2",
            padx=22
        ).pack(fill="x", ipady=12, padx=8, pady=2)

    # ---------------- HEADER ----------------

    def create_header(self):
        header = tk.Frame(self.main, bg=WHITE, height=85)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Welcome to Expense Tracker 👋",
            bg=WHITE,
            fg=SIDEBAR,
            font=("Arial", 21, "bold")
        ).pack(side="left", padx=25)

        right = tk.Frame(header, bg=WHITE)
        right.pack(side="right", padx=20)

        tk.Label(
            right, text="Month:", bg=WHITE, fg=TEXT
        ).pack(side="left", padx=5)

        self.month_var = tk.StringVar(
            value=datetime.today().strftime("%B")
        )

        ttk.Combobox(
            right,
            textvariable=self.month_var,
            values=[
                "January", "February", "March", "April",
                "May", "June", "July", "August",
                "September", "October", "November", "December"
            ],
            width=12,
            state="readonly"
        ).pack(side="left", padx=5)

        tk.Label(
            right, text="Year:", bg=WHITE, fg=TEXT
        ).pack(side="left", padx=5)

        self.year_var = tk.StringVar(
            value=str(datetime.today().year)
        )

        ttk.Entry(
            right, textvariable=self.year_var, width=7
        ).pack(side="left", padx=5)

        tk.Button(
            right,
            text="↻ Refresh",
            bg=PURPLE,
            fg=WHITE,
            relief="flat",
            command=self.refresh_dashboard,
            cursor="hand2"
        ).pack(side="left", padx=8, ipady=7, ipadx=8)

    # ---------------- SUMMARY CARDS ----------------

    def create_summary_cards(self):

        self.cards_frame = tk.Frame(self.content, bg=BG)
        self.cards_frame.pack(fill="x", pady=(0, 15))

        self.income_label = self.create_card(
            self.cards_frame, "Total Income", GREEN
        )

        self.expense_label = self.create_card(
            self.cards_frame, "Total Expenses", RED
        )

        self.savings_label = self.create_card(
            self.cards_frame, "Total Savings", PURPLE
        )

        self.count_label = self.create_card(
            self.cards_frame, "Transactions", BLUE
        )

    def create_card(self, parent, title, color):

        card = tk.Frame(
            parent, bg=WHITE,
            highlightbackground="#E4E5F0",
            highlightthickness=1
        )

        card.pack(side="left", fill="both", expand=True, padx=6)

        tk.Label(
            card, text=title,
            bg=WHITE, fg="#77778C",
            font=("Arial", 11)
        ).pack(anchor="w", padx=18, pady=(15, 5))

        value = tk.Label(
            card, text="₹0.00",
            bg=WHITE, fg=color,
            font=("Arial", 21, "bold")
        )
        value.pack(anchor="w", padx=18, pady=(0, 18))

        return value

    # ---------------- CHART AREA ----------------

    def create_charts(self):

        charts = tk.Frame(self.content, bg=BG)
        charts.pack(fill="both", expand=True, pady=5)

        # Monthly bar chart
        left = tk.Frame(
            charts, bg=WHITE,
            highlightbackground="#E4E5F0",
            highlightthickness=1
        )
        left.pack(side="left", fill="both", expand=True, padx=(0, 7))

        tk.Label(
            left,
            text="Income vs Expenses",
            bg=WHITE, fg=TEXT,
            font=("Arial", 13, "bold")
        ).pack(anchor="w", padx=15, pady=12)

        self.bar_canvas = tk.Canvas(
            left, bg=WHITE, height=190,
            highlightthickness=0
        )
        self.bar_canvas.pack(fill="both", expand=True, padx=10)

        # Category chart
        right = tk.Frame(
            charts, bg=WHITE,
            highlightbackground="#E4E5F0",
            highlightthickness=1
        )
        right.pack(side="left", fill="both", expand=True, padx=(7, 0))

        tk.Label(
            right,
            text="Expenses by Category",
            bg=WHITE, fg=TEXT,
            font=("Arial", 13, "bold")
        ).pack(anchor="w", padx=15, pady=12)

        self.pie_canvas = tk.Canvas(
            right, bg=WHITE, height=190,
            highlightthickness=0
        )
        self.pie_canvas.pack(fill="both", expand=True, padx=10)

    # ---------------- TRANSACTION TABLE ----------------

        # ---------------- TRANSACTION TABLE ----------------

    def create_transaction_table(self):

        section = tk.Frame(
            self.content,
            bg=WHITE,
            highlightbackground="#E4E5F0",
            highlightthickness=1
        )
        section.pack(fill="both", expand=True, pady=(15, 0))

        # Table heading and search area
        top = tk.Frame(section, bg=WHITE)
        top.pack(fill="x", padx=15, pady=12)

        tk.Label(
            top,
            text="Recent Transactions",
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 14, "bold")
        ).pack(side="left")

        # Search box
        self.search_var = tk.StringVar()

        self.search_entry = ttk.Entry(
            top,
            textvariable=self.search_var,
            width=25
        )
        self.search_entry.pack(side="right", padx=5)

        # Search button
        tk.Button(
            top,
            text="Search",
            bg=PURPLE,
            fg=WHITE,
            font=("Arial", 10, "bold"),
            relief="flat",
            command=self.show_all,
            cursor="hand2"
        ).pack(side="right", padx=5, ipadx=10, ipady=4)

        self.search_entry.bind(
            "<KeyRelease>",
            lambda event: self.show_all()
        )

        # Transaction columns
        columns = (
            "ID",
            "Date",
            "Title",
            "Category",
            "Amount",
            "Description"
        )

        self.table = ttk.Treeview(
            section,
            columns=columns,
            show="headings",
            height=7
        )

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(
                col,
                anchor="center",
                width=120
            )

        self.table.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=10
        )

        # Double click a transaction to update it
        self.table.bind(
            "<Double-1>",
            lambda event: self.update_expense()
        )
    # ---------------- FILTER ----------------

    def selected_month_year(self):
        month = self.month_var.get()
        year = self.year_var.get().strip()

        if not year.isdigit() or len(year) != 4:
            raise ValueError("Please enter a valid year.")

        month_number = datetime.strptime(month, "%B").month
        return month_number, int(year)

    def get_month_expenses(self):

        month, year = self.selected_month_year()
        result = []

        for row in self.manager.read_expenses():
            try:
                date = datetime.strptime(row["Date"], "%d-%m-%Y")
                if date.month == month and date.year == year:
                    result.append(row)
            except ValueError:
                continue

        return result

    # ---------------- REFRESH DASHBOARD ----------------

    def refresh_dashboard(self):

        try:
            expenses = self.get_month_expenses()
            month, year = self.selected_month_year()

            total_expenses = sum(
                float(row["Amount"]) for row in expenses
            )

            total_income = sum(
                float(row["Amount"])
                for row in self.read_income()
                if row["Month"] == str(month)
                and row["Year"] == str(year)
            )

            savings = total_income - total_expenses

            self.income_label.config(
                text=f"₹{total_income:,.2f}"
            )
            self.expense_label.config(
                text=f"₹{total_expenses:,.2f}"
            )
            self.savings_label.config(
                text=f"₹{savings:,.2f}"
            )
            self.count_label.config(text=str(len(expenses)))

            self.show_all()
            self.draw_charts(expenses, total_income, total_expenses)

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    # ---------------- CHART DRAWING ----------------

    def draw_charts(self, expenses, income, total):

        self.bar_canvas.delete("all")

        width = max(self.bar_canvas.winfo_width(), 350)
        height = 190

        maximum = max(income, total, 1)

        bar_width = 65
        base = 145
        scale = 100 / maximum

        for x, value, color, label in [
            (width * 0.32, income, GREEN, "Income"),
            (width * 0.62, total, RED, "Expenses")
        ]:
            bar_height = value * scale

            self.bar_canvas.create_rectangle(
                x, base - bar_height,
                x + bar_width, base,
                fill=color, outline=""
            )

            self.bar_canvas.create_text(
                x + bar_width / 2, base + 17,
                text=label, fill=TEXT
            )

            self.bar_canvas.create_text(
                x + bar_width / 2, base - bar_height - 12,
                text=f"₹{value:,.0f}", fill=TEXT
            )

        # Category pie chart
        self.pie_canvas.delete("all")

        totals = {}

        for row in expenses:
            category = row["Category"]
            amount = float(row["Amount"])
            totals[category] = totals.get(category, 0) + amount

        colors = [
            "#6848E8", "#3985F6", "#16A879",
            "#F3AD45", "#ED5263", "#A45AE8"
        ]

        total_amount = sum(totals.values())

        if total_amount > 0:
            start = 0

            for i, (category, amount) in enumerate(totals.items()):
                extent = amount / total_amount * 360

                self.pie_canvas.create_arc(
                    30, 15, 170, 155,
                    start=start,
                    extent=extent,
                    fill=colors[i % len(colors)],
                    outline=WHITE,
                    width=2
                )
                start += extent

            y = 30
            for i, (category, amount) in enumerate(totals.items()):
                self.pie_canvas.create_rectangle(
                    195, y, 207, y + 12,
                    fill=colors[i % len(colors)],
                    outline=""
                )
                self.pie_canvas.create_text(
                    215, y + 6,
                    text=category,
                    anchor="w",
                    fill=TEXT
                )
                y += 25

        else:
            self.pie_canvas.create_text(
                100, 90,
                text="No Expense Data",
                fill=TEXT
            )

    # ---------------- TABLE OPERATIONS ----------------

    def show_all(self):

        for item in self.table.get_children():
            self.table.delete(item)

        try:
            expenses = self.get_month_expenses()
        except ValueError:
            return

        keyword = self.search_var.get().lower()

        for row in expenses:
            searchable = " ".join(row.values()).lower()

            if keyword in searchable:
                self.table.insert(
                    "",
                    "end",
                    values=(
                        row["ID"], row["Date"],
                        row["Title"], row["Category"],
                        f'₹{float(row["Amount"]):,.2f}',
                        row["Description"]
                    )
                )

    def get_selected_id(self):
        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                "Select Record",
                "Please select an expense from the table."
            )
            return None

        return str(self.table.item(selected[0])["values"][0])

    # ---------------- ADD EXPENSE ----------------

    def add_expense(self):

        self.open_expense_form("Add Expense")

    # ---------------- UPDATE EXPENSE ----------------

    def update_expense(self):

        eid = self.get_selected_id()
        if eid is None:
            return

        row = self.manager.search_expense_return(eid)

        if row:
            self.open_expense_form("Update Expense", row)

    # ---------------- EXPENSE FORM ----------------

    def open_expense_form(self, title, row=None):

        window = tk.Toplevel(self.root)
        window.title(title)
        window.geometry("430x530")
        window.configure(bg=WHITE)
        window.grab_set()

        tk.Label(
            window, text=title,
            bg=WHITE, fg=SIDEBAR,
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        fields = {}

        values = {
            "Expense ID": row["ID"] if row else "",
            "Title": row["Title"] if row else "",
            "Amount": row["Amount"] if row else "",
            "Category": row["Category"] if row else "Food",
            "Date (DD-MM-YYYY)": row["Date"] if row else datetime.today().strftime("%d-%m-%Y"),
            "Description": row["Description"] if row else ""
        }

        for label, value in values.items():

            tk.Label(
                window, text=label,
                bg=WHITE, fg=TEXT,
                font=("Arial", 10, "bold")
            ).pack(anchor="w", padx=35, pady=(8, 2))

            if label == "Category":
                field = ttk.Combobox(
                    window,
                    values=[cat.display() for cat in get_categories()],
                    state="readonly"
                )
                field.set(value)
            else:
                field = ttk.Entry(window)
                field.insert(0, value)

                if row and label == "Expense ID":
                    field.config(state="disabled")

            field.pack(fill="x", padx=35, ipady=5)
            fields[label] = field

        def save():

            try:
                eid = (
                    row["ID"] if row
                    else fields["Expense ID"].get().strip()
                )

                title_value = fields["Title"].get().strip()
                amount = float(fields["Amount"].get())
                category = fields["Category"].get()
                date = fields["Date (DD-MM-YYYY)"].get().strip()
                description = fields["Description"].get().strip()

                datetime.strptime(date, "%d-%m-%Y")

                if not eid or not title_value or not category:
                    raise ValueError("Please fill all required fields.")

                if amount <= 0:
                    raise ValueError("Amount must be greater than zero.")

                if row:
                    expenses = self.manager.read_expenses()

                    for item in expenses:
                        if item["ID"] == eid:
                            item["Title"] = title_value
                            item["Amount"] = str(amount)
                            item["Category"] = category
                            item["Date"] = date
                            item["Description"] = description
                            break

                    self.manager.write_expenses(expenses)

                else:
                    expense = Expense(
                        eid, title_value, amount,
                        category, date, description
                    )
                    self.manager.add_expense(expense)

                window.destroy()
                self.refresh_dashboard()
                messagebox.showinfo("Success", "Expense saved successfully!")

            except ValueError as error:
                messagebox.showerror("Invalid Input", str(error))

        tk.Button(
            window, text="Save Expense",
            bg=PURPLE, fg=WHITE,
            font=("Arial", 11, "bold"),
            relief="flat", command=save,
            cursor="hand2"
        ).pack(fill="x", padx=35, pady=22, ipady=8)

    # ---------------- DELETE EXPENSE ----------------

    def delete_expense(self):

        eid = self.get_selected_id()
        if eid is None:
            return

        if not messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this expense?"
        ):
            return

        expenses = self.manager.read_expenses()

        updated = [
            row for row in expenses
            if row["ID"] != eid
        ]

        self.manager.write_expenses(updated)
        self.refresh_dashboard()

        messagebox.showinfo(
            "Deleted",
            "Expense deleted successfully!"
        )

    # ---------------- SEARCH EXPENSE ----------------

    def search_expense(self):
        window = tk.Toplevel(self.root)
        window.title("Search Expense")
        window.geometry("350x200")
        window.configure(bg=WHITE)
        window.grab_set()

        tk.Label(
            window,
            text="Enter Expense Title or ID",
            bg=WHITE,
            fg=TEXT,
            font=("Arial", 12, "bold")
        ).pack(pady=20)

        search_input = ttk.Entry(window, width=30)
        search_input.pack(pady=5)
        search_input.focus_set()

        def search():
            keyword = search_input.get().strip()

            if not keyword:
                messagebox.showwarning(
                    "Warning",
                    "Please enter an Expense Title or ID."
                )
                return

            self.search_var.set(keyword)
            self.show_all()
            window.destroy()

        tk.Button(
            window,
            text="Search",
            bg=PURPLE,
            fg=WHITE,
            command=search
        ).pack(pady=15)
    # ---------------- MANAGE INCOME ----------------

    def manage_income(self):

        window = tk.Toplevel(self.root)
        window.title("Manage Monthly Income")
        window.geometry("380x350")
        window.configure(bg=WHITE)
        window.grab_set()

        tk.Label(
            window, text="Add Monthly Income",
            bg=WHITE, fg=SIDEBAR,
            font=("Arial", 17, "bold")
        ).pack(pady=20)

        month = tk.StringVar(value=str(datetime.today().month))
        year = tk.StringVar(value=str(datetime.today().year))

        entries = {}

        for label, variable in [
            ("Month (1-12)", month),
            ("Year", year)
        ]:
            tk.Label(
                window, text=label,
                bg=WHITE, fg=TEXT
            ).pack(anchor="w", padx=30)

            ttk.Entry(
                window, textvariable=variable
            ).pack(fill="x", padx=30, pady=5)

        tk.Label(
            window, text="Income Amount (₹)",
            bg=WHITE, fg=TEXT
        ).pack(anchor="w", padx=30, pady=(10, 0))

        amount_entry = ttk.Entry(window)
        amount_entry.pack(fill="x", padx=30, pady=5)

        def save_income():

            try:
                m = int(month.get())
                y = int(year.get())
                amount = float(amount_entry.get())

                if not 1 <= m <= 12:
                    raise ValueError("Month must be between 1 and 12.")

                if y < 2000 or amount <= 0:
                    raise ValueError("Enter a valid year and income.")

                records = self.read_income()
                updated = False

                for item in records:
                    if item["Month"] == str(m) and item["Year"] == str(y):
                        item["Amount"] = str(amount)
                        updated = True
                        break

                if not updated:
                    records.append({
                        "Month": str(m),
                        "Year": str(y),
                        "Amount": str(amount)
                    })

                with open(self.income_file, "w", newline="") as file:
                    writer = csv.DictWriter(
                        file,
                        fieldnames=["Month", "Year", "Amount"]
                    )
                    writer.writeheader()
                    writer.writerows(records)

                window.destroy()
                self.refresh_dashboard()
                messagebox.showinfo("Success", "Income saved successfully!")

            except ValueError as error:
                messagebox.showerror("Invalid Input", str(error))

        tk.Button(
            window, text="Save Income",
            bg=GREEN, fg=WHITE,
            relief="flat", command=save_income
        ).pack(fill="x", padx=30, pady=20, ipady=8)

    # ---------------- REPORT ----------------

    def show_report(self):

        try:
            expenses = self.get_month_expenses()
            total = sum(float(row["Amount"]) for row in expenses)

            messagebox.showinfo(
                "Monthly Report",
                f"Total Transactions: {len(expenses)}\n"
                f"Total Expenses: ₹{total:,.2f}"
            )

        except ValueError as error:
            messagebox.showerror("Error", str(error))


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseDashboard(root)
    root.mainloop()
