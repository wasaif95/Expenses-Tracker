expenses = []

while True:
    print("\n===== Expense Tracker=====")
    print("1. Add Expense")
    print("2. Show Expense")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Choose")

    if choice == "1":
        amount = float(input("Enter Expense:"))
        expenses.append(amount)
        print("Expense added")
    

    elif choice == "2":
        print("\nExpenses:")

        for expense in expenses:
            print(expense)
    

    elif choice == "3":
        print("Total:", sum(expenses))

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")