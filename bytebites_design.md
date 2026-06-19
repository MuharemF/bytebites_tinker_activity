# ByteBites — UML Class Diagram

Simplified UML class diagram for the ByteBites domain, derived from `bytebites_spec.md`.

## UML Class Diagram

```mermaid
classDiagram
    class Customer {
        - name : str
        - purchaseHistory : List~Order~
        + isReturningUser() bool
    }

    class FoodItem {
        - name : str
        - price : float
        - category : str
        - popularityRating : float
    }

    class Menu {
        - items : List~FoodItem~
        + filterByCategory(category : str) List~FoodItem~
    }

    class Order {
        - items : List~FoodItem~
        + computeTotal() float
    }

    Customer --> "0..*" Order : places
    Menu --> "0..*" FoodItem : holds
    Order --> "1..*" FoodItem : contains
```

## What each class does
- **Customer** — tracks `name` and `purchaseHistory`; `isReturningUser()` verifies a real user (history not empty).
- **FoodItem** — a single menu item with `name`, `price`, `category`, `popularityRating`.
- **Menu** — the full collection of items; `filterByCategory()` returns items in a category.
- **Order** — the transaction: holds selected items and `computeTotal()` sums their prices.

## Relationships
- A **Customer** places many **Orders**.
- A **Menu** holds many **FoodItems** (the catalog).
- An **Order** contains one or more **FoodItems** (the selection).