# Advanced Bank Management System (No File Handling)

class BankAccount:
    def __init__(self, acc_no, name, pin, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.pin = pin
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited Rs {amount}")
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if amount <= self.balance and amount > 0:
            self.balance -= amount
            self.transactions.append(f"Withdrawn Rs {amount}")
            print("Withdrawal successful!")
        else:
            print("Insufficient balance or invalid amount!")

    def show_balance(self):
        print(f"Current Balance: Rs {self.balance}")

    def transfer(self, receiver, amount):
        if amount <= self.balance and amount > 0:
            self.balance -= amount
            receiver.balance += amount
            self.transactions.append(f"Transferred Rs {amount} to Acc {receiver.acc_no}")
            receiver.transactions.append(f"Received Rs {amount} from Acc {self.acc_no}")
            print("Transfer successful!")
        else:
            print("Transfer failed!")

    def show_transactions(self):
        print("Transaction History:")
        if not self.transactions:
            print("No transactions yet.")
        for t in self.transactions:
            print("-", t)

    def change_pin(self, old_pin, new_pin):
        if self.pin == old_pin:
            self.pin = new_pin
            print("PIN changed successfully!")
        else:
            print("Incorrect old PIN!")


class BankSystem:
    def __init__(self):
        self.accounts = {}

    def create_account(self):
        acc_no = input("Enter new account number: ")
        if acc_no in self.accounts:
            print("Account already exists!")
            return
        name = input("Enter account holder name: ")
        pin = input("Set 4-digit PIN: ")
        self.accounts[acc_no] = BankAccount(acc_no, name, pin)
        print("Account created successfully!")

    def login(self):
        acc_no = input("Enter account number: ")
        pin = input("Enter PIN: ")
        account = self.accounts.get(acc_no)

        if account and account.pin == pin:
            print(f"\nWelcome {account.name}")
            self.account_menu(account)
        else:
            print("Invalid login details!")

    def account_menu(self, account):
        while True:
            print("\n--- Account Menu ---")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Transfer Money")
            print("5. Transaction History")
            print("6. Change PIN")
            print("7. Logout")

            choice = input("Choose option: ")

            if choice == "1":
                amount = float(input("Enter amount: "))
                account.deposit(amount)

            elif choice == "2":
                amount = float(input("Enter amount: "))
                account.withdraw(amount)

            elif choice == "3":
                account.show_balance()

            elif choice == "4":
                to_acc = input("Enter receiver account number: ")
                if to_acc in self.accounts:
                    amount = float(input("Enter amount: "))
                    account.transfer(self.accounts[to_acc], amount)
                else:
                    print("Receiver account not found!")

            elif choice == "5":
                account.show_transactions()

            elif choice == "6":
                old = input("Enter old PIN: ")
                new = input("Enter new PIN: ")
                account.change_pin(old, new)

            elif choice == "7":
                print("Logged out successfully!")
                break

            else:
                print("Invalid option!")


# Main Program
bank = BankSystem()

while True:
    print("\n==== BANK MANAGEMENT SYSTEM ====")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    option = input("Select option: ")

    if option == "1":
        bank.create_account()

    elif option == "2":
        bank.login()

    elif option == "3":
        print("Thank you for using our bank system!")
        break

    else:
        print("Invalid selection!")
