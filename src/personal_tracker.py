def get_expense(category_name):
    """Take expense input for one category, validate it's non-negative."""
    while True:
        try:
            amount = float(input(f"Enter expense for {category_name}: Rs."))
            if amount < 0:
                print("Expense cannot be negative. Try again.")
                continue
            return amount
        except ValueError:
            print("Invalid input. Please enter a number.")


def classify_saving(saving_percent):
    """Decision-based classification of saving percent."""
    if saving_percent > 30:
        return "Healthy Saving"
    elif saving_percent >= 10 and saving_percent <= 30:
        return "Good Saving"
    else:
        return "Critical Saving"


def main():
    print("===== Personal Expense Tracker =====\n")

    # Income input
    while True:
        try:
            income = float(input("Enter your monthly income: Rs."))
            if income <= 0:
                print("Income must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number.")

    # Expense categories (extendable list)
    categories = ["Food", "Transport", "Rent", "Entertainment", "Others"]
    print("\nEnter your expenses below:")

    total_expense = 0.0
    expense_breakdown = {}

    for cat in categories:
        amt = get_expense(cat)
        expense_breakdown[cat] = amt
        total_expense += amt

    # Core calculation
    total_saving = income - total_expense
    saving_percent = (total_saving / income) * 100

    # Classification (Decision-based)
    result = classify_saving(saving_percent)

    # Report
    print("\n===== Expense Summary =====")
    for cat, amt in expense_breakdown.items():
        print(f"{cat:15s}: Rs.{amt:.2f}")

    print("-" * 30)
    print(f"{'Total Income':15s}: Rs.{income:.2f}")
    print(f"{'Total Expense':15s}: Rs.{total_expense:.2f}")
    print(f"{'Total Saving':15s}: Rs.{total_saving:.2f}")
    print(f"{'Saving Percent':15s}: {saving_percent:.2f}%")
    print(f"{'Classification':15s}: {result}")


if __name__ == "__main__":
    main()
