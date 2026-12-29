# Interface Segregation Principle (ISP) - Good Example
from abc import ABC, abstractmethod
class Workable(ABC):
    @abstractmethod
    def work(self):
        pass
class Eatable(ABC):
    @abstractmethod
    def eat(self):
        pass
class Robot(Workable):
    def work(self):
        print("Robot is Working")
class Employee(Workable, Eatable):
    def work(self):
        print("Employee is Working")
    def eat(self):
        print("Employee is Eating")
e = Employee()
e.eat()
e.work()
r = Robot()
r.work()