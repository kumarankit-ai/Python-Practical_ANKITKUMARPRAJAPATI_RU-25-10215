# Ankit Kumar Prajapati
# ERP - RU-25-10215

class BankAccount:
    bank_name = "ABC Bank"
    total_accounts = 0

    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.__balance = balance
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount Deposited Successfully.")
        else:
            print("Invalid Amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid Amount.")
        elif amount > self.__balance:
            print("Insufficient Balance.")
        else:
            self.__balance -= amount
            print("Withdrawal Successful.")

    def transfer(self, other, amount):
        if amount <= 0:
            print("Invalid Amount.")
        elif amount > self.__balance:
            print("Insufficient Balance.")
        else:
            self.__balance -= amount
            other.__balance += amount
            print("Transfer Successful.")

    def get_balance(self):
        return self.__balance

    def display(self):
        print("\nAccount Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Balance:", self.__balance)

    @classmethod
    def show_bank(cls):
        print("Bank Name:", cls.bank_name)
        print("Total Accounts:", cls.total_accounts)

    @staticmethod
    def welcome():
        print("Welcome to ABC Bank!")


BankAccount.welcome()

accounts = {}

while True:
    print("\n--- Banking Menu ---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Display Account")
    print("7. Bank Information")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter account holder name: ")
        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            print("Account Already Exists.")
        else:
            accounts[acc_no] = BankAccount(name, acc_no)
            print("Account Created Successfully.")

    elif choice == "2":
        acc_no = input("Enter account number: ")
        if acc_no in accounts:
            amount = float(input("Enter deposit amount: "))
            accounts[acc_no].deposit(amount)
        else:
            print("Account Not Found.")

    elif choice == "3":
        acc_no = input("Enter account number: ")
        if acc_no in accounts:
            amount = float(input("Enter withdrawal amount: "))
            accounts[acc_no].withdraw(amount)
        else:
            print("Account Not Found.")

    elif choice == "4":
        sender = input("Enter sender account number: ")
        receiver = input("Enter receiver account number: ")

        if sender in accounts and receiver in accounts:
            amount = float(input("Enter transfer amount: "))
            accounts[sender].transfer(accounts[receiver], amount)
        else:
            print("Account Not Found.")

    elif choice == "5":
        acc_no = input("Enter account number: ")
        if acc_no in accounts:
            print("Balance:", accounts[acc_no].get_balance())
        else:
            print("Account Not Found.")

    elif choice == "6":
        acc_no = input("Enter account number: ")
        if acc_no in accounts:
            accounts[acc_no].display()
        else:
            print("Account Not Found.")

    elif choice == "7":
        BankAccount.show_bank()

    elif choice == "8":
        print("Thank You for Banking with Us!")
        break

    else:
        print("Invalid Choice!")