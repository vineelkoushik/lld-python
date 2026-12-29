from abc import ABC, abstractmethod
# Parent class defining the common bank account operations
class BankAccount(ABC):
    def __init__(self, balance: int):
        self.balance: int = balance
    # Every bank account is expected to support withdrawal
    @abstractmethod
    def withdraw(self):
        pass
    # Every bank account is expected to support deposits
    @abstractmethod
    def deposit(self):
        pass
class SavingAccount(BankAccount):
    def __init__(self, balance):
        super().__init__(balance)
    # Saving Account supports withdrawal
    def withdraw(self, amount):
        if self.balance < amount:
            print("Not Enough Balance... ")
        else:
            self.balance -= amount
            print(f" Withdrawn amount {amount}\n Remaining Balance: {self.balance}")
    # Saving Account supports deposits
    def deposit(self, amount):
        if amount <= 0:
            print("Please Enter Valid Amount... ")
        else:
            self.balance += amount
            print(f" Amount Deposited: {amount}\n Balance: {self.balance}")
class FixedDepositAccount(BankAccount):
    def __init__(self, balance):
        super().__init__(balance)
    # LSP VIOLATION:
    # Fixed Deposit Account does not allow withdrawals.
    # Raising an exception breaks the expected behavior of BankAccount.
    def withdraw(self, amount):
        raise Exception("Cannot Withdraw from FD Account... ")
    # Fixed Deposit Account supports deposits
    def deposit(self, amount):
        if amount <= 0:
            print("Please Enter Valid Amount... ")
        else:
            self.balance += amount
            print(f" Amount Deposited\n Balance: {self.balance}")
s = SavingAccount(4455)
s.withdraw(4000)
s.deposit(100)
fd = FixedDepositAccount(1000)
# This operation violates the expected BankAccount behavior
fd.withdraw(100)