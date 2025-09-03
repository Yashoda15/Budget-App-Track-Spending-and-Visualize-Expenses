# Budget App

## Description
The Budget App is a Python project that allows users to track their expenses and visualize spending across different categories. It includes a function to generate a text-based bar chart showing the percentage spent in each category. This app is ideal for managing personal finances and understanding spending habits.

---

## Features
- Track deposits, withdrawals, and transfers for multiple categories.
- Maintain a ledger of all transactions for each category.
- Calculate the total spent in each category.
- Generate a text-based vertical bar chart to visualize spending percentages.
- Helps with budgeting and financial planning.

---

## Usage

```python
from budget import Category, create_spend_chart

# Create categories
food = Category("Food")
entertainment = Category("Entertainment")
business = Category("Business")

# Add transactions
food.deposit(1000, "initial deposit")
food.withdraw(150.25, "groceries")
entertainment.deposit(500, "initial deposit")
entertainment.withdraw(50.75, "movies")
business.deposit(1000, "initial deposit")
business.withdraw(200.50, "office supplies")

# Generate spending chart
print(create_spend_chart([food, entertainment, business]))
