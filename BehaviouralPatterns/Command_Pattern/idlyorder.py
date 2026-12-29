from ordercommand import Order
from chef import Chef
class Idly(Order):
    def __init__(self,c:Chef):
        self.__c=c
    def process(self):
        print("Idly Order")
        self.__c.cook_idly()
        