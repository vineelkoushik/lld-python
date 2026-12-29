from ordercommand import Order
from chef import Chef
class Dosa(Order):
    def __init__(self,c:Chef):
        self.__c=c
    def process(self):
        print("Dosa Order")
        self.__c.cook_Dosa()