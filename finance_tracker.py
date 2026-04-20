print (" RUNNING NEW CODE")
import csv
import pandas as pd
import matplotlib.pyplot as plt


# Add Expense
def add_expense():
    amount = input("Enter expense amount: ")
    category = input("Enter category (Food/Travel/Shopping/etc): ")
    description = input("Enter description: ")

    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([amount, category, description])

    print("Expense added successfully!")


# View Expenses
def view_expenses():
    try:
        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("No expenses recorded yet.")


# Show Chart
def show_chart():
    try:
        data = pd.read_csv("expenses.csv", names=["Amount", "Category", "Description"])
        data["Amount"] = data["Amount"].astype(float)

        category_total = data.groupby("Category")["Amount"].sum()

        category_total.plot(kind="bar")

        plt.title("Expenses by Category")
        plt.xlabel("Category")
        plt.ylabel("Total Spending")

        plt.show()

    except:
        print("No data to show yet.")


# Monthly Summary
def monthly_summary():
    try:
        data = pd.read_csv("expenses.csv", names=["Amount", "Category", "Description"])
        data["Amount"] = data["Amount"].astype(float)

        total = data["Amount"].sum()

        print("\nTotal spending:", int(total))

        category_total = data.groupby("Category")["Amount"].sum()

        print("\nSpending by category:")

        for category, amount in category_total.items():
            print(category, ":", int(amount))

    except:
        print("No data available.")


# Menu Loop
while True:
    print("\n--- Personal Finance Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Chart")
    print("4. Monthly Summary")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        show_chart()

    elif choice == "4":
        monthly_summary()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")