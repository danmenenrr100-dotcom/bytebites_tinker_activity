# ByteBites Design Reference

## Behavioral Instructions

For the ByteBites project, keep all design suggestions simple, beginner-friendly, and directly connected to the client feature request.

The system should use exactly four core classes:

1. Customer
2. FoodItem
3. Menu
4. Transaction

Do not add extra classes unless specifically asked. Avoid over-engineering the design with payment systems, databases, authentication services, delivery tracking, recommendation engines, or user interface classes.

Each class should have a clear responsibility:

- Customer should store the customer's name and purchase history.
- FoodItem should store the name, price, category, and popularity rating of one menu item.
- Menu should store the full collection of FoodItem objects and support filtering items by category.
- Transaction should store selected FoodItem objects and compute the total cost.

Use simple Python-friendly attributes and methods. Prefer lists and basic methods over complex data structures.

When creating UML diagrams, use Mermaid classDiagram syntax. Show only the attributes, methods, and relationships that are supported by the feature request.

The final design should be easy for a beginner programmer to explain, translate into Python classes, and test with small examples.

