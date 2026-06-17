# ByteBites UML Class Diagram

```mermaid
classDiagram
    class Customer {
        - name: String
        - purchaseHistory: List
        + getName() String
        + getPurchaseHistory() List
        + addPurchase(transaction: Transaction) void
    }

    class FoodItem {
        - name: String
        - price: Float
        - category: String
        - popularityRating: Float
        + getName() String
        + getPrice() Float
        + getCategory() String
        + getPopularityRating() Float
    }

    class Menu {
        - items: List
        + addItem(item: FoodItem) void
        + getItems() List
        + filterByCategory(category: String) List
    }

    class Transaction {
        - selectedItems: List
        - totalCost: Float
        + addItem(item: FoodItem) void
        + getSelectedItems() List
        + calculateTotal() Float
    }

    Customer "1" --> "*" Transaction : makes
    Transaction "*" --> "*" FoodItem : contains
    Menu "*" --> "*" FoodItem : manages
```

## Class Descriptions

- **Customer**: Represents a user with name and purchase history tracking
- **FoodItem**: Represents a menu item with price, category, and popularity rating
- **Menu**: Digital list that manages food items and filters by category
- **Transaction**: Groups selected items and computes total cost

## Relationships

- A Customer makes multiple Transactions
- A Transaction contains multiple FoodItems
- A Menu manages multiple FoodItems
