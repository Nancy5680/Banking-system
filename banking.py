import json
import os

DATA_FILE = "accounts.json"

# Load data from file
def load_accounts():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

# Save data to file
def save_accounts(accounts):
    with open(DATA_FILE, "w") as f:
        json.dump(accounts, f, indent=4)

# Main Banking System
class BankingSystem:
    def __init__(self):
        self.accounts = load_accounts()

    def create_account(self, acc_no, name, balance=0):
        if acc_no in self.accounts:
            print("❌ Account already exists.")
        else:
            self.accounts[acc_no] = {"name": name, "balance": balance}
            save_accounts(self.accounts)
            print("✅ Account created successfully!")

    def deposit(self, acc_no, amount):
        if acc_no in self.accounts:
            self.accounts[acc_no]["balance"] += amount
            save_accounts(self.accounts)
            print(f"✅ Deposited {amount}. New Balance: {self.accounts[acc_no]['balance']}")
        else:
            print("❌ Account not found.")

    def withdraw(self, acc_no, amount):
        if acc_no in self.accounts:
            if self.accounts[acc_no]["balance"] >= amount:
                self.accounts[acc_no]["balance"] -= amount
                save_accounts(self.accounts)
                print(f"✅ Withdrawn {amount}. Remaining Balance: {self.accounts[acc_no]['balance']}")
            else:
                print("❌ Insufficient funds.")
        else:
            print("❌ Account not found.")

    def check_balance(self, acc_no):
        if acc_no in self.accounts:
            acc = self.accounts[acc_no]
            print(f"👤 {acc['name']} | 💳 Balance: {acc['balance']}")
        else:
            print("❌ Account not found.")


# Run Demo
if __name__ == "__main__":
    bank = BankingSystem()
    bank.create_account("101", "Nancy", 500)
    bank.deposit("101", 200)
    bank.withdraw("101", 100)
    bank.check_balance("101")
  if __name__ == "__main__":
    bank = BankingSystem()

    while True:
        print("\n--- Banking System Menu ---")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            acc_no = input("Enter Account Number: ")
            name = input("Enter Name: ")
            bank.create_account(acc_no, name)
        elif choice == "2":
            acc_no = input("Enter Account Number: ")
            amount = float(input("Enter Amount to Deposit: "))
            bank.deposit(acc_no, amount)
        elif choice == "3":
            acc_no = input("Enter Account Number: ")
            amount = float(input("Enter Amount to Withdraw: "))
            bank.withdraw(acc_no, amount)
        elif choice == "4":
            acc_no = input("Enter Account Number: ")
            bank.check_balance(acc_no)
        elif choice == "5":
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice. Try again.")
