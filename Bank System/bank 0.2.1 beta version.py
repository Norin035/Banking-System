''' 
    I've hardly started work yet, I'mma need new ideas.... 
    
    '''


class BankAccount():
    def __init__(self):
        self.is_alert = True
        self.balance = 0

    def deposit(self):
        while self.is_alert:
            print(f"Your balance is ${self.balance}")
            deposit = input("How much do you want to transfer into your account?: ")
            if deposit.isdigit():
                deposit = int(deposit)
                self.balance += deposit
                self.is_alert = False
            else:
                print("input error!, enter a valid number (no commas and symbols allowed)")
                self.is_alert = False
                self.is_alert = True

        print(f'${deposit} has been transfer into your account!') 
        print(f"Your total balance is ${self.balance}.")     


acc = BankAccount()
acc.deposit()
