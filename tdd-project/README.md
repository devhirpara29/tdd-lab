# Test-Driven Development (TDD) Lab

## Introduction

Welcome to the TDD Lab! In this hands-on exercise, you'll learn Test-Driven Development by building a **Shopping Cart** system from scratch.

### What is TDD?

Test-Driven Development is a software development methodology where you:

1. **RED** - Write a failing test first
2. **GREEN** - Write the minimum code to make the test pass
3. **REFACTOR** - Improve the code while keeping tests green

This cycle is often called "Red-Green-Refactor."

```
┌─────────────────────────────────────────────────────┐
│                                                     │
│    ┌───────┐      ┌───────┐      ┌──────────┐      │
│    │  RED  │ ───► │ GREEN │ ───► │ REFACTOR │      │
│    └───────┘      └───────┘      └──────────┘      │
│        ▲                              │            │
│        └──────────────────────────────┘            │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Why TDD?

- **Confidence**: Tests verify your code works correctly
- **Design**: Writing tests first leads to better-designed, modular code
- **Documentation**: Tests serve as living documentation
- **Regression Prevention**: Catch bugs immediately when refactoring
- **Focus**: You only write code that's actually needed

---

## Setup

### Prerequisites
- Python 3.8+
- pytest (`pip install pytest`)

### Running Tests
```bash
# Run all tests
pytest

# Run tests with verbose output
pytest -v

# Run a specific test file
pytest tests/test_shopping_cart.py

# Run tests matching a pattern
pytest -k "test_add"

# Run tests and stop on first failure
pytest -x
```

---

## Project Structure

```
tdd-project/
├── README.md              # This file
├── src/
│   ├── __init__.py
│   ├── product.py         # Product class (provided)
│   └── shopping_cart.py   # ShoppingCart class (you'll build this!)
├── tests/
│   ├── __init__.py
│   ├── test_product.py    # Example tests (provided)
│   └── test_shopping_cart.py  # Your TDD exercises
└── solutions/
    └── shopping_cart_solution.py  # Reference (don't peek until done!)
```

---

## The TDD Workflow in Practice

### Step 1: Understand the Requirement
Before writing any code, understand what you need to build. For example:
> "A shopping cart should be able to add products"

### Step 2: Write a Failing Test (RED)
```python
def test_add_product_to_cart():
    cart = ShoppingCart()
    product = Product("Apple", 1.50)
    
    cart.add(product)
    
    assert cart.item_count() == 1
```

Run the test - it should **fail** because `ShoppingCart` doesn't exist yet!

### Step 3: Write Minimum Code (GREEN)
```python
class ShoppingCart:
    def __init__(self):
        self.items = []
    
    def add(self, product):
        self.items.append(product)
    
    def item_count(self):
        return len(self.items)
```

Run the test again - it should **pass**!

### Step 4: Refactor (if needed)
Look at your code. Is it clean? Are variable names clear? Any duplication?
If you make changes, run tests again to ensure nothing broke.

### Step 5: Repeat
Move on to the next requirement and repeat the cycle.

---

## Your Assignment

You'll implement a `ShoppingCart` class using TDD. The exercises are structured so that:

1. **Tests are partially written** - showing you what to test
2. **You complete the tests** - learning to write good test assertions
3. **You implement the code** - making each test pass one at a time

### Features to Implement

| Feature | Difficulty | Description |
|---------|------------|-------------|
| Exercise 1 | ⭐ | Create empty cart |
| Exercise 2 | ⭐ | Add products |
| Exercise 3 | ⭐⭐ | Calculate total |
| Exercise 4 | ⭐⭐ | Add quantities |
| Exercise 5 | ⭐⭐ | Remove products |
| Exercise 6 | ⭐⭐⭐ | Apply discounts |
| Exercise 7 | ⭐⭐⭐ | Bulk discounts |

---

## Exercises

Open `tests/test_shopping_cart.py` and follow the exercises in order.

### Tips for Success

1. **Run tests frequently** - After every small change
2. **One test at a time** - Don't try to pass multiple failing tests at once
3. **Read the error messages** - They tell you exactly what's wrong
4. **Keep it simple** - Write the simplest code that passes the test
5. **Don't over-engineer** - Only add functionality when a test requires it

### Common Mistakes to Avoid

- ❌ Writing implementation code before the test
- ❌ Writing too many tests at once
- ❌ Making tests pass by hardcoding values
- ❌ Skipping the refactor step
- ❌ Testing implementation details instead of behavior

---

## Example: Product Class (Provided)

Look at `src/product.py` and `tests/test_product.py` to see a complete example of TDD-developed code.

```python
# src/product.py
class Product:
    def __init__(self, name: str, price: float):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.name = name
        self.price = price
    
    def __repr__(self):
        return f"Product({self.name}, ${self.price:.2f})"
```

```python
# tests/test_product.py
def test_create_product():
    product = Product("Apple", 1.50)
    assert product.name == "Apple"
    assert product.price == 1.50

def test_product_negative_price_raises_error():
    with pytest.raises(ValueError):
        Product("Apple", -1.00)
```

---

## Assessment Criteria

Your submission will be graded on:

1. **Test Quality (40%)**
   - Tests are clear and well-named
   - Tests verify behavior, not implementation
   - Edge cases are covered

2. **Implementation Quality (30%)**
   - Code passes all tests
   - Code is clean and readable
   - Good use of Python idioms

3. **TDD Process (30%)**
   - Evidence of Red-Green-Refactor cycle
   - Incremental commits (if using git)
   - No over-engineering

---

## Bonus Challenges

After completing the main exercises, try these:

1. **Tax Calculation**: Add a method to calculate tax on the total
2. **Inventory Integration**: Make cart check product availability
3. **Persistence**: Save/load cart to/from JSON
4. **Cart Merging**: Combine two carts together

---

## Resources

- [pytest Documentation](https://docs.pytest.org/)
- [TDD by Example - Kent Beck](https://www.amazon.com/Test-Driven-Development-Kent-Beck/dp/0321146530)
- [Clean Code - Robert C. Martin](https://www.amazon.com/Clean-Code-Handbook-Software-Craftsmanship/dp/0132350882)

---

## Getting Started

1. Run the existing tests to see them pass:
   ```bash
   pytest tests/test_product.py -v
   ```

2. Run the shopping cart tests to see them fail:
   ```bash
   pytest tests/test_shopping_cart.py -v
   ```

3. Open `tests/test_shopping_cart.py` and start with Exercise 1!

Good luck, and remember: **Red → Green → Refactor** 🚦
