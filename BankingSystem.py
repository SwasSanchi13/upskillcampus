"""
Banking System
--------------
A beginner-friendly Python project using:
- Variables and data types
- Input and output
- if/elif/else conditions
- while and for loops
- Functions
- Dictionaries and lists
- Exception handling (try/except)
- The built-in datetime library

Run this file using: python BankingSystem.py
"""

from datetime import datetime


# Account details are stored in a dictionary.
account = {
    "name": "",
    "account_number": "",
    "balance": 0.0,
    "transactions": []
}


def create_account():
    """Collect the customer's details and create an account."""
    print("\n========== CREATE ACCOUNT ==========")

    name = input("Enter your full name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    account_number = input("Create an account number: ").strip()

    if not account_number.isdigit():
        print("Account number must contain digits only.")
        return

    if account["account_number"]:
        print("An account has already been created in this session.")
        return

    account["name"] = name
    account["account_number"] = account_number

    while True:
        try:
            opening_balance = float(input("Enter opening balance (minimum ₹0): ₹"))
            if opening_balance < 0:
                print("Opening balance cannot be negative.")
            else:
                account["balance"] = opening_balance
                break
        except ValueError:
            print("Please enter a valid number.")

    add_transaction("Account created", opening_balance)
    print(f"\nAccount created successfully. Welcome, {account['name']}!")


def add_transaction(transaction_type, amount):
    """Add a transaction with its date and time to the history."""
    transaction = {
        "type": transaction_type,
        "amount": amount,
        "date_time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    }
    account["transactions"].append(transaction)


def check_account():
    """Check whether an account has been created."""
    if not account["account_number"]:
        print("\nPlease create an account first.")
        return False
    return True


def deposit_money():
    """Add money to the account."""
    if not check_account():
        return

    print("\n========== DEPOSIT MONEY ==========")

    try:
        amount = float(input("Enter amount to deposit: ₹"))

        if amount <= 0:
            print("Deposit amount must be greater than zero.")
        else:
            account["balance"] += amount
            add_transaction("Deposit", amount)
            print(f"₹{amount:.2f} deposited successfully.")
            print(f"Available balance: ₹{account['balance']:.2f}")

    except ValueError:
        print("Invalid input. Please enter a numeric amount.")


def withdraw_money():
    """Withdraw money if sufficient balance is available."""
    if not check_account():
        return

    print("\n========== WITHDRAW MONEY ==========")

    try:
        amount = float(input("Enter amount to withdraw: ₹"))

        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
        elif amount > account["balance"]:
            print("Insufficient balance.")
        else:
            account["balance"] -= amount
            add_transaction("Withdrawal", amount)
            print(f"₹{amount:.2f} withdrawn successfully.")
            print(f"Available balance: ₹{account['balance']:.2f}")

    except ValueError:
        print("Invalid input. Please enter a numeric amount.")


def check_balance():
    """Display the account balance."""
    if not check_account():
        return

    print("\n========== ACCOUNT BALANCE ==========")
    print(f"Account holder : {account['name']}")
    print(f"Account number : {account['account_number']}")
    print(f"Balance        : ₹{account['balance']:.2f}")


def show_transaction_history():
    """Display all transactions using a for loop."""
    if not check_account():
        return

    print("\n========== TRANSACTION HISTORY ==========")

    if not account["transactions"]:
        print("No transactions found.")
        return

    for number, transaction in enumerate(account["transactions"], start=1):
        print(f"\nTransaction {number}")
        print(f"Type      : {transaction['type']}")
        print(f"Amount    : ₹{transaction['amount']:.2f}")
        print(f"Date/Time : {transaction['date_time']}")


def main():
    """Display the menu and run the banking system."""
    print("======================================")
    print("          PYTHON BANKING SYSTEM")
    print("======================================")

    while True:
        print("\n--------------- MAIN MENU ---------------")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. View Transaction History")
        print("6. Exit")
        print("-----------------------------------------")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            create_account()
        elif choice == "2":
            deposit_money()
        elif choice == "3":
            withdraw_money()
        elif choice == "4":
            check_balance()
        elif choice == "5":
            show_transaction_history()
        elif choice == "6":
            print("\nThank you for using the Python Banking System!")
            print("Have a nice day.")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 6.")


# Start the program only when this file is run directly.
if __name__ == "__main__":
    main()
