my_expenses = []
total_spent = 0.0

def add_expense(amount):
    global total_spent
    my_expenses.append(amount)
    total_spent = total_spent + amount
    print("-" * 30)
    print(f"Expense added: ${amount:.2f}")
    print(f"Total spent: ${total_spent:.2f}")
    print("-" * 30)

def view_summary():
    print("-" * 30)
    print("EXPENSE SUMMARY")
    print("-" * 30)
    if not my_expenses:
        print("No expenses recorded yet.")
    else:
        print(f"Number of transactions: {len(my_expenses)}")
        print(f"Total amount spent: ${total_spent:.2f}")
        print("-" * 30)
        print("Individual transactions:")
        for index, amount in enumerate(my_expenses, start=1):
            print(f"{index}. ${amount:.2f}")
    print("-" * 30)

def main():
    print("Expense Tracker Application is running...")
    print("-" * 30)
    print("Enter expense amounts to add them up.")
    print("Type 'done' or 'quit' to exit.")
    print("-" * 30)

    while True:
        print("\nMenu:")
        print("1. Add an expense")
        print("2. View summary")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            user_input = input("Enter expense amount: ").strip()
            
            if user_input.lower() == 'done' or user_input.lower() == 'quit':
                print("\n" + "=" * 30)
                print("EXECUTION HALTED VIA SENTINEL")
                print("=" * 30)
                break
            
            try:
                expense = float(user_input)
                if expense < 0:
                    print("Invalid: Expense cannot be negative. Try again.")
                else:
                    add_expense(expense)
            except ValueError:
                print("Invalid input. Please enter a number or type 'done'.")
        
        elif choice == '2':
            view_summary()
        
        elif choice == '3':
            print("-" * 30)
            print(f"FINAL TOTAL: ${total_spent:.2f}")
            print("That's it. Fin!")
            print("-" * 30)
            break
        
        else:
            print("Enter a valid choice: 1, 2, or 3. Thank you!")

if __name__ == "__main__":
    main()