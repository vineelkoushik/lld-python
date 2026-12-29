# Violating OCP (Bad Way)
# Adding a new payment method requires modifying existing code.
class PaymentProcessor:
    def pay(self,payment_method:str,amount:int):
        if payment_method=="UPI":
            print(f"Starting UPI Transaction of Rs.{amount}")
            print(" UPI Transaction Finished... ")
        elif payment_method=="credit_card":
            print(f"Starting credit_card Transaction of Rs.{amount}")
            print("Credit Card Transaction Finished... ")
        elif payment_method=="net_banking":
            print(f"Starting net_banking Transaction of Rs.{amount}")
            print("Net Banking Transaction Finished... ")
payy=PaymentProcessor()
payy.pay("net_banking",5000)