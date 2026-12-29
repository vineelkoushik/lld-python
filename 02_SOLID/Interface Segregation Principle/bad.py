#Bad Way
from abc import ABC, abstractmethod
class Employee(ABC):
    @abstractmethod
    def eat(self):
        pass
    @abstractmethod
    def work(self):
        pass
class Worker(Employee):
    def eat(self):
        print("Worker is Eating")
    def work(self):
        print("Worker is Working")
class Robot(Employee):
    def work(self):
        print("Robot is Working")
    def eat(self):
        raise Exception("Robot can't eat")  # Forced to implement an unnecessary method due to the interface
r = Robot()
r.eat()  # Raises an exception because the robot cannot eat