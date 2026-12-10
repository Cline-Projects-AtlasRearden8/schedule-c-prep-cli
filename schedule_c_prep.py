"""Schedule C Prep CLI — categorize expenses into IRS Schedule C lines."""

import argparse
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

SCHEDULE_C_LINES = {
    "gas": "Line 9",
    "fuel": "Line 9",
    "car_and_truck": "Line 9",
    "advertising": "Line 11",
    "commissions_and_fees": "Line 10",
    "home_office": "Line 30",
    "interest": "Line 15",
    "phone": "Line 15",
    "labor_paid_to_others": "Line 26",
    "mortgage_interest": "Line 15",
    "other_business_expenses": "Line 27a",
    "rent_lease_vehicles": "Line 20",
    "rent_lease_other": "Line 20",
    "repairs_and_maintenance": "Line 9",
    "supplies": "Line 22",
    "taxes_and_licenses": "Line 27b",
    "travel": "Line 24a",
    "utilities": "Line 25",
    "wages": "Line 26",
    "web_hosting": "Line 27a",
}


def load_expenses(path):
    """Load expenses from CSV or JSON file."""
    if path.suffix.lower() == ".csv":
        import csv
        rows = []
        with open(path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(
                    {
                        "date": row.get("date", ""),
                        "description": row.get("description", ""),
                        "amount": float(row.get("amount", "0")),
                        "category": row.get("category", ""),
                    }
                )
        return rows
    elif path.suffix.lower() in (".json",):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            return [
                {
                    "date": d.get("date", ""),
                    "description": d.get("description", ""),
                    "amount": float(d.get("amount", "0")),
                    "category": d.get("category", ""),
                }
                for d in data
            ]
        return []
    else:
        print(f"Unsupported file format: {path.suffix}", file=sys.stderr)
        sys.exit(1)


def categorize_expenses(expenses):
    """Categorize expenses into Schedule C lines and total each category."""
    totals = defaultdict(float)
    categorized = defaultdict(list)
    duplicates = set()
    seen_keys = set()

    for exp in expenses:
        amount = exp["amount"]
        description = exp.get("description", "").lower()
        cat = exp.get("category", "").lower()

        line = "Uncategorized"
        for keyword, line_num in SCHEDULE_C_LINES.items():
            if keyword in description or keyword in cat:
                line = line_num
                break

        dup_key = (description, round(amount, 2))
        if dup_key in seen_keys:
            duplicates.add(dup_key)
        else:
            seen_keys.add(dup_key)

        totals[line] += amount
        categorized[line].append(
            {"description": exp["description"], "amount": amount, "date": exp["date"]}
        )

    return {
        "categorized": dict(categorized),
        "totals": dict(totals),
        "duplicates": len(duplicates),
        "total_expenses": sum(exp["amount"] for exp in expenses),
    }


def write_summary(output_path, results):
    """Write a year-end summary text file for tax preparation."""
    line_order = {
        "Line 11": 1,
        "Line 9": 2,
        "Line 10": 3,
        "Line 30": 4,
        "Line 15": 5,
        "Line 26": 6,
        "Line 20": 7,
        "Line 22": 8,
        "Line 27a": 9,
        "Line 24a": 10,
        "Line 25": 11,
        "Line 27b": 12,
        "Uncategorized": 13,
    }

    sorted_lines = sorted(
        results["categorized"].keys(),
        key=lambda l: line_order.get(l, 99),
    )

    lines = [
        "=" * 60,
        "SCHEDULE C YEAR-END SUMMARY",
        "=" * 60,
        f"Generated: {datetime.now().strftime('%Y-%m-%d')}",
        f"Total expenses recorded: {results['total_expenses']:.2f}",
        f"Duplicate transactions flagged: {results['duplicates']}",
        "",
        "CATEGORY TOTALS (for Schedule C)",
        "-" * 60,
    ]

    for line in sorted_lines:
        total = sum(
            exp["amount"]
            for exp in results["categorized"][line]
            if isinstance(exp, dict)
        )
        lines.append(f"{line}: ${total:,.2f}")

    lines.extend(
        [
            "",
            "-" * 60,
            "TOTAL:",
            f"${results['total_expenses']:,.2f}",
            "",
            "Duplicate transactions flagged: {results['duplicates']}",
            "Review the above totals when filling out your IRS Schedule C.",
            "=" * 60,
        ]
    )

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Categorize expenses into IRS Schedule C lines"
    )
    subparsers = parser.add_subparsers(dest="command")

    cat_parser = subparsers.add_parser("categorize", help="Categorize expenses and show totals")
    cat_parser.add_argument("input", help="Path to expense CSV or JSON file")

    sum_parser = subparsers.add_parser("summarize", help="Generate year-end summary file")
    sum_parser.add_argument("input", help="Path to expense CSV or JSON file")
    sum_parser.add_argument(
        "-o",
        "--output",
        default="schedule-c-summary.txt",
        help="Output summary file path (default: schedule-c-summary.txt)",
    )

    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        sys.exit(1)

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: File not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    expenses = load_expenses(input_path)
    results = categorize_expenses(expenses)

    if args.command == "categorize":
        print(f"\nExpenses loaded: {len(expenses)}")
        print(f"\nCategory totals:")
        for line, total in sorted(
            results["totals"].items(), key=lambda x: line_order.get(x[0], 99)
        ):
            print(f"  {line}: ${total:,.2f}")
        print(f"\nDuplicate transactions flagged: {results['duplicates']}")
        print(f"Total expenses: ${results['total_expenses']:,.2f}")

    elif args.command == "summarize":
        write_summary(Path(args.output), results)
        print(f"Summary written to {args.output}")


if __name__ == "__main__":
    main()
