# ByteBites model scaffolds
# Customer: stores a user's name and purchase history.
# FoodItem: stores menu item details such as name, price, category, and popularity rating.
# Menu: stores the full collection of FoodItem objects and supports category filtering.
# Transaction: stores selected FoodItem objects for one purchase and will compute total cost later.


class Customer:
    """Represents a ByteBites customer."""

    def __init__(self, name):
        self.name = name
        self.purchase_history = []

    def add_purchase(self, transaction):
        """Add a completed transaction to the customer's purchase history."""
        pass

    def is_verified(self):
        """Check whether this customer is a real user."""
        pass


class FoodItem:
    """Represents one food item sold by ByteBites."""

    def __init__(self, name, price, category, popularity_rating):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating


class Menu:
    """Represents the full digital menu."""

    def __init__(self):
        self.items = []

    def add_item(self, food_item):
        """Add a FoodItem object to the menu."""
        pass

    def filter_by_category(self, category):
        """Return food items that match the given category."""
        pass

    def get_all_items(self):
        """Return all food items in the menu."""
        pass


class Transaction:
    """Represents one customer transaction."""

    def __init__(self, customer):
        self.customer = customer
        self.selected_items = []

    def add_item(self, food_item):
        """Add a selected FoodItem object to the transaction."""
        pass

    def compute_total(self):
        """Compute the total cost of all selected food items."""
        pass

        