# Schedule C Prep CLI - Status

## What was built

A Python command-line tool for self-employed individuals and gig economy workers to categorize expense CSV/JSON files into IRS Schedule C line items. Features:

- **Categorize**: Map expense transactions to IRS Schedule C line items using keyword matching
- **Total**: Sum each category for Schedule C totals
- **Duplicate detection**: Flag duplicate transactions across expense data
- **Summarize**: Write a year-end summary text file for tax preparation
- **Offline-first**: No API keys, no cloud dependency
- **pytest-tested**: Full test suite runs offline

## How to run it

### Installation

```bash
# Install the package in development mode
pip install -e .

# Or run directly from the project folder
python3 -m schedule_c_prep --help
```

### Usage

```bash
# Categorize expenses from a CSV file
schedule-c-prep categorize expenses.csv

# Generate a year-end summary
schedule-c-prep summarize expenses.csv

# Generate a summary with custom output path
schedule-c-prep summarize expenses.csv -o my-summary.txt
```

### Available commands

- `categorize <input>` - Categorize expenses and show category totals
- `summarize <input>` - Generate year-end summary file (also accepts `-o` for output path)

### Example

```bash
schedule-c-prep categorize expenses.csv
# Output: Expenses loaded: N
# Category totals (sorted by Schedule C line order):
#   Line 9: $50.00
#   Line 15: $30.00
#   ...

schedule-c-prep summarize expenses.csv
# Output: Summary written to schedule-c-summary.txt
```

## Verification results

- All 7 pytest tests pass: `test_load_expenses_csv`, `test_load_expenses_json`, `test_categorize_expenses_basic`, `test_categorize_expenses_duplicate_detection`, `test_categorize_expenses_totals`, `test_categorize_expenses_total_expenses`, `test_categorize_expenses_uncategorized`
- Python source (`schedule_c_prep.py`) compiles and imports successfully
- Module can be imported: `import schedule_c_prep` → `OK`
- CLI help works: `python3 -m schedule_c_prep --help`

## Known gaps

- Keyword matching in `SCHEDULE_C_LINES` may need expansion for additional expense descriptions
- No built-in way to override/auto-learn category mappings for user-specific terminology
- Summary output is text-only; no Excel/CSV export format
- Duplicate detection uses exact match on (description, rounded amount) — may not catch duplicates with minor amount variations
- No config file support for persistent keyword mappings across runs