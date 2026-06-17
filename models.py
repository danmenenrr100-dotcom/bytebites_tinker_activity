# ByteBites model scaffolds
# Customer: stores a user's name and purchase history.
# FoodItem: stores menu item details such as name, price, category, and popularity rating.
# Menu: stores the full collection of FoodItem objects and supports category filtering.
# Transaction: stores selected FoodItem objects for one purchase and computes total cost.


class Customer:
    """Represents a ByteBites customer."""

    def __init__(self, name):
        self.name = name
        self.purchase_history = []

    def add_purchase(self, transaction):
        """Add a completed transaction to the customer's purchase history."""
        self.purchase_history.append(transaction)

    def is_verified(self):
        """
        Check whether this customer is a real user.

        For this prototype, a customer is verified if they have a non-empty name.
        """
        return bool(self.name.strip())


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
        self.items.append(food_item)

    def filter_by_category(self, category):
        """Return food items that match the given category."""
        matching_items = []

        for item in self.items:
            if item.category.lower() == category.lower():
                matching_items.append(item)

        return matching_items

    def sort_by_popularity(self):
        """
        Return menu items sorted by popularity rating.

        Higher popularity ratings should appear first.
        """
        return sorted(
            self.items,
            key=lambda item: item.popularity_rating,
            reverse=True
        )

    def get_all_items(self):
        """Return all food items in the menu."""
        return self.items


class Transaction:
    """Represents one customer transaction."""

    def __init__(self, customer):
        self.customer = customer
        self.selected_items = []

    def add_item(self, food_item):
        """Add a selected FoodItem object to the transaction."""
        self.selected_items.append(food_item)

    def compute_total(self):
        """Compute the total cost of all selected food items."""
        total = 0

        for item in self.selected_items:
            total += item.price

        return round(total, 2)

        
