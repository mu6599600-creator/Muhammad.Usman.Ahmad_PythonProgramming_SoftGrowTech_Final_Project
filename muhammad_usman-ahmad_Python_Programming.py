import json
import os

FILE_NAME = "usman_expenses.json"

print("Personal Expense Tracker")
print("Developed by: Muhammad Usman Ahmad")
print("-----------------------------------")

# Load data
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save data
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file)

# Add new record
def add_record(data):
    entry_type = input("Enter type (income/expense): ")
    amount = float(input("Enter amount: "))
    category = input("Enter category (food, travel, salary etc): ")

    record = {
        "type": entry_type,
        "amount": amount,
        "category": category
    }

    data.append(record)
    save_data(data)
    print("Record added successfully!")

# Show summary
def show_summary(data):
    total_income = 0
    total_expense = 0

    for record in data:
        if record["type"] == "income":
            total_income += record["amount"]
        else:
            total_expense += record["amount"]

    print("\n------ Financial Summary ------")
    print("Total Income:", total_income)
    print("Total Expense:", total_expense)
    print("Current Balance:", total_income - total_expense)

# Main menu
def main():
    data = load_data()

    while True:
        print("\nMenu")
        print("1. Add Record")
        print("2. Show Summary")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_record(data)
        elif choice == "2":
            show_summary(data)
        elif choice == "3":
            print("Thank you for using Muhammad Usman Ahmad's Expense Tracker")
            break
        else:
            print("Invalid choice. Try again.")

main()