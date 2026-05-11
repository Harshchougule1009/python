
expenses = [("Food", 300, "Lunch")]
budgets = [("Food", 600)]

def add_expense():
    category = input("Enter category: ").title()
    amount = int(input("Enter amount: "))
    description = input("Enter description: ")

    expense = (category, amount, description)
    expenses.append(expense)
    print("Expense added ")

def set_budget():
    category = input("Enter category: ").title()
    amount = int(input("Enter budget amount: "))

    
    for b in budgets:
        if b[0] == category:
            budgets.remove(b)
            break

    budgets.append((category, amount))
    print("Budget set ")

def show_summary():
    categories = set()

    for exp in expenses:
        categories.add(exp[0])

    for cat in categories:
        total = 0

        for exp in expenses:
            if exp[0] == cat:
                total += exp[1]

        print(f"\n{cat} - Total Spent: {total}")

        for b in budgets:
            if b[0] == cat and total > b[1]:
                print(" Warning: Over Budget!")

def show_total_expense():
    total = 0
    for exp in expenses:
        total += exp[1]

    print("\n Total Expense:", total)

while True:
    print("\n1. Add Expense")
    print("2. Set Budget")
    print("3. Show Summary")
    print("4. Show Total Expense")
    print("5. Exit")

    choice = input("Enter choice: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        set_budget()
    elif choice == "3":
        show_summary()
    elif choice == "4":
        show_total_expense()
    elif choice == "5":
        print("Goodbye !!!!!!!!")
        break
    else:
        print("Invalid choice ")