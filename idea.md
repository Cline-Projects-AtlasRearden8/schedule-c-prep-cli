Problem: Independent contractors and gig economy workers who collect hundreds of expense receipts throughout the year (gas, repairs, phone, supplies) spend days each April manually categorizing them into IRS Schedule C lines in spreadsheets, risking errors, missed deductions, and audit triggers. Example: A rideshare driver with 300+ gas, maintenance, and phone receipts who has to manually map each to one of dozens of Schedule C lines, often miscategorizing or skipping valid deductions.

Who: Self-employed freelancers, gig workers, and small business owners who have CSV or JSON expense data but lack accounting software or the budget for premium tax tools. They need a simple way to map their expense data to IRS Schedule C categories before filing.

Today: They cope by manually importing CSV/JSON into spreadsheets, using basic filtering, or paying for cloud-based tax software that requires API keys and internet access. This hurts because it's time-consuming (hours to days of work), error-prone (wrong category selections), and produces incomplete deductions — people leave money on the table or increase audit risk.

Alternatives: 
1. QuickBooks Self-Employed / TurboTax Self-Employed — require subscription, API keys, cloud access, and push users into walled ecosystems; not offline-first; often overkill for simple Schedule C needs.
2. Manual spreadsheet with no guidance — no Schedule C category mapping, no duplicate detection, no year-end summary generation; pure manual labor with high error rates.

Why this wins: A focused, offline-first Python CLI that categorizes expense CSV/JSON directly into IRS Schedule C line items, totals each category, flags duplicate transactions, and writes a clean year-end summary text file for tax prep — no API keys, no cloud dependency, MIT-licensed, pytest-tested, and designed specifically for the Schedule C use case.

VERDICT: BUILD