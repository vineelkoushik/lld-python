# Subject (the one that changes state and notifies observers)
from observor import Ob
from typing import List
class WeatherStation:
    def __init__(self):
        self.__observers:List[Ob] = []
        self.__temperature = 0
    def add_ob(self,ob:Ob):
        self.__observers.append(ob)
    def rem_ob(self,ob:Ob):
        self.__observers.remove(ob)
    def update_temp(self,new_temp:float):
        self.__temperature=new_temp
        self.notify()
    def notify(self):
        for i in self.__observers:
            i.update(self.__temperature)
        
    