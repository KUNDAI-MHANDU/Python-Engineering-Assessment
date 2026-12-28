import math
import json


class ExpenseTracker:
    def __init__(self):
        self.transactions = []

    def _validate_text(self, value, field_name):
        if not isinstance(value, str):
            raise ValueError(f"{field_name} has to be a string.")
        if value.strip() == "":
            raise ValueError(f"{field_name} cannot be empty.")

    def _validate_amount(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise ValueError("Amount is invalid.")
        if amount <= 0:
            raise ValueError("Amount is invalid.")
        if isinstance(amount, float):
            if not math.isfinite(amount):
                raise ValueError("Amount is invalid.")

    #Task 2 — Add methods
    #Method A: add_transaction()
    def add_transaction(self, description, amount, category):

        self._validate_text(description, "Description")
        self._validate_amount(amount)
        self._validate_text(category, "Category")
        self.transactions.append({
            "description": description,
            "amount": amount,
            "category": category
        })
        return "Transaction added successfully."

    #Method B: total_spent()
    def total_spent(self):
        total = 0
        for transaction in self.transactions:
            total += transaction["amount"]
        return total

    #Method C: total_for_category()
    def total_for_category(self, category):
        total = 0
        for transaction in self.transactions:
            if transaction["category"] == category:
                total += transaction["amount"]
        return total

    def count_category(self, category):
        count = 0
        for transaction in self.transactions:
            if transaction["category"] == category:
                count += 1

        return count

    def remove_transaction(self, index):
        if isinstance(index, int) and not isinstance(index, bool):
            if 0 <= index < len(self.transactions):
                return self.transactions.pop(index)
            else:
                raise ValueError("Index is invalid.")
        else:
            raise ValueError("Index is invalid.")

    def find_transactions_by_category(self, category):

        transactions_by_category = []
        self._validate_text(category, "Category")
        for transaction in self.transactions:
            if transaction["category"] == category:
                transactions_by_category.append(transaction)
        return transactions_by_category

    def save_transactions_to_json(self, file_path):
        with open(file_path, 'w', encoding='utf-8') as json_file:
            json.dump(self.transactions, json_file, indent=4)

    def load_transactions_from_json(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as json_file:
            data = json.load(json_file)
            if not isinstance(data, list):
                raise ValueError("JSON file must contain a list of transactions.")
            for transaction in data:
                if not isinstance(transaction, dict):
                    raise ValueError("Each transaction must be a dictionary.")
                if "description" not in transaction or "amount" not in transaction or "category" not in transaction:
                    raise ValueError("Each transaction must have 'description', 'amount', and 'category' keys.")
                self._validate_text(transaction["description"], "Description")
                self._validate_amount(transaction["amount"])
                self._validate_text(transaction["category"], "Category")
            self.transactions = data
