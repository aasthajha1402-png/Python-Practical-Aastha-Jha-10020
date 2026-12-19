# Name: Aastha Jha
# Roll Number: 10020
# Unit: 3
# Question Number: 3.1

class BankAccount:

    total_accounts = 0
    interest_rate = 5

    def __init__(self, name, account_number, balance):
        self.name = name
        self._account_number = account_number
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(account_number):
        return len(account_number) == 10 and account_number.isdigit()

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Amount deposited successfully.")
        else:
            print("Invalid amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful.")
        else:
            print("Insufficient balance.")

    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer successful.")
        else:
            print("Transfer failed.")

    def display(self):
        print("\nAccount Holder:", self.name)
        print("Account Number:", self._account_number)
        print("Balance:", self.__balance)
        print("Transaction History:", self.history)

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate
        print("Interest rate updated:", cls.interest_rate)


# Creating bank accounts

acc1 = BankAccount("Aastha", "1234567890", 5000)
acc2 = BankAccount("Rahul", "9876543210", 3000)

# Performing transactions

acc1.deposit(1000)
acc1.withdraw(500)
acc1.transfer(acc2, 1000)

# Updating interest rate

BankAccount.update_interest_rate(6)

# Displaying details

acc1.display()
acc2.display()

print("\nTotal Accounts:", BankAccount.total_accounts)

# Validating account number

print("Valid Account:",
      BankAccount.validate_account("1234567890"))