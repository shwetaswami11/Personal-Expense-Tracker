from abc import ABC, abstractmethod
class Category(ABC):
    @abstractmethod
    def display(self):
        pass
class Food(Category):
    def display(self):
        return "Food"
class Travel(Category):
    def display(self):
        return "Travel"
class Shopping(Category):
    def display(self):
        return "Shopping"
class Education(Category):
    def display(self):
        return "Education"
class Personal(Category):
    def display(self):
        return "Personal"
class Other(Category):
    def display(self):
        return "Other"
def get_categories():
    return [
        Food(),
        Travel(),
        Shopping(),
        Education(),
        Personal(),
        Other()
    ]
    