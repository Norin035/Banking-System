# Banking-System
A menu-driven banking program written in Python using object-oriented programming. A BankAccount class stores the balance and provides methods to deposit, withdraw and check it, while a simple terminal menu lets the user choose what to do.

I built the first version in March 2025 to practise classes and methods, then upgraded it with an interactive menu and input validation.

##Features
- Deposit money into the account
- Withdraw a chosen amount, or withdraw all of the balance
- Check balance at any time
- Overdraft protection: withdrawals larger than the balance are refused
- Input validation: negative or zero amounts and non-numeric input are rejected without crashing
- Interactive menu that keeps running until the user chooses Exit

##Technologies
- Python 3 (no external libraries)
- Concepts Practised
- Classes, objects and the __init__ method
- Methods that change and read an object's state (self.balance)
- Conditional logic (if / elif / else)
- Loops (while True) for a menu that repeats
- Error handling with try / except
- Separating the account logic from the user interface
- f-strings for formatted output

###How to Run
1. Install Python 3.
2. Clone this repository:
```bash
git clone https://github.com/Norin035/Banking-System.git
cd Banking-System
```
3. Run the program (replace main.py with your file name if it is different):
```bash
python main.py
```

###Example Session

**===== Banking System =====**
1. Deposit
2. Withdraw
3. Withdraw all
4. Check balance
5. Exit

Choose an option (1-5): 1

Amount to deposit: $1000

$1,000.00 has been deposited into your account!

Choose an option (1-5): 2

Amount to withdraw: $10000

Your balance is too low to withdraw $10,000.00.

Total balance: $1,000.00

Choose an option (1-5): 2

Amount to withdraw: $100

$100.00 has been withdrawn from your account!

Total balance: $900.00

Choose an option (1-5): 3

$900.00 has been withdrawn from your account (all!)

Total balance: $0.00

Choose an option (1-5): 5

Thank you for banking with us. Goodbye!

##What I Learned

- How to design a class that keeps data together with the actions that use it

- How to protect a program from invalid input and unexpected user behaviour

- How to test a program by trying normal and unusual cases, such as overdrawing or typing letters instead of numbers

##Planned Improvements

1. Support multiple accounts with a PIN

2. Save data to a file so the balance is kept between runs

Add a transaction history
Add automated tests
Author

Ogunnorin Abdulrahman Akorede Aspiring AI and computer science student | Epe, Lagos, Nigeria GitHub: Norin035
