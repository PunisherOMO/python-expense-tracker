# Expense Tracker Program
# This program allows a user to enter expenses and calculates totals and averages

def get_expenses():
    # Create an empty list to store expenses
    expenses = []

    print("Expense Tracker")
    print("Enter your expenses one at a time.")
    print("Type 'done' when finished.\n")

    while True:
        user_input = input("Enter expense amount: ")

        # Check if the user wants to stop entering expenses
        if user_input.lower() == "done":
            break

        # Validate numeric input
        if user_input.replace('.', '', 1).isdigit():
            expense = float(user_input)
            expenses.append(expense)
        else:
            print("Invalid input. Please enter a number or 'done'.")

    return expenses


def calculate_total(expenses):
    total = sum(expenses)
    return total


def calculate_average(expenses):
    if len(expenses) == 0:
        return 0
    average = sum(expenses) / len(expenses)
    return average


def main():
    expenses = get_expenses()

    if len(expenses) == 0:
        print("\nNo expenses were entered.")
    else:
        total = calculate_total(expenses)
        average = calculate_average(expenses)

        print("\nExpense Summary")
        print("----------------")
        print(f"Number of expenses: {len(expenses)}")
