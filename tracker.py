# Expense Tracker - Installment 7
# Author: John Michael Malate
# Remembers expenses and never crashes.


def print_banner():
    """Print the title banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Say goodbye and print the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: John Michael Malate | Installment 7")
    print("=" * 40)


def ask_number(prompt):
    """Ask until the user types a number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def calculate_tax(subtotal, tax_percent):
    """Return the tax on the subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message about how big an expense is."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def load_expenses():
    """Return the expenses saved in expenses.csv."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                if line.strip() == "":
                    continue
                parts = line.strip().split(",")
                expense = {"item": parts[0], "amount": float(parts[1]), "category": parts[2]}
                expenses.append(expense)
    except FileNotFoundError:
        print("No saved expenses yet.")
        return expenses
    print(f"Loaded {len(expenses)} saved expenses.")
    return expenses


def save_expenses(expenses):
    """Write every expense to expenses.csv."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def add_expense(expenses):
    """Ask for one expense, add it to the list, and save."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print("  " + size_message(amount))
    save_expenses(expenses)


def show_expenses(expenses):
    """Print every expense as a numbered list."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Print the totals and the budget verdict."""
    subtotal = 0
    count = 0
    for expense in expenses:
        subtotal += expense["amount"]
        count += 1
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")
    if total > budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the expense tracker."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")
    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()  