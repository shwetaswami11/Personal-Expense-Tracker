
class Expense:
    def __init__(self, eid, title, amount, category, date, description):
        self.__eid = eid
        self.__title = title
        self.__amount = amount
        self.__category = category
        self.__date = date
        self.__description = description

    # Getter methods
    def get_eid(self):
        return self.__eid

    def get_title(self):
        return self.__title

    def get_amount(self):
        return self.__amount

    def get_category(self):
        return self.__category

    def get_date(self):
        return self.__date

    def get_description(self):
        return self.__description

    # Setter methods
    def set_title(self, title):
        self.__title = title

    def set_amount(self, amount):
        self.__amount = amount

    def set_category(self, category):
        self.__category = category

    def set_date(self, date):
        self.__date = date

    def set_description(self, description):
        self.__description = description

    # Display method
    def display(self):
        print("-" * 45)
        print("Expense ID  :", self.__eid)
        print("Title       :", self.__title)
        print("Amount      :", self.__amount)
        print("Category    :", self.__category)
        print("Date        :", self.__date)
        print("Description :", self.__description)
        print("-" * 45)

    # Convert object into dictionary
    def to_dict(self):
        return {
            "ID": self.__eid,
            "Title": self.__title,
            "Amount": self.__amount,
            "Category": self.__category,
            "Date": self.__date,
            "Description": self.__description
        }
