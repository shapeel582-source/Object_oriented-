
class BankAccount:
    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self._balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self.transactions.append(f"Deposited: Rs.{amount}")
            print("Deposit successful!")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            self.transactions.append(f"Withdrawn: Rs.{amount}")
            print("Withdrawal successful!")
        else:
            print("Insufficient balance or invalid amount")

    def check_balance(self):
        print("Current Balance:", self._balance)

    def transaction_history(self):
        print("\nTransaction History:")
        for transaction in self.transactions:
            print(transaction)


class SavingsAccount(BankAccount):
    def account_type(self):
        return "Savings Account"


def main():
    print("WELCOME TO PYTHON BANKING SYSTEM")

    name = input("Enter your name: ")
    account_number = input("Enter account number: ")

    account = SavingsAccount(name, account_number)

    print("\nAccount created successfully!")
    print("Account Holder:", account.name)
    print("Account Type:", account.account_type())

    while True:
        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            amount = float(input("Enter deposit amount: "))
            account.deposit(amount)

        elif choice == "2":
            amount = float(input("Enter withdrawal amount: "))
            account.withdraw(amount)

        elif choice == "3":
            account.check_balance()

        elif choice == "4":
            account.transaction_history()

        elif choice == "5":
            print("Thank you for using Python Banking System!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
