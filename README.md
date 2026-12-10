# Schedule C Prep CLI

A Python command-line tool for self-employed individuals and gig economy workers to categorize expense CSV/JSON files into IRS Schedule C line items, total categories, flag duplicates, and generate a year-end summary for tax preparation.

**Copyright 2026 Asdale Dynamics, LLC**

## Usage

Copy-paste these commands to get started:

```bash
# Install the package
pip install -e .

# Categorize expenses from a CSV file
schedule-c-prep categorize expenses.csv

# Generate a year-end summary
schedule-c-prep summarize
```

## Features

- **Categorize**: Map expense transactions to IRS Schedule C line items
- **Total**: Sum each category for your Schedule C totals
- **Duplicate detection**: Flag duplicate transactions across your expense data
- **Summarize**: Write a year-end summary text file for tax prep
- **Offline-first**: No API keys, no cloud dependency
- **pytest-tested**: Full test suite runs offline

## Input Format

Expenses in CSV or JSON format with columns: `date, description, amount, category` (optional).