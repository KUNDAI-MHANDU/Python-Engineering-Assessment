# Expense Tracker

The Expense Tracker is a Python project that allows users to manage personal expenses by adding and removing transactions, calculating total expenditure, calculating expenditure by category, counting transactions within a category, and finding transactions belonging to a specific category.

The project uses Object-Oriented Programming (OOP) through an `ExpenseTracker` class. The ExpenseTracker class stores transactions as dictionaries in an instance-level list. It supports saving transactions to JSON files and loading them back into memory. The class provides eight public transaction-management methods, an initializer, and two internal validation helper methods.

## Features

This section provides a breakdown of the eight public methods of the `ExpenseTracker` class.

- `add_transaction()` adds a transaction dictionary to the transactions list.
- `total_spent()` calculates the total expenditure across all transactions.
- `total_for_category()` calculates the total expenditure for a given category.
- `count_category()` counts the transactions belonging to a given category.
- `remove_transaction()` removes a transaction using its index in the list.
- `find_transactions_by_category()` returns all transactions belonging to a given category.
- `save_transactions_to_json()` saves transactions to a JSON file.
- `load_transactions_from_json()` loads transactions from a JSON file and validates them before updating the transaction list.

## Input Validation

The `ExpenseTracker` class uses two internal validation helper methods to ensure transaction data is valid.

- `_validate_text()` checks that text inputs are strings and are not empty or whitespace-only. It raises a `ValueError` when invalid text is provided.

- `_validate_amount()` checks that transaction amounts are positive integers or finite positive floating-point numbers. It raises a `ValueError` when an invalid amount is provided.

## Installation

Follow these steps to set up the project on your local machine.

### Prerequisites

- Python 3.12
- Git

### Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/KUNDAI-MHANDU/Python-Engineering-Assessment.git
   cd Python-Engineering-Assessment
   ```

2. **Create a virtual environment**

    ```powershell
    python -m venv .venv
    ```

3. **Activate the virtual environment (Windows PowerShell)**

    ```powershell
    .venv\Scripts\Activate.ps1
    ```

   **Windows Git Bash**
    ```bash
    source .venv/Scripts/activate
    ```

   **macOS / Linux**
    ```bash
    source .venv/bin/activate
    ```

4. **Install project dependencies**

    ```powershell
    python -m pip install -r requirements.txt
    ```

## Usage

Demonstration of how to use the `ExpenseTracker` class.

```python
from expense_tracker import ExpenseTracker

tracker = ExpenseTracker()

print(tracker.add_transaction("Cake", 500, "Food"))
print(tracker.add_transaction("Taxi", 120, "Transport"))

print(tracker.total_spent())
print(tracker.total_for_category("Food"))
print(tracker.find_transactions_by_category("Transport"))

file_path = "transactions.json"
tracker.save_transactions_to_json(file_path)

loaded_tracker = ExpenseTracker()
loaded_tracker.load_transactions_from_json(file_path)

print(loaded_tracker.transactions)
```

**Expected output**

```text
Transaction added successfully.
Transaction added successfully.
620
500
[{'description': 'Taxi', 'amount': 120, 'category': 'Transport'}]
[{'description': 'Cake', 'amount': 500, 'category': 'Food'}, {'description': 'Taxi', 'amount': 120, 'category': 'Transport'}]
```

## Running Tests

This project uses pytest for automated testing.

To run the test suite, execute the following command from the project root:

```bash
python -m pytest -v
```

This command discovers and executes the automated tests in the `tests/` directory and displays detailed results, showing which tests pass or fail.

The current test suite contains 48 tests, all passing.
