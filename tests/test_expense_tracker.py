import pytest
import json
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

def test_save_transactions_to_json(tracker_with_transactions, tmp_path):
    tracker = tracker_with_transactions
    file_path = tmp_path / "transactions.json"

    tracker.save_transactions_to_json(file_path)

    assert file_path.exists()

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    assert isinstance(data, list)
    assert len(data) == 3
    assert data == tracker.transactions

def test_load_transactions_from_json(tracker_with_transactions, tmp_path):
    original_tracker = tracker_with_transactions
    file_path = tmp_path / "transactions.json"
    original_tracker.save_transactions_to_json(file_path)

    new_tracker = ExpenseTracker()
    new_tracker.load_transactions_from_json(file_path)

    assert new_tracker.transactions == original_tracker.transactions

def test_load_transactions_from_missing_file(tmp_path):
    file_path = tmp_path / "missing_transactions.json"
    tracker = ExpenseTracker()

    with pytest.raises(FileNotFoundError):
        tracker.load_transactions_from_json(file_path)

    assert tracker.transactions == []

def test_load_transactions_from_invalid_json(tmp_path):
    file_path = tmp_path / "invalid_transactions.json"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("This is not valid JSON.")

    tracker = ExpenseTracker()
    tracker.add_transaction("Groceries", 450, "Food")

    with pytest.raises(json.JSONDecodeError):
        tracker.load_transactions_from_json(file_path)

    assert tracker.transactions == [{"description": "Groceries", "amount": 450, "category": "Food"}]

def test_load_transactions_from_json_rejects_non_list(tmp_path):
    file_path = tmp_path / "non_list_transactions.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump({"description": "Groceries", "amount": 450, "category": "Food"}, f)

    tracker = ExpenseTracker()
    tracker.add_transaction("Taxi", 120.00, "Transport")

    with pytest.raises(ValueError):
        tracker.load_transactions_from_json(file_path)

    assert tracker.transactions == [{"description": "Taxi", "amount": 120.00, "category": "Transport"}]

@pytest.mark.parametrize("invalid_transaction", [
    {"description": "Groceries", "amount": 450},
    {"description": "Taxi", "category": "Transport"},
    {"amount": 95, "category": "Food"},
], ids=["missing_category", "missing_amount", "missing_description"])
def test_load_transactions_rejects_invalid_transaction_structure(tmp_path, invalid_transaction):
    file_path = tmp_path / "invalid_structure_transactions.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump([invalid_transaction], f)

    tracker = ExpenseTracker()
    tracker.add_transaction("Lunch", 95.00, "Food")

    with pytest.raises(ValueError):
        tracker.load_transactions_from_json(file_path)

    assert tracker.transactions == [{"description": "Lunch", "amount": 95.00, "category": "Food"}]

@pytest.mark.parametrize("non_dictionary_items", ["Groceries", 450, None], ids=["string", "number", "none"])
def test_load_transactions_rejects_non_dictionary_items(tmp_path, non_dictionary_items):
    file_path = tmp_path / "non_dict_transactions.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump([non_dictionary_items], f)

    tracker = ExpenseTracker()
    tracker.add_transaction("Taxi", 120.00, "Transport")

    with pytest.raises(ValueError):
        tracker.load_transactions_from_json(file_path)

    assert tracker.transactions == [{"description": "Taxi", "amount": 120.00, "category": "Transport"}]

@pytest.mark.parametrize("invalid_field_values", [
    {"description": "", "amount": 450, "category": "Food"},
    {"description": 123, "amount": 120, "category": "Transport"},
    {"description": "Lunch", "amount": 0, "category": "Food"},
    {"description": "Dinner", "amount": None, "category": "Food"},
    {"description": "Snacks", "amount": 80, "category": ""},
    {"description": "Utilities", "amount": 700, "category": None},
], ids=["empty_description", "invalid_description", "zero_amount", "none_amount", "empty_category", "none_category"])
def test_load_transactions_rejects_invalid_field_values(tmp_path, invalid_field_values):
    file_path = tmp_path / "invalid_field_values_transactions.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump([invalid_field_values], f)

    tracker = ExpenseTracker()
    tracker.add_transaction("Groceries", 450, "Food")

    with pytest.raises(ValueError):
        tracker.load_transactions_from_json(file_path)

    assert tracker.transactions == [{"description": "Groceries", "amount": 450, "category": "Food"}]

def test_load_transactions_does_not_partially_load_invalid_data(tmp_path):
    file_path = tmp_path / "mixed_transactions.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump([{"description": "Groceries", "amount": 450, "category": "Food"},
                    {"description": "", "amount": 120, "category": "Transport"}], f)

    tracker = ExpenseTracker()
    tracker.add_transaction("Lunch", 95.00, "Food")

    with pytest.raises(ValueError):
        tracker.load_transactions_from_json(file_path)

    assert tracker.transactions == [{"description": "Lunch", "amount": 95.00, "category": "Food"}]

def test_load_transactions_accepts_large_integer_amount(tmp_path):
    file_path = tmp_path / "large_integer_transactions.json"
    large_amount = 10 ** 400
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump([{"description": "Luxury Item", "amount": large_amount, "category": "Luxury"}], f)

    tracker = ExpenseTracker()
    tracker.load_transactions_from_json(file_path)

    assert tracker.transactions[0]["amount"] == large_amount
