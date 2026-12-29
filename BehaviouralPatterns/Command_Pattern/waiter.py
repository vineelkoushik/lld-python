from ordercommand import Order
class Waiter:
    def take_order(self,o:Order):
        o.process()
        