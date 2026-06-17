from models import Customer, FoodItem, Menu, Transaction


def test_transaction_total_with_multiple_items():
    customer = Customer("Danny")
    burger = FoodItem("Spicy Burger", 8.99, "Entrees", 95)
    soda = FoodItem("Large Soda", 2.99, "Drinks", 80)

    transaction = Transaction(customer)
    transaction.add_item(burger)
    transaction.add_item(soda)

    assert transaction.compute_total() == 11.98


def test_transaction_total_is_zero_when_empty():
    customer = Customer("Danny")
    transaction = Transaction(customer)

    assert transaction.compute_total() == 0


def test_filter_menu_items_by_category():
    burger = FoodItem("Spicy Burger", 8.99, "Entrees", 95)
    soda = FoodItem("Large Soda", 2.99, "Drinks", 80)
    water = FoodItem("Bottled Water", 1.50, "Drinks", 70)

    menu = Menu()
    menu.add_item(burger)
    menu.add_item(soda)
    menu.add_item(water)

    drinks = menu.filter_by_category("Drinks")

    assert len(drinks) == 2
    assert soda in drinks
    assert water in drinks
    assert burger not in drinks


def test_filter_menu_items_by_category_is_case_insensitive():
    soda = FoodItem("Large Soda", 2.99, "Drinks", 80)
    brownie = FoodItem("Chocolate Brownie", 3.50, "Desserts", 90)

    menu = Menu()
    menu.add_item(soda)
    menu.add_item(brownie)

    drinks = menu.filter_by_category("drinks")

    assert drinks == [soda]


def test_sort_menu_items_by_popularity():
    burger = FoodItem("Spicy Burger", 8.99, "Entrees", 95)
    soda = FoodItem("Large Soda", 2.99, "Drinks", 80)
    brownie = FoodItem("Chocolate Brownie", 3.50, "Desserts", 90)

    menu = Menu()
    menu.add_item(soda)
    menu.add_item(brownie)
    menu.add_item(burger)

    sorted_items = menu.sort_by_popularity()

    assert sorted_items == [burger, brownie, soda]


def test_customer_add_purchase():
    customer = Customer("Danny")
    burger = FoodItem("Spicy Burger", 8.99, "Entrees", 95)

    transaction = Transaction(customer)
    transaction.add_item(burger)

    customer.add_purchase(transaction)

    assert len(customer.purchase_history) == 1
    assert customer.purchase_history[0] == transaction


def test_customer_is_verified_with_valid_name():
    customer = Customer("Danny")

    assert customer.is_verified() is True


def test_customer_is_not_verified_with_blank_name():
    customer = Customer("   ")

    assert customer.is_verified() is False    