"""
BANKING MANAGEMENT SYSTEM
A beginner-friendly, menu-driven Python project.

Python concepts used:
- Variables, data types, input/output
- if/elif/else conditions
- while and for loops
- Functions
- Lists and dictionaries
- Exception handling
- File handling with JSON
- datetime and hashlib libraries

Run:
    python BankingSystem.py

The program automatically creates banking_data.json in the same folder
to save accounts and transactions between runs.

Educational project only. This is not suitable for real banking use.
"""

import json
import os
import hashlib
from datetime import datetime

DATA_FILE = "banking_data.json"


# -------------------- FILE HANDLING --------------------

def load_data():
    """Load saved accounts from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return {"accounts": []}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if "accounts" not in data or not isinstance(data["accounts"], list):
            return {"accounts": []}

        return data

    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read saved data. Starting with an empty database.")
        return {"accounts": []}


def save_data():
    """Save all account information to the JSON file."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except OSError:
        print("Error: Unable to save data. Check folder permissions.")


data = load_data()


# -------------------- HELPER FUNCTIONS --------------------

def hash_pin(pin):
    """Convert a PIN into a hash before saving it."""
    return hashlib.sha256(pin.encode("utf-8")).hexdigest()


def find_account(account_number):
    """Find and return an account using its account number."""
    for account in data["accounts"]:
        if account["account_number"] == account_number:
            return account
    return None


def get_amount(message):
    """Read and validate a positive money amount."""
    try:
        amount = float(input(message))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return None
        return round(amount, 2)
    except ValueError:
        print("Please enter a valid numeric amount.")
        return None


def add_transaction(account, transaction_type, amount, note=""):
    """Add a dated transaction to an account's transaction list."""
    transaction = {
        "type": transaction_type,
        "amount": round(amount, 2),
        "note": note,
        "date_time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    }
    account["transactions"].append(transaction)


def generate_account_number():
    """Generate the next account number."""
    if not data["accounts"]:
        return "100001"

    highest_number = max(
        int(account["account_number"]) for account in data["accounts"]
    )
    return str(highest_number + 1)


# -------------------- ACCOUNT OPERATIONS --------------------

def create_account():
    """Register a new customer account."""
    print("\n========== CREATE NEW ACCOUNT ==========")

    name = input("Enter full name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    phone = input("Enter 10-digit phone number: ").strip()
    if not phone.isdigit() or len(phone) != 10:
        print("Please enter a valid 10-digit phone number.")
        return

    while True:
        pin = input("Create a 4-digit PIN: ").strip()
        if pin.isdigit() and len(pin) == 4:
            break
        print("PIN must contain exactly 4 digits.")

    opening_balance = get_amount("Enter opening deposit (minimum ₹1): ₹")
    if opening_balance is None or opening_balance < 1:
        print("Opening deposit must be at least ₹1.")
        return

    account_number = generate_account_number()

    account = {
        "name": name,
        "phone": phone,
        "account_number": account_number,
        "pin_hash": hash_pin(pin),
        "balance": opening_balance,
        "transactions": []
    }

    add_transaction(account, "Opening Deposit", opening_balance,
                    "Account created")
    data["accounts"].append(account)
    save_data()

    print("\nAccount created successfully!")
    print("----------------------------------------")
    print(f"Account holder : {name}")
    print(f"Account number : {account_number}")
    print(f"Opening balance: ₹{opening_balance:.2f}")
    print("----------------------------------------")
    print("Please remember your account number and PIN.")


def login():
    """Log in a customer using account number and PIN."""
    print("\n============== CUSTOMER LOGIN ==============")
    account_number = input("Enter account number: ").strip()
    pin = input("Enter 4-digit PIN: ").strip()

    account = find_account(account_number)

    if account is None or account["pin_hash"] != hash_pin(pin):
        print("Invalid account number or PIN.")
        return

    print(f"\nWelcome, {account['name']}!")
    customer_menu(account)


def deposit_money(account):
    """Deposit money into the logged-in customer's account."""
    print("\n============== DEPOSIT MONEY ==============")
    amount = get_amount("Enter amount to deposit: ₹")

    if amount is None:
        return

    account["balance"] = round(account["balance"] + amount, 2)
    add_transaction(account, "Deposit", amount)
    save_data()

    print(f"₹{amount:.2f} deposited successfully.")
    print(f"Updated balance: ₹{account['balance']:.2f}")


def withdraw_money(account):
    """Withdraw money if the account has sufficient balance."""
    print("\n============== WITHDRAW MONEY ==============")
    amount = get_amount("Enter amount to withdraw: ₹")

    if amount is None:
        return

    if amount > account["balance"]:
        print("Insufficient balance. Withdrawal cancelled.")
        return

    account["balance"] = round(account["balance"] - amount, 2)
    add_transaction(account, "Withdrawal", amount)
    save_data()

    print(f"₹{amount:.2f} withdrawn successfully.")
    print(f"Remaining balance: ₹{account['balance']:.2f}")


def check_balance(account):
    """Display the current account balance."""
    print("\n============== ACCOUNT BALANCE ==============")
    print(f"Account holder : {account['name']}")
    print(f"Account number : {account['account_number']}")
    print(f"Available balance: ₹{account['balance']:.2f}")


def transfer_money(sender):
    """Transfer money from the logged-in account to another account."""
    print("\n============== MONEY TRANSFER ==============")
    receiver_number = input("Enter receiver's account number: ").strip()

    if receiver_number == sender["account_number"]:
        print("You cannot transfer money to your own account.")
        return

    receiver = find_account(receiver_number)
    if receiver is None:
        print("Receiver account not found.")
        return

    amount = get_amount("Enter amount to transfer: ₹")
    if amount is None:
        return

    if amount > sender["balance"]:
        print("Insufficient balance. Transfer cancelled.")
        return

    sender["balance"] = round(sender["balance"] - amount, 2)
    receiver["balance"] = round(receiver["balance"] + amount, 2)

    add_transaction(sender, "Transfer Sent", amount,
                    f"Transferred to account {receiver_number}")
    add_transaction(receiver, "Transfer Received", amount,
                    f"Received from account {sender['account_number']}")

    save_data()

    print("Transfer completed successfully!")
    print(f"Transferred: ₹{amount:.2f}")
    print(f"Receiver: {receiver['name']}")
    print(f"Remaining balance: ₹{sender['balance']:.2f}")


def show_transaction_history(account):
    """Display all transactions for the logged-in account."""
    print("\n============== TRANSACTION HISTORY ==============")

    transactions = account["transactions"]

    if not transactions:
        print("No transactions available.")
        return

    for number, transaction in enumerate(transactions, start=1):
        print(f"\nTransaction {number}")
        print(f"Type      : {transaction['type']}")
        print(f"Amount    : ₹{transaction['amount']:.2f}")
        print(f"Details   : {transaction['note'] or 'N/A'}")
        print(f"Date/Time : {transaction['date_time']}")


def view_profile(account):
    """Display the logged-in customer's details."""
    print("\n============== CUSTOMER PROFILE ==============")
    print(f"Name           : {account['name']}")
    print(f"Phone number   : {account['phone']}")
    print(f"Account number : {account['account_number']}")
    print(f"Balance        : ₹{account['balance']:.2f}")


def change_pin(account):
    """Change the customer's account PIN."""
    print("\n============== CHANGE PIN ==============")
    current_pin = input("Enter current PIN: ").strip()

    if hash_pin(current_pin) != account["pin_hash"]:
        print("Incorrect current PIN.")
        return

    new_pin = input("Enter new 4-digit PIN: ").strip()
    if not new_pin.isdigit() or len(new_pin) != 4:
        print("New PIN must contain exactly 4 digits.")
        return

    confirm_pin = input("Confirm new PIN: ").strip()
    if new_pin != confirm_pin:
        print("PINs do not match. PIN was not changed.")
        return

    account["pin_hash"] = hash_pin(new_pin)
    save_data()
    print("PIN changed successfully.")


# -------------------- MENUS --------------------

def customer_menu(account):
    """Show banking options after successful login."""
    while True:
        print("\n============================================")
        print("              CUSTOMER MENU")
        print("============================================")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. Transfer Money")
        print("5. Transaction History")
        print("6. View Profile")
        print("7. Change PIN")
        print("8. Logout")
        print("============================================")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            deposit_money(account)
        elif choice == "2":
            withdraw_money(account)
        elif choice == "3":
            check_balance(account)
        elif choice == "4":
            transfer_money(account)
        elif choice == "5":
            show_transaction_history(account)
        elif choice == "6":
            view_profile(account)
        elif choice == "7":
            change_pin(account)
        elif choice == "8":
            print("You have been logged out successfully.")
            break
        else:
            print("Invalid choice. Please select from 1 to 8.")


def main():
    """Main function that starts the Banking Management System."""
    print("\n")
    print("**********************************************")
    print("*                                            *")
    print("*        PYTHON BANKING MANAGEMENT SYSTEM    *")
    print("*                                            *")
    print("**********************************************")

    while True:
        print("\n=============== MAIN MENU ===============")
        print("1. Create New Account")
        print("2. Customer Login")
        print("3. Exit")
        print("=========================================")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            create_account()
        elif choice == "2":
            login()
        elif choice == "3":
            print("\nThank you for using our Banking Management System!")
            print("Have a great day.")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
