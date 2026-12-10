"""Pytest tests for Schedule C Prep CLI."""

import json
import tempfile
from pathlib import Path

from schedule_c_prep import categorize_expenses, load_expenses


def test_load_expenses_csv():
    """Test loading expenses from a CSV file."""
    csv_content = """date,description,amount,category
2024-03-15,Gas station,50.00,car_and_truck
2024-04-02,Phone bill,30.00,interest
2024-05-10,Office supplies,15.50,supplies"""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        f.write(csv_content)
        f.flush()
        expenses = load_expenses(Path(f.name))
    assert len(expenses) == 3
    assert expenses[0]["description"] == "Gas station"
    assert expenses[0]["amount"] == 50.0
    assert expenses[1]["description"] == "Phone bill"
    assert expenses[1]["amount"] == 30.0


def test_load_expenses_json():
    """Test loading expenses from a JSON file."""
    json_content = [
        {"date": "2024-03-15", "description": "Gas station", "amount": 50.00, "category": "car_and_truck"},
        {"date": "2024-04-02", "description": "Phone bill", "amount": 30.00, "category": "interest"},
    ]
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(json_content, f)
        f.flush()
        expenses = load_expenses(Path(f.name))
    assert len(expenses) == 2


def test_categorize_expenses_basic():
    """Test that expenses are categorized into Schedule C lines."""
    expenses = [
        {"date": "2024-03-15", "description": "Gas station", "amount": 50.00, "category": ""},
        {"date": "2024-04-02", "description": "Phone bill", "amount": 30.00, "category": ""},
    ]
    results = categorize_expenses(expenses)
    assert "Line 9" in results["totals"]
    assert "Line 15" in results["totals"]


def test_categorize_expenses_duplicate_detection():
    """Test that duplicate transactions are flagged."""
    expenses = [
        {"date": "2024-03-15", "description": "Gas station", "amount": 50.00, "category": ""},
        {"date": "2024-03-15", "description": "Gas station", "amount": 50.00, "category": ""},
        {"date": "2024-05-10", "description": "Office supplies", "amount": 15.50, "category": ""},
    ]
    results = categorize_expenses(expenses)
    assert results["duplicates"] >= 1


def test_categorize_expenses_totals():
    """Test that category totals are calculated correctly."""
    expenses = [
        {"date": "2024-03-15", "description": "Gas station", "amount": 50.00, "category": ""},
        {"date": "2024-04-02", "description": "Gas station", "amount": 30.00, "category": ""},
    ]
    results = categorize_expenses(expenses)
    assert abs(results["totals"].get("Line 9", 0) - 80.00) < 0.01


def test_categorize_expenses_total_expenses():
    """Test total expenses calculation."""
    expenses = [
        {"date": "2024-03-15", "description": "Gas", "amount": 50.00, "category": ""},
        {"date": "2024-04-02", "description": "Phone", "amount": 30.00, "category": ""},
    ]
    results = categorize_expenses(expenses)
    assert abs(results["total_expenses"] - 80.00) < 0.01


def test_categorize_expenses_uncategorized():
    """Test that uncategorized expenses go to 'Uncategorized' line."""
    expenses = [
        {"date": "2024-03-15", "description": "random_expense", "amount": 50.00, "category": ""},
    ]
    results = categorize_expenses(expenses)
    assert "Uncategorized" in results["categorized"]
