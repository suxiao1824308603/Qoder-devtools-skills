# Strategy Pattern Refactoring

Replace complex conditionals with strategy objects.

## When to Use

- Multiple if/elif chains based on type
- Switch statements that grow over time
- Same algorithm with variations

## Before

```python
def calculate_shipping(order, method):
    if method == "standard":
        return order.weight * 5
    elif method == "express":
        return order.weight * 10 + 15
    elif method == "overnight":
        return order.weight * 20 + 30
    else:
        raise ValueError(f"Unknown method: {method}")
```

## After

```python
from abc import ABC, abstractmethod

class ShippingStrategy(ABC):
    @abstractmethod
    def calculate(self, order) -> float:
        pass

class StandardShipping(ShippingStrategy):
    def calculate(self, order):
        return order.weight * 5

class ExpressShipping(ShippingStrategy):
    def calculate(self, order):
        return order.weight * 10 + 15

class OvernightShipping(ShippingStrategy):
    def calculate(self, order):
        return order.weight * 20 + 30

# Usage
def calculate_shipping(order, strategy: ShippingStrategy):
    return strategy.calculate(order)
```

## Benefits

- Open for extension, closed for modification
- Each strategy is independently testable
- Easy to add new shipping methods
