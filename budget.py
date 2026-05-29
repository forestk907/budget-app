def get_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Please enter a positive number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_expenses():
    expenses = {}
    print("\nEnter your expenses (leave category name blank to finish):")
    while True:
        category = input("  Category name: ").strip()
        if not category:
            break
        amount = get_float(f"  Amount for '{category}': $")
        expenses[category] = expenses.get(category, 0) + amount
    return expenses


def print_summary(income, expenses):
    total_expenses = sum(expenses.values())
    balance = income - total_expenses

    col = 32
    print("\n" + "=" * 45)
    print("           MONTHLY BUDGET SUMMARY")
    print("=" * 45)
    print(f"{'Monthly Income:':<{col}} ${income:>10.2f}")
    print("-" * 45)

    if expenses:
        print("Expenses:")
        for category, amount in sorted(expenses.items()):
            print(f"  {category:<{col - 2}} ${amount:>10.2f}")
        print("-" * 45)
        print(f"{'Total Expenses:':<{col}} ${total_expenses:>10.2f}")
    else:
        print("  No expenses entered.")
        print("-" * 45)

    print("=" * 45)
    label = "Remaining Balance:" if balance >= 0 else "Over Budget By:"
    print(f"{'  ' + label:<{col}} ${abs(balance):>10.2f}")
    print("=" * 45)

    if balance < 0:
        print(f"\n  Warning: You are ${abs(balance):.2f} over budget!")
    elif balance == 0:
        print("\n  Budget is exactly balanced.")
    else:
        pct = (balance / income) * 100 if income > 0 else 0
        print(f"\n  You have ${balance:.2f} ({pct:.1f}% of income) left over.")


def main():
    print("=== Monthly Budget Planner ===")
    income = get_float("\nEnter your monthly income: $")
    expenses = get_expenses()
    print_summary(income, expenses)


if __name__ == "__main__":
    main()
