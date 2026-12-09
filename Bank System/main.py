"""
 Banking System: a simple menu-driven bank account program.
 by Ogunnorin Abdulrahman (Norin035)
 Github: github/Norin035

"""


class BankAccount:
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be greater than zero.")
            return
        self.balance += amount
        print(f"${amount:,.2f} has been deposited into your account!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be greater than zero.")
        elif amount > self.balance:
            print(f"Your balance is too low to withdraw ${amount:,.2f}.")
        else:
            self.balance -= amount
            print(f"${amount:,.2f} has been withdrawn from your account!")
        print(f"Total balance: ${self.balance:,.2f}")

    def withdraw_all(self):
        amount = self.balance
        self.balance = 0.0
        print(f"${amount:,.2f} has been withdrawn from your account (all!)")
        print(f"Total balance: ${self.balance:,.2f}")

    def check_balance(self):
        print(f"Your account balance is: ${self.balance:,.2f}")


def read_amount(prompt):
    """Ask for a number and keep asking until the input is valid."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    account = BankAccount()
    menu = (
        "\n===== Banking System =====\n"
        "1. Deposit\n"
        "2. Withdraw\n"
        "3. Withdraw all\n"
        "4. Check balance\n"
        "5. Exit\n"
    )
    while True:
        print(menu)
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            account.deposit(read_amount("Amount to deposit: $"))
        elif choice == "2":
            account.withdraw(read_amount("Amount to withdraw: $"))
        elif choice == "3":
            account.withdraw_all()
        elif choice == "4":
            account.check_balance()
        elif choice == "5":
            print("Thank you for banking with us. Goodbye!")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
