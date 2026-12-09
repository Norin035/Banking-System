
class BankAccount():
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        print('Deposit page:')
        self.balance += amount
        print(f"${amount} has been deposited into your account!")

    def withdraw(self, amount):
        print('Withdraw page:')
        if amount == 'all':
            amount = self.balance
            self.balance -= amount
            print(f"${amount} has been withdrawn from your account (All!)")
            print(f"Total Balance: ${self.balance}")
            
        else:
            if self.balance >= amount:
                self.balance -= amount
                print(f"${amount} has been withdrawn from your account!")
                print(f"Total Balance: ${self.balance}")

            else:
                print(f"Your account balance is too low to withdraw ${amount} from it.")

    def check_balance(self):
        print('Balance page:')
        print(f"Your account balance is: ${self.balance}")


acc = BankAccount()
acc.check_balance()

acc.deposit(1000)
acc.check_balance()

acc.withdraw(10000)
acc.check_balance()

acc.withdraw(100)

acc.withdraw('all')
