from withdrawable_account import WithdrawableAccount
class SavingsAccount(WithdrawableAccount):
    def deposit(self,amount):
        self.balance+=amount
        print(f" Amount Deposited: {amount}\n Current Balance is: {self.balance}")
    def withdraw(self,amount):
        if self.balance<amount:
            print("Check your Balance... ")
        else:
            self.balance-=amount
            print(f" Amount Withdrawn: {amount}\n Current Balance: {self.balance}")
    