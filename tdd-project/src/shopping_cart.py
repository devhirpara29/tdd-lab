"""
Shopping Cart - YOUR TDD IMPLEMENTATION

Instructions:
1. Open tests/test_shopping_cart.py
2. Read Exercise 1
3. Run the test (it will fail - RED)
4. Come back here and write code to make it pass (GREEN)
5. Refactor if needed
6. Move to the next exercise

Remember: Only write enough code to pass the current failing test!
"""

from sympy import product
from src.product import Product

class ShoppingCart:
    def __init__(self):
        """Initialize an empty shopping cart."""
        self.items = {}  # Use a dictionary to store products and their quantities
        self.discount = 0  # Initialize the discount to 0%
        self.bulk_discounts = {}  # Store bulk discounts: product -> (buy_quantity, free_quantity)

    def is_empty(self):
        """Returns True if the cart is empty."""
        return len(self.items) == 0  # Check if the dictionary is empty

    def item_count(self):
        """Returns the total number of items in the cart."""
        return sum(self.items.values())  # Sum all the quantities in the cart

    def total(self):
        """Returns the total price of items in the cart."""
        total = 0
        for product, quantity in self.items.items():
            if product.price > 0:  # Only add products that are not free
                # Check if there's a bulk discount for this product
                if product in self.bulk_discounts:
                    buy_qty, free_qty = self.bulk_discounts[product]
                    # Calculate how many items you need to pay for
                    full_cycles = quantity // (buy_qty + free_qty)
                    remaining = quantity % (buy_qty + free_qty)
                    # In each full cycle, you pay for buy_qty items
                    charged_qty = full_cycles * buy_qty + min(remaining, buy_qty)
                    total += product.price * charged_qty
                else:
                    total += product.price * quantity
        
        return round(total * (1 - self.discount / 100), 2)  # Apply discount and round to 2 decimal places

    def add(self, product, quantity=1):
        """Add a product to the cart with the specified quantity."""
        if product in self.items:
            self.items[product] += quantity  # Add to the quantity if the product is already in the cart
        else:
            self.items[product] = quantity  # If not, add it to the cart with the given quantity

    def contains(self, product):
        """Check if the cart contains a specific product."""
        return product in self.items  # Check if the product is in the cart

    def get_quantity(self, product):
        """Get the quantity of a specific product in the cart."""
        return self.items.get(product, 0)  # Return 0 if the product is not in the cart

    def remove(self, product, quantity=1):
        """Remove a specified quantity of a product from the cart."""
        if product not in self.items:
            raise ValueError(f"{product.name} is not in cart")  # Fixed: removed "the" to match test
        
        # Reduce the quantity of the product
        current_quantity = self.items[product]
        
        if current_quantity <= quantity:
            del self.items[product]  # Remove the product completely if quantity is less than or equal to current quantity
        else:
            self.items[product] -= quantity  # Reduce the quantity by the specified amount

    def clear(self):
        """Clear all items from the cart."""
        self.items.clear()  # Empty the dictionary (removes all items)

    def apply_discount(self, percentage):
        """Apply a percentage discount to the cart."""
        if percentage < 0 or percentage > 100:
            raise ValueError("Discount must be between 0 and 100.")
        
        self.discount = percentage  # Set the new discount

    def remove_discount(self):
        """Remove the discount from the cart."""
        self.discount = 0  # Reset the discount to 0

    def set_bulk_discount(self, product, buy_quantity, free_quantity):
        """Set a bulk discount for buy X, get Y free."""
        if buy_quantity < 1 or free_quantity < 0:
            raise ValueError("buy_quantity must be >= 1 and free_quantity must be >= 0")

        # Store the bulk discount (don't modify items, apply it during total() calculation)
        self.bulk_discounts[product] = (buy_quantity, free_quantity)

    def __str__(self):
        """Return a string summary of the cart contents."""
        summary = []
        for product, quantity in self.items.items():
            summary.append(f"{product.name} x{quantity} (${product.price * quantity:.2f})")
        return "\n".join(summary)

    def __iter__(self):
        """Allow iteration over the cart's items."""
        for product, quantity in self.items.items():
            for _ in range(quantity):  # Repeat for the quantity of the product
                yield product  # Yield the product for iteration

    
    # TODO: Add methods as required by the tests
    # Remember: Only add a method when a test requires it!
