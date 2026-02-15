"""
Product Tests - Example of TDD-style tests

These tests demonstrate good testing practices:
- Clear, descriptive test names
- Arrange-Act-Assert pattern
- Testing behavior, not implementation
- Testing edge cases and error conditions

Run these tests:
    pytest tests/test_product.py -v
"""

import pytest
from src.product import Product


# =============================================================================
# BASIC FUNCTIONALITY TESTS
# =============================================================================

class Product:
    def __init__(self, name: str, price: float, category: str = "general"):
        if not name or not name.strip():
            raise ValueError("Product name cannot be empty")
        if price < 0:
            raise ValueError("Price cannot be negative")
        
        self.name = name.strip()
        self.price = float(price)
        self.category = category

    def __repr__(self):
        return f"Product('{self.name}', ${self.price:.2f})"

    def __eq__(self, other):
        """Check if two products are equal by name and price."""
        if not isinstance(other, Product):
            return False
        return self.name == other.name and self.price == other.price

    def __hash__(self):
        """Generate a hash based on the product's name and price."""
        return hash((self.name, self.price))  # Combine the name and price for a unique hash
