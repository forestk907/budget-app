# Budget App

A simple command-line budget planner that lets you enter your monthly income and expenses, then displays a summary of your finances.

## Usage

```
python budget.py
```

## Features

- Enter your monthly income
- Add any number of expense categories with custom names
- View an itemized budget summary showing:
  - All expenses listed alphabetically
  - Total expenses
  - Remaining balance (or how much over budget you are)
  - Percentage of income remaining

## Requirements

Python 3.x — no third-party packages needed.

## Example

```
=== Monthly Budget Planner ===

Enter your monthly income: $4500

Enter your expenses (leave category name blank to finish):
  Category name: Rent
  Amount for 'Rent': $1200
  Category name: Groceries
  Amount for 'Groceries': $350
  Category name:

=============================================
           MONTHLY BUDGET SUMMARY
=============================================
Monthly Income:                    $  4500.00
---------------------------------------------
Expenses:
  Groceries                        $   350.00
  Rent                             $  1200.00
---------------------------------------------
Total Expenses:                    $  1550.00
=============================================
  Remaining Balance:               $  2950.00
=============================================

  You have $2950.00 (65.6% of income) left over.
```
