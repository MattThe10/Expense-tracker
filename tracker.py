import calendar
from datetime import datetime

from expense import Expense

def main():
    budget = 2000
    expense_file_path = 'expenses.csv'
    expense = get_user_expense()
    save_expense_to_file(expense, expense_file_path)
    summarize_expenses(expense_file_path, budget)


def get_user_expense():
    expense_name = input("Enter expense name: ")
    expense_amount = float(input("Enter expense amount: "))

    expense_categories = ["Food", "Home", "Work", "Fun", "Misc"]

    while True:
        print("Select a category: ")
        for index, category in enumerate(expense_categories):
            print(f" {index + 1}. {category}")
        value_range =  f"[1 - {len(expense_categories)}]"
        selected_index = int(input(f"Enter a category number: {value_range}: ")) - 1

        if selected_index in range(len(expense_categories)):
            selected_category = expense_categories[selected_index]
            new_expense = Expense(expense_name,expense_amount, selected_category)
            return new_expense
        else:
            print("Invalid category, try again.")


def save_expense_to_file(expense: Expense,expense_file_path):
    print(f"Saving user expense {expense}")
    with open(expense_file_path, 'a') as f:
        f.write(f"{expense.name}, {expense.amount}, {expense.category}\n")


def summarize_expenses(expense_file_path, budget):
    print("Getting summary expense")
    expenses = []
    with open(expense_file_path, "r") as f:
        lines = f.readlines()
        for line in lines:
            expense_name, expense_amount, expense_category = line.strip().split(",")
            line_expense = Expense(expense_name, float(expense_amount), expense_category)
            expenses.append(line_expense)
    amount_by_category = {}
    for expense in expenses:
        key = expense.category
        if key in amount_by_category:
            amount_by_category[key] += expense.amount
        else:
            amount_by_category[key] = expense.amount
    for key, amount in amount_by_category.items():
        print(f"   {key}: ${amount:.2f}")

    total_spent = sum([ex.amount for ex in expenses])
    print(f"Total spent: ${total_spent}")

    remaining_budget = budget - total_spent
    print(f"Remaining budget: ${remaining_budget}")

    now = datetime.now()
    days_in_month = calendar.monthrange(now.year, now.month)[1]
    remaining_days = days_in_month - now.day

    daily_budget = remaining_budget / remaining_days
    print(f"Daily budget: ${daily_budget:.2f}")

if __name__ == '__main__':
    main()

