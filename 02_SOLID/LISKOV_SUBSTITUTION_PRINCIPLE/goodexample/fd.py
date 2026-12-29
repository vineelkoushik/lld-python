from account import Account
class FdAccount(Account):
    def deposit(self,amount):
        self.balance+=amount
        print(f" Amount Deposited: {amount}\n Current Balance is: {self.balance}")
    