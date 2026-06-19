class FoodItem:
    def __init__(self, name, price, category, popularity_rating):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating


class Menu:
    def __init__(self, items=None):
        self.items = items if items is not None else []

    def filter_by_category(self, category):
        return [item for item in self.items if item.category == category]


class Order:
    def __init__(self, items=None):
        self.items = items if items is not None else []

    def compute_total(self):
        return sum(item.price for item in self.items)


class Customer:
    def __init__(self, name, purchase_history=None):
        self.name = name
        self.purchase_history = purchase_history if purchase_history is not None else []

    def is_returning_user(self):
        return len(self.purchase_history) > 0
