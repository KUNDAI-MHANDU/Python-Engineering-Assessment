import pytest
from expense_tracker import ExpenseTracker


@pytest.fixture
def tracker_with_transactions():
    tracker = ExpenseTracker()
    tracker.add_transaction("Groceries", 450, "Food")
    tracker.add_transaction("Taxi", 120, "Transport")
    tracker.add_transaction("Lunch", 95, "Food")
    return tracker

def test_count_category(tracker_with_transactions):
    assert tracker_with_transactions.count_category("Food") == 2

def test_total_spent(tracker_with_transactions):
    assert tracker_with_transactions.total_spent() == 665

def test_object_independence():
    tracker1 = ExpenseTracker()
    tracker2 = ExpenseTracker()

    tracker1.add_transaction("Groceries", 450.00, "Food")
    tracker1.add_transaction("Taxi", 120.00, "Transport")
    tracker1.add_transaction("Lunch", 95.00, "Food")
    tracker2.add_transaction("Electricity", 800.00, "Utilities")

    assert tracker1.transactions is not tracker2.transactions
    assert len(tracker1.transactions) == 3
    assert len(tracker2.transactions) == 1
    assert tracker1.total_spent() == 665
    assert tracker2.total_spent() == 800

@pytest.mark.parametrize("number", [-45, 0, [], None, "100", True])
def test_invalid_amount(number):
    tracker = ExpenseTracker()

    with pytest.raises(ValueError):
        tracker.add_transaction("Groceries", number, "Food")

    assert tracker.transactions == []

def test_empty_description():
    tracker = ExpenseTracker()

    with pytest.raises(ValueError):
        tracker.add_transaction("", 450, "Food")

    with pytest.raises(ValueError):
        tracker.add_transaction("   ", 450, "Food")

def test_data_integrity():
    tracker = ExpenseTracker()

    with pytest.raises(ValueError):
        tracker.add_transaction("", 450, "Food")

    assert tracker.transactions == []

    with pytest.raises(ValueError):
        tracker.add_transaction("Groceries", -450, "Food")

    assert tracker.transactions == []

    with pytest.raises(ValueError):
        tracker.add_transaction("Groceries", 450, "")

    assert tracker.transactions == []

@pytest.mark.parametrize("category", [-1, 0, [], None, " ", True], ids=["negative", "zero", "list", "none", "empty_string", "boolean"])
def test_invalid_category(category):
    tracker = ExpenseTracker()

    with pytest.raises(ValueError):
        tracker.add_transaction("Groceries", 450, category)

    assert tracker.transactions == []

def test_remove_transaction(tracker_with_transactions):
    tracker = tracker_with_transactions
    transaction = tracker.transactions[1]

    result = tracker.remove_transaction(1)

    assert isinstance(result, dict)
    assert result == transaction
    assert len(tracker.transactions) == 2
    assert [t["description"] for t in tracker.transactions] == [
    "Groceries",
    "Lunch"
]

@pytest.mark.parametrize("invalid_index", [-1, 3, 100, "1", None, [], True], ids=["negative", "out_of_bounds", "large_number", "string", "none", "list", "boolean"])
def test_remove_transaction_invalid_index(tracker_with_transactions, invalid_index):
    tracker = tracker_with_transactions
    original_transactions = tracker.transactions.copy()

    with pytest.raises(ValueError):
        tracker.remove_transaction(invalid_index)

    assert tracker.transactions == original_transactions

@pytest.mark.parametrize("floating_point", [float("nan"), float("inf"), float("-inf")], ids=["nan", "positive_infinity", "negative_infinity"])
def test_invalid_floating_point_amount(floating_point):
    tracker = ExpenseTracker()

    with pytest.raises(ValueError):
        tracker.add_transaction("Groceries", floating_point, "Food")

    assert tracker.transactions == []

def test_find_transactions_by_category(tracker_with_transactions):
    tracker = tracker_with_transactions
    original_transactions = tracker.transactions.copy()

    food_transactions = tracker.find_transactions_by_category("Food")
    utilities_transactions = tracker.find_transactions_by_category("Utilities")

    assert len(food_transactions) == 2
    assert [t["description"] for t in food_transactions] == ["Groceries", "Lunch"]
    assert tracker.transactions == original_transactions

    assert utilities_transactions == []

    with pytest.raises(ValueError):
        tracker.find_transactions_by_category("   ")

    with pytest.raises(ValueError):
        tracker.find_transactions_by_category(None)
