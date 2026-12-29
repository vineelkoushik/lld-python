# Following OCP (Good Way)
from abc import ABC,abstractmethod
# Defines a common interface for all payment methods
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self,amount:int):
        pass    
# Each class provides its own payment implementation
class UPIPayment(PaymentMethod):
    def pay(self,amount:int):
        print(f"Paying Through UPI of Rs.{amount}")
class DebitCardPayment(PaymentMethod):
    def pay(self,amount:int):
        print(f"Paying Through Debit Card of Rs.{amount}")
class CreditCardPayment(PaymentMethod):
    def pay(self,amount:int):
        print(f"Paying Through Credit Card of Rs.{amount}")
#Added new Payment Method without any modifications to previous working code
class NetBankingPayment(PaymentMethod):
    def pay(self,amount:int):
        print(f"Paying Through Net Banking of Rs.{amount}")
# Processes payments using abstraction and polymorphism
# New payment methods can be added without modifying this class
class PaymentProcessor:
    def paymentprocessor(self,payment_method:PaymentMethod,amount:int):
        payment_method.pay(amount)
debit=DebitCardPayment()
credit=CreditCardPayment()
nb=NetBankingPayment()
payment=PaymentProcessor()
payment.paymentprocessor(nb,50000)