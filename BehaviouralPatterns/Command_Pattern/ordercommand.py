from abc import ABC,abstractmethod
class Order(ABC):
    @abstractmethod
    def process(self):
        pass