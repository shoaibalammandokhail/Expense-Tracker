"""Project 2: Expense Tracker"""


def get_expense_input(prompt="Enter expense amount (or 'quit' to finish): "):
    while True:
        raw_value = input(prompt).strip()

        # Sentinel path: user wants to stop
        if raw_value.lower() in ("quit", "q", "exit"):
            return None

        # Gatekeeper: validate the raw string before it enters the system
        try:
            expense = float(raw_value)
        except ValueError:
            print("  Invalid input. Please enter a number (e.g. 100, 50.5) or 'quit'.")
            continue

        # Extra guard: reject negative expenses
        if expense < 0:
            print(" Expense cannot be negative. Try again.")
            continue

        return expense


def run_expense_tracker():

    total = 0.0          # Initialization (Memory) - lives OUTSIDE the loop
    expense_count = 0    # Track how many valid expenses were entered
    history = []          # Optional: keep a record of each transaction

    print("=" * 50)
    print("        DECODELABS EXPENSE TRACKER")
    print("=" * 50)
    print("Enter each expense one at a time.")
    print("Type 'quit' when you're done.\n")

    while True:
        new_expense = get_expense_input()

        # Kill switch: sentinel value received, break the loop
        if new_expense is None:
            break

        # Accumulator Pattern: State(new) = State(old) + Input
        total += new_expense
        expense_count += 1
        history.append(new_expense)

        print(f"  Added ${new_expense:.2f}  |  Running total: ${total:.2f}\n")

    display_summary(total, expense_count, history)


def display_summary(total, expense_count, history):
    print("\n" + "=" * 50)
    print("               FINAL SUMMARY")
    print("=" * 50)

    if expense_count == 0:
        print("No expenses were recorded.")
    else:
        print("Transactions:")
        for i, amount in enumerate(history, start=1):
            print(f"  {i}. ${amount:.2f}")
        print("-" * 50)
        print(f"Total Expenses Entered : {expense_count}")
        print(f"FINAL TOTAL SPENT       : ${total:.2f}")

    print("=" * 50)
    print("Thank you for using DecodeLabs Expense Tracker!")


if __name__ == "__main__":
    run_expense_tracker()
